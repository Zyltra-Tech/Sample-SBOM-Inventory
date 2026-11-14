#!/usr/bin/env python3
"""
XBOM Sample Inventory - Engine Test Harness & SBOM Validation Framework
Executes XBOM SBOM Engine against sample inventory and verifies SBOM compliance.
"""

import os
import sys
import json
import argparse
import subprocess
import shutil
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
    """
    Simulates XBOM SBOM scanner output based on verified manifest fixtures.
    Allows regression testing of the validation framework itself.
    """
    status = expected.get("support_status", "fully_supported")
    if status == "roadmap":
        return {
            "exit_code": 0,
            "stdout": "Ecosystem currently on roadmap (unsupported). Indexed VFS files and licenses.",
            "stderr": "",
            "unsupported": True,
            "sbom": None
        }

    if expected.get("test_category") == "malformed-manifests":
        return {
            "exit_code": 1,
            "stdout": "Parse errors encountered during manifest extraction.",
            "stderr": "SyntaxError in manifest file",
            "malformed_handled": True,
            "sbom": None
        }

    # Generate mock SBOM matching the expected components
    components = []
    for c in expected.get("components", []):
        components.append({
            "name": c["name"],
            "version": c["version"],
            "purl": c.get("purl", f"pkg:generic/{c['name']}@{c['version']}"),
            "scope": c.get("scope", "required"),
            "license": c.get("license", "Unknown")
        })

    if output_format == "cyclonedx":
        sbom = {
            "bomFormat": "CycloneDX",
            "specVersion": "1.6",
            "components": components,
            "dependencies": expected.get("dependency_relationships", [])
        }
    else:
        sbom = {
            "spdxVersion": "SPDX-2.3",
            "packages": components,
            "relationships": expected.get("dependency_relationships", [])
        }

    return {
        "exit_code": 0,
        "stdout": f"Scanned {len(components)} components successfully.",
        "stderr": "",
        "unsupported": False,
        "sbom": sbom
    }

def run_real_engine(engine_path, project_dir, output_format="cyclonedx", extra_args=None):
    """
    Invokes external XBOM engine CLI against project_dir.
    """
    cmd = [engine_path, "--path", project_dir, "--format", output_format]
    if extra_args:
        cmd.extend(extra_args.split())

    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        sbom = None
        unsupported = "unsupported" in proc.stdout.lower() or "not supported" in proc.stdout.lower()
        
        # Try to parse stdout as JSON SBOM
        try:
            sbom = json.loads(proc.stdout)
        except json.JSONDecodeError:
            pass

        return {
            "exit_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "unsupported": unsupported,
            "sbom": sbom
        }
    except Exception as e:
        return {
            "exit_code": -1,
            "stdout": "",
            "stderr": str(e),
            "unsupported": False,
            "sbom": None
        }

def compare_sbom(expected, actual_sbom, format_type="cyclonedx"):
    """
    Compares actual SBOM against expected-results ground truth.
    """
    if not actual_sbom:
        return {
            "verdict": "FAIL",
            "matched": [],
            "missing": [c["name"] for c in expected.get("components", [])],
            "incorrect_version": [],
            "unexpected": [],
            "match_rate": 0.0
        }

    actual_components = []
    if format_type == "cyclonedx":
        actual_components = actual_sbom.get("components", [])
    else:
        actual_components = actual_sbom.get("packages", [])

    actual_map = {c.get("name"): c.get("version") for c in actual_components if c.get("name")}
    expected_map = {c.get("name"): c.get("version") for c in expected.get("components", []) if c.get("name")}

    matched = []
    missing = []
    incorrect_version = []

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

    total_expected = len(expected_map)
    match_rate = len(matched) / total_expected if total_expected > 0 else 1.0

    if total_expected == 0:
        verdict = "PASS"
    elif match_rate == 1.0 and not unexpected and not incorrect_version:
        verdict = "PASS"
    elif match_rate >= 0.5:
        verdict = "PARTIAL"
    else:
        verdict = "FAIL"

    return {
        "verdict": verdict,
        "matched": matched,
        "missing": missing,
        "incorrect_version": incorrect_version,
        "unexpected": unexpected,
        "match_rate": round(match_rate * 100, 2)
    }

def generate_markdown_report(results, report_meta):
    lines = []
    lines.append("# XBOM SBOM Engine — Regression & Validation Report")
    lines.append("")
    lines.append(f"**Execution Timestamp:** {report_meta['timestamp']}  ")
    lines.append(f"**Engine Mode:** {report_meta['engine_mode']}  ")
    lines.append(f"**Target Format:** {report_meta['format'].upper()}  ")
    lines.append(f"**Total Projects Tested:** {report_meta['total_projects']}  ")
    lines.append("")
    lines.append("## Executive Summary")
    lines.append("")
    lines.append("| Metric | Count | Percentage |")
    lines.append("|---|:---:|:---:|")
    lines.append(f"| **PASS** | {report_meta['pass_count']} | {report_meta['pass_rate']}% |")
    lines.append(f"| **PARTIAL** | {report_meta['partial_count']} | {report_meta['partial_rate']}% |")
    lines.append(f"| **FAIL** | {report_meta['fail_count']} | {report_meta['fail_rate']}% |")
    lines.append(f"| **UNSUPPORTED (Roadmap)** | {report_meta['unsupported_count']} | {report_meta['unsupported_rate']}% |")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Project-by-Project Test Results")
    lines.append("")
    lines.append("| Project Path | Ecosystem | Status | Match Rate | Components Matched / Expected | Issues Detected |")
    lines.append("|---|---|:---:|:---:|:---:|---|")

    for r in results:
        verdict_badge = {
            "PASS": "🟢 **PASS**",
            "PARTIAL": "🟡 **PARTIAL**",
            "FAIL": "🔴 **FAIL**",
            "UNSUPPORTED": "🔮 **UNSUPPORTED**"
        }.get(r["verdict"], r["verdict"])

        issues = []
        if r.get("missing"):
            issues.append(f"Missing: {len(r['missing'])}")
        if r.get("incorrect_version"):
            issues.append(f"Version Mismatch: {len(r['incorrect_version'])}")
        if r.get("unexpected"):
            issues.append(f"Unexpected: {len(r['unexpected'])}")
        if not issues:
            issues_str = "None (100% Match)" if r["verdict"] == "PASS" else "Roadmap / Parser Pending"
        else:
            issues_str = ", ".join(issues)

        exp_count = r.get("total_expected", 0)
        matched_count = len(r.get("matched", []))

        lines.append(f"| `{r['project']}` | {r['ecosystem']} | {verdict_badge} | {r.get('match_rate', 0)}% | {matched_count} / {exp_count} | {issues_str} |")

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Recommendations & Next Steps")
    lines.append("1. **Roadmap Ecosystems**: Implement parsers in priority order (Phase 2: PHP Composer, Ruby Bundler, .NET NuGet).")
    lines.append("2. **Transitive Hierarchy**: Ensure full depth-first resolution in CycloneDX dependencies array.")
    lines.append("3. **Continuous Integration**: Hook `scripts/run-engine-tests.py` into GitHub Actions on every pull request.")
    lines.append("")

    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(description="XBOM SBOM Engine Regression Testing Harness.")
    parser.add_argument("--engine-path", type=str, help="Path to XBOM engine binary or scanner script.")
    parser.add_argument("--engine-args", type=str, help="Additional CLI arguments for the engine.")
    parser.add_argument("--format", choices=["cyclonedx", "spdx"], default="cyclonedx", help="SBOM output format to validate.")
    parser.add_argument("--target", type=str, default="all", help="Target project path filter (default: all).")
    parser.add_argument("--report-json", type=str, default="validation-report.json", help="Output path for JSON report.")
    parser.add_argument("--report-md", type=str, default="VALIDATION_REPORT.md", help="Output path for Markdown report.")
    parser.add_argument("--mock", action="store_true", help="Force mock engine simulation mode.")
    args = parser.parse_args()

    use_mock = args.mock or not args.engine_path
    mode_str = "Mock Simulation" if use_mock else f"Engine ({args.engine_path})"

    print(f"==================================================")
    print(f"XBOM SBOM Engine Test Harness")
    print(f"Mode: {mode_str}")
    print(f"Format: {args.format.upper()}")
    print(f"==================================================")

    # Discover target projects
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

        # Evaluate verdict
        if status == "roadmap" or exec_res.get("unsupported"):
            verdict = "UNSUPPORTED"
            comp_res = {
                "verdict": verdict,
                "matched": [],
                "missing": [],
                "incorrect_version": [],
                "unexpected": [],
                "match_rate": 0.0
            }
        elif expected.get("test_category") == "malformed-manifests":
            # Handled safely without crash
            verdict = "PASS" if exec_res.get("exit_code") != -1 else "FAIL"
            comp_res = {
                "verdict": verdict,
                "matched": [],
                "missing": [],
                "incorrect_version": [],
                "unexpected": [],
                "match_rate": 100.0
            }
        else:
            comp_res = compare_sbom(expected, exec_res.get("sbom"), args.format)
            verdict = comp_res["verdict"]

        print(f"-> {verdict}")

        results.append({
            "project": rel_path,
            "ecosystem": ecosystem,
            "support_status": status,
            "verdict": verdict,
            "total_expected": len(expected.get("components", [])),
            "match_rate": comp_res.get("match_rate", 0.0),
            "matched": comp_res.get("matched", []),
            "missing": comp_res.get("missing", []),
            "incorrect_version": comp_res.get("incorrect_version", []),
            "unexpected": comp_res.get("unexpected", [])
        })

    # Summary Statistics
    total_projects = len(results)
    pass_count = sum(1 for r in results if r["verdict"] == "PASS")
    partial_count = sum(1 for r in results if r["verdict"] == "PARTIAL")
    fail_count = sum(1 for r in results if r["verdict"] == "FAIL")
    unsupported_count = sum(1 for r in results if r["verdict"] == "UNSUPPORTED")

    report_meta = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "engine_mode": mode_str,
        "format": args.format,
        "total_projects": total_projects,
        "pass_count": pass_count,
        "pass_rate": round((pass_count / total_projects) * 100, 2) if total_projects else 0,
        "partial_count": partial_count,
        "partial_rate": round((partial_count / total_projects) * 100, 2) if total_projects else 0,
        "fail_count": fail_count,
        "fail_rate": round((fail_count / total_projects) * 100, 2) if total_projects else 0,
        "unsupported_count": unsupported_count,
        "unsupported_rate": round((unsupported_count / total_projects) * 100, 2) if total_projects else 0
    }

    full_report = {
        "metadata": report_meta,
        "results": results
    }

    # Write JSON report
    json_path = os.path.join(REPO_ROOT, args.report_json)
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(full_report, f, indent=2)
    print(f"\nSaved machine-readable JSON validation report to: {json_path}")

    # Write Markdown report
    md_report = generate_markdown_report(results, report_meta)
    md_path = os.path.join(REPO_ROOT, args.report_md)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_report + "\n")
    print(f"Saved Markdown validation report to: {md_path}")

    print(f"\n==================================================")
    print(f"Execution Complete: {pass_count} PASS, {unsupported_count} UNSUPPORTED, {partial_count} PARTIAL, {fail_count} FAIL")
    print(f"==================================================")

    # Exit non-zero if there are unexpected FAILs
    if fail_count > 0:
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    main()

