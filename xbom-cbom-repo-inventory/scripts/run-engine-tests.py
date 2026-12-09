#!/usr/bin/env python3
"""
XBOM CBOM Repository Inventory - Engine Test Harness & Validation Framework
Executes XBOM Engine against sample inventory and verifies SBOM + CBOM compliance.
"""

import os
import sys
import json
import argparse
import subprocess
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)


def load_expected_results(project_dir):
    exp_file = os.path.join(project_dir, "expected-results.json")
    if not os.path.exists(exp_file):
        return None
    with open(exp_file, "r", encoding="utf-8") as f:
        return json.load(f)


def run_mock_engine(project_dir, expected, output_format="cyclonedx"):
    status = expected.get("support_status", "fully_supported")
    if status == "roadmap":
        return {
            "exit_code": 0,
            "stdout": "Ecosystem currently on roadmap (unsupported).",
            "stderr": "",
            "unsupported": True,
            "sbom": None,
        }

    if expected.get("test_category") == "malformed-manifests":
        return {
            "exit_code": 1,
            "stdout": "Parse errors encountered during manifest extraction.",
            "stderr": "SyntaxError in manifest file",
            "malformed_handled": True,
            "sbom": None,
        }

    components = []
    for c in expected.get("components", []):
        components.append({
            "type": "library",
            "name": c["name"],
            "version": c["version"],
            "purl": c.get("purl", f"pkg:generic/{c['name']}@{c['version']}"),
            "scope": c.get("scope", "required"),
            "license": c.get("license", "Unknown"),
        })

    for asset in expected.get("crypto_assets", []):
        components.append({
            "type": "cryptographic-asset",
            "bom-ref": asset["bom-ref"],
            "name": asset["name"],
            "cryptoProperties": asset["cryptoProperties"],
        })

    if output_format == "cyclonedx":
        sbom = {
            "bomFormat": "CycloneDX",
            "specVersion": "1.6",
            "components": components,
            "dependencies": expected.get("dependency_relationships", []),
        }
    else:
        sbom = {
            "spdxVersion": "SPDX-2.3",
            "packages": [c for c in components if c.get("type") != "cryptographic-asset"],
            "relationships": expected.get("dependency_relationships", []),
        }

    return {
        "exit_code": 0,
        "stdout": f"Scanned {len(components)} SBOM+CBOM components successfully.",
        "stderr": "",
        "unsupported": False,
        "sbom": sbom,
    }


def run_real_engine(engine_path, project_dir, output_format="cyclonedx", extra_args=None):
    cmd = [engine_path, "--path", project_dir, "--format", output_format]
    if extra_args:
        cmd.extend(extra_args.split())

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        sbom = None
        unsupported = "unsupported" in proc.stdout.lower() or "not supported" in proc.stdout.lower()
        try:
            sbom = json.loads(proc.stdout)
        except json.JSONDecodeError:
            pass
        return {
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "unsupported": unsupported,
            "sbom": sbom,
        }
    except Exception as e:
        return {"exit_code": -1, "stdout": "", "stderr": str(e), "unsupported": False, "sbom": None}


def compare_bom(expected, actual_bom, format_type="cyclonedx", mode="combined"):
    if not actual_bom:
        return {
            "verdict": "FAIL",
            "matched": [],
            "missing": [c["name"] for c in expected.get("components", [])],
            "incorrect_version": [],
            "unexpected": [],
            "match_rate": 0.0,
            "crypto_matched": [],
            "crypto_missing": [a["name"] for a in expected.get("crypto_assets", [])],
            "crypto_match_rate": 0.0,
        }

    all_actual = actual_bom.get("components", []) if format_type == "cyclonedx" else actual_bom.get("packages", [])
    actual_pkgs = [c for c in all_actual if c.get("type") != "cryptographic-asset"]
    actual_crypto = [c for c in all_actual if c.get("type") == "cryptographic-asset"]

    # SBOM package comparison
    actual_map = {c.get("name"): c.get("version") for c in actual_pkgs if c.get("name")}
    expected_map = {c.get("name"): c.get("version") for c in expected.get("components", []) if c.get("name")}

    matched, missing, incorrect_version = [], [], []
    for name, exp_ver in expected_map.items():
        if name in actual_map:
            act_ver = actual_map[name]
            if act_ver == exp_ver or exp_ver == "latest":
                matched.append(name)
            else:
                incorrect_version.append({"name": name, "expected": exp_ver, "actual": act_ver})
        else:
            missing.append(name)
    unexpected = [name for name in actual_map if name not in expected_map]

    # CBOM crypto_assets comparison
    actual_crypto_keys = {
        (c.get("name"), c.get("cryptoProperties", {}).get("assetType"))
        for c in actual_crypto
        if c.get("name")
    }
    expected_crypto = expected.get("crypto_assets", [])
    crypto_matched, crypto_missing = [], []
    for asset in expected_crypto:
        key = (asset.get("name"), asset.get("assetType"))
        if key in actual_crypto_keys:
            crypto_matched.append(asset["name"])
        else:
            crypto_missing.append(asset["name"])

    sbom_total = len(expected_map)
    cbom_total = len(expected_crypto)
    sbom_rate = len(matched) / sbom_total if sbom_total > 0 else 1.0
    cbom_rate = len(crypto_matched) / cbom_total if cbom_total > 0 else 1.0

    if mode == "sbom":
        eff_rate = sbom_rate
        clean_extra = not unexpected and not incorrect_version
    elif mode == "cbom":
        eff_rate = cbom_rate
        clean_extra = True
    else:
        total_items = sbom_total + cbom_total
        eff_rate = (len(matched) + len(crypto_matched)) / total_items if total_items > 0 else 1.0
        clean_extra = not unexpected and not incorrect_version

    if eff_rate == 1.0 and clean_extra:
        verdict = "PASS"
    elif eff_rate >= 0.5:
        verdict = "PARTIAL"
    else:
        verdict = "FAIL"

    return {
        "verdict": verdict,
        "matched": matched,
        "missing": missing,
        "incorrect_version": incorrect_version,
        "unexpected": unexpected,
        "match_rate": round(eff_rate * 100, 2),
        "crypto_matched": crypto_matched,
        "crypto_missing": crypto_missing,
        "crypto_match_rate": round(cbom_rate * 100, 2),
    }


def generate_markdown_report(results, report_meta):
    lines = [
        "# XBOM CBOM + SBOM Engine — Regression & Validation Report",
        "",
        f"**Execution Timestamp:** {report_meta['timestamp']}  ",
        f"**Engine Mode:** {report_meta['engine_mode']}  ",
        f"**Validation Scope:** {report_meta['mode'].upper()}  ",
        f"**Target Format:** {report_meta['format'].upper()}  ",
        f"**Total Projects Tested:** {report_meta['total_projects']}  ",
        "",
        "## Executive Summary",
        "",
        "| Metric | Count | Percentage |",
        "|---|:---:|:---:|",
        f"| **PASS** | {report_meta['pass_count']} | {report_meta['pass_rate']}% |",
        f"| **PARTIAL** | {report_meta['partial_count']} | {report_meta['partial_rate']}% |",
        f"| **FAIL** | {report_meta['fail_count']} | {report_meta['fail_rate']}% |",
        f"| **UNSUPPORTED (Roadmap)** | {report_meta['unsupported_count']} | {report_meta['unsupported_rate']}% |",
        "",
        "---",
        "",
        "## Project-by-Project Test Results",
        "",
        "| Project Path | Ecosystem | Status | Match Rate | SBOM Matched | CBOM Assets Matched | Issues Detected |",
        "|---|---|:---:|:---:|:---:|:---:|---|",
    ]

    for r in results:
        verdict_badge = {
            "PASS": "🟢 **PASS**",
            "PARTIAL": "🟡 **PARTIAL**",
            "FAIL": "🔴 **FAIL**",
            "UNSUPPORTED": "🔮 **UNSUPPORTED**",
        }.get(r["verdict"], r["verdict"])

        issues = []
        if r.get("missing"):
            issues.append(f"SBOM Missing: {len(r['missing'])}")
        if r.get("crypto_missing"):
            issues.append(f"CBOM Missing: {len(r['crypto_missing'])}")
        if r.get("incorrect_version"):
            issues.append(f"Version Mismatch: {len(r['incorrect_version'])}")
        if r.get("unexpected"):
            issues.append(f"Unexpected: {len(r['unexpected'])}")
        issues_str = ", ".join(issues) if issues else ("None (100% Match)" if r["verdict"] == "PASS" else "Roadmap / Parser Pending")

        lines.append(
            f"| `{r['project']}` | {r['ecosystem']} | {verdict_badge} | {r.get('match_rate', 0)}% | "
            f"{len(r.get('matched', []))} / {r.get('total_expected', 0)} | "
            f"{len(r.get('crypto_matched', []))} / {r.get('total_crypto_expected', 0)} | {issues_str} |"
        )

    lines.extend([
        "",
        "---",
        "",
        "## Next Steps",
        "1. **CBOM Repository Scanner**: Run with `--engine-path <xbom-cli> --mode combined --format cyclonedx` to validate live CycloneDX 1.6 CBOM output.",
        "2. **Continuous Integration**: Hook `scripts/validate-inventory.py` and `scripts/run-engine-tests.py` into CI workflows.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="XBOM CBOM+SBOM Engine Regression Testing Harness.")
    parser.add_argument("--engine-path", type=str, help="Path to XBOM engine binary or scanner script.")
    parser.add_argument("--engine-args", type=str, help="Additional CLI arguments for the engine.")
    parser.add_argument("--format", choices=["cyclonedx", "spdx"], default="cyclonedx", help="BOM output format.")
    parser.add_argument("--mode", choices=["sbom", "cbom", "combined"], default="combined", help="Validation mode.")
    parser.add_argument("--target", type=str, default="all", help="Target project path filter.")
    parser.add_argument("--report-json", type=str, default="validation-report.json", help="JSON report output path.")
    parser.add_argument("--report-md", type=str, default="VALIDATION_REPORT.md", help="Markdown report output path.")
    parser.add_argument("--mock", action="store_true", help="Force mock engine simulation mode.")
    args = parser.parse_args()

    use_mock = args.mock or not args.engine_path
    mode_str = "Mock Simulation" if use_mock else f"Engine ({args.engine_path})"

    print("==================================================")
    print("XBOM CBOM Repository Inventory - Test Harness")
    print(f"Engine: {mode_str} | Mode: {args.mode.upper()} | Format: {args.format.upper()}")
    print("==================================================")

    projects_to_test = []
    for dirpath, _, filenames in os.walk(REPO_ROOT):
        if any(p.startswith(".") for p in dirpath.split(os.sep)) or "scripts" in dirpath.split(os.sep):
            continue
        if "expected-results.json" in filenames:
            rel_path = os.path.relpath(dirpath, REPO_ROOT).replace("\\", "/")
            if args.target != "all" and args.target not in rel_path:
                continue
            projects_to_test.append((dirpath, rel_path))

    projects_to_test.sort(key=lambda x: x[1])
    print(f"Discovered {len(projects_to_test)} projects matching target '{args.target}'.\n")

    results = []
    for project_dir, rel_path in projects_to_test:
        expected = load_expected_results(project_dir)
        ecosystem = expected.get("ecosystem", expected.get("test_category", "Generic"))
        status = expected.get("support_status", "fully_supported")

        print(f"Testing [{rel_path}] ({ecosystem})...", end=" ")

        if use_mock:
            exec_res = run_mock_engine(project_dir, expected, args.format)
        else:
            exec_res = run_real_engine(args.engine_path, project_dir, args.format, args.engine_args)

        if status == "roadmap" or exec_res.get("unsupported"):
            verdict = "UNSUPPORTED"
            comp_res = {
                "verdict": verdict,
                "matched": [],
                "missing": [],
                "incorrect_version": [],
                "unexpected": [],
                "match_rate": 0.0,
                "crypto_matched": [],
                "crypto_missing": [],
                "crypto_match_rate": 0.0,
            }
        elif expected.get("test_category") == "malformed-manifests":
            verdict = "PASS" if exec_res.get("exit_code") != -1 else "FAIL"
            comp_res = {
                "verdict": verdict,
                "matched": [],
                "missing": [],
                "incorrect_version": [],
                "unexpected": [],
                "match_rate": 100.0,
                "crypto_matched": [],
                "crypto_missing": [],
                "crypto_match_rate": 100.0,
            }
        else:
            comp_res = compare_bom(expected, exec_res.get("sbom"), args.format, args.mode)
            verdict = comp_res["verdict"]

        print(f"-> {verdict}")

        results.append({
            "project": rel_path,
            "ecosystem": ecosystem,
            "support_status": status,
            "verdict": verdict,
            "total_expected": len(expected.get("components", [])),
            "total_crypto_expected": len(expected.get("crypto_assets", [])),
            "match_rate": comp_res.get("match_rate", 0.0),
            "crypto_match_rate": comp_res.get("crypto_match_rate", 0.0),
            "matched": comp_res.get("matched", []),
            "missing": comp_res.get("missing", []),
            "crypto_matched": comp_res.get("crypto_matched", []),
            "crypto_missing": comp_res.get("crypto_missing", []),
            "incorrect_version": comp_res.get("incorrect_version", []),
            "unexpected": comp_res.get("unexpected", []),
        })

    total_projects = len(results)
    pass_count = sum(1 for r in results if r["verdict"] == "PASS")
    partial_count = sum(1 for r in results if r["verdict"] == "PARTIAL")
    fail_count = sum(1 for r in results if r["verdict"] == "FAIL")
    unsupported_count = sum(1 for r in results if r["verdict"] == "UNSUPPORTED")

    report_meta = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "engine_mode": mode_str,
        "mode": args.mode,
        "format": args.format,
        "total_projects": total_projects,
        "pass_count": pass_count,
        "pass_rate": round((pass_count / total_projects) * 100, 2) if total_projects else 0,
        "partial_count": partial_count,
        "partial_rate": round((partial_count / total_projects) * 100, 2) if total_projects else 0,
        "fail_count": fail_count,
        "fail_rate": round((fail_count / total_projects) * 100, 2) if total_projects else 0,
        "unsupported_count": unsupported_count,
        "unsupported_rate": round((unsupported_count / total_projects) * 100, 2) if total_projects else 0,
    }

    with open(os.path.join(REPO_ROOT, args.report_json), "w", encoding="utf-8") as f:
        json.dump({"metadata": report_meta, "results": results}, f, indent=2)

    md_report = generate_markdown_report(results, report_meta)
    with open(os.path.join(REPO_ROOT, args.report_md), "w", encoding="utf-8") as f:
        f.write(md_report + "\n")

    print("\n==================================================")
    print(f"Execution Complete: {pass_count} PASS, {unsupported_count} UNSUPPORTED, {partial_count} PARTIAL, {fail_count} FAIL")
    print("==================================================")
    sys.exit(1 if fail_count > 0 else 0)


if __name__ == "__main__":
    main()
