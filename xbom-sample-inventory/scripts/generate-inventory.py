#!/usr/bin/env python3
"""
XBOM Sample Inventory - Inventory Matrix Generator
Scans repository, extracts metadata and expected baselines, and generates INVENTORY_MATRIX.md.
"""

import os
import sys
import json
import argparse
from datetime import datetime, timezone

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)

def scan_repository():
    projects = []
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        # Exclude hidden directories, scripts, and brain directory
        if any(part.startswith(".") for part in dirpath.split(os.sep)):
            continue
        if "scripts" in dirpath.split(os.sep):
            continue

        if "expected-results.json" in filenames:
            rel_dir = os.path.relpath(dirpath, REPO_ROOT).replace("\\", "/")
            exp_file = os.path.join(dirpath, "expected-results.json")
            try:
                with open(exp_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                
                # Determine category
                if rel_dir.startswith("fully-supported"):
                    category = "Fully Supported"
                elif rel_dir.startswith("roadmap"):
                    category = "Roadmap"
                elif rel_dir.startswith("test-cases"):
                    category = "Test Cases"
                else:
                    category = "Other"

                manifests = data.get("manifest_files", [])
                lockfiles = data.get("lockfiles", [])
                source_files = data.get("source_files", [])
                components = data.get("components", [])

                direct_count = sum(1 for c in components if c.get("relationship") in ("direct", "root", "base_image", "model_asset"))
                transitive_count = sum(1 for c in components if c.get("relationship") in ("transitive", "build_stage", "runtime_stage"))
                total_count = len(components)

                ecosystem = data.get("ecosystem", data.get("test_category", "Generic"))
                status = data.get("support_status", "unknown")

                projects.append({
                    "path": rel_dir,
                    "category": category,
                    "ecosystem": ecosystem,
                    "status": status,
                    "manifests": manifests,
                    "lockfiles": lockfiles,
                    "source_files": source_files,
                    "total_components": total_count,
                    "direct_components": direct_count,
                    "transitive_components": transitive_count,
                    "description": data.get("description", "")
                })
            except Exception as e:
                print(f"Warning: Failed to parse {exp_file}: {e}", file=sys.stderr)

    return sorted(projects, key=lambda x: (x["category"], x["path"]))

def generate_markdown(projects):
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    
    # Categorize
    fully_supported = [p for p in projects if p["category"] == "Fully Supported"]
    roadmap = [p for p in projects if p["category"] == "Roadmap"]
    test_cases = [p for p in projects if p["category"] == "Test Cases"]

    total_comps = sum(p["total_components"] for p in projects)
    fs_comps = sum(p["total_components"] for p in fully_supported)
    fs_direct = sum(p["direct_components"] for p in fully_supported)
    fs_trans = sum(p["transitive_components"] for p in fully_supported)
    rm_comps = sum(p["total_components"] for p in roadmap)
    tc_comps = sum(p["total_components"] for p in test_cases)

    md = []
    md.append("# XBOM Sample Inventory – Inventory Matrix")
    md.append("")
    md.append("> A comprehensive catalogue of every sample project and test fixture in this repository.")
    md.append("> Use this document as the single source of truth for XBOM SBOM Engine regression testing.")
    md.append("")
    md.append(f"**Last updated:** {date_str}  ")
    md.append("**Dataset Version:** 2.0.0  ")
    md.append(f"**Total Cataloged Projects:** {len(projects)}  ")
    md.append(f"**Total Documented Components:** {total_comps}")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Table of Contents")
    md.append("")
    md.append("- [1. Fully Supported Ecosystems](#1-fully-supported-ecosystems)")
    md.append("- [2. Roadmap Ecosystems (Unsupported)](#2-roadmap-ecosystems-unsupported)")
    md.append("- [3. Dependency Complexity Test Cases](#3-dependency-complexity-test-cases)")
    md.append("- [4. Summary Statistics & File Type Coverage](#4-summary-statistics--file-type-coverage)")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Fully Supported Ecosystems")
    md.append("")
    md.append("These 8 ecosystems are production-ready. Every sample project is expected to pass all XBOM scanner tests.")
    md.append("")
    md.append("| Project Path | Ecosystem | Manifests | Lockfiles | Direct Deps | Transitive Deps | Total Components | Status |")
    md.append("|---|---|---|---|:---:|:---:|:---:|:---:|")

    for p in fully_supported:
        man = ", ".join(f"`{m}`" for m in p["manifests"]) if p["manifests"] else "—"
        lock = ", ".join(f"`{l}`" for l in p["lockfiles"]) if p["lockfiles"] else "—"
        md.append(f"| `{p['path']}` | {p['ecosystem']} | {man} | {lock} | {p['direct_components']} | {p['transitive_components']} | {p['total_components']} | **PASS (Supported)** |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 2. Roadmap Ecosystems (Unsupported)")
    md.append("")
    md.append("> [!WARNING]")
    md.append("> **ROADMAP — NOT CURRENTLY SUPPORTED**")
    md.append("> These ecosystems exist as reference fixtures for future parser implementations.")
    md.append("> The XBOM scanner must report **UNSUPPORTED** for these samples.")
    md.append("")
    md.append("| Project Path | Ecosystem | Manifests | Lockfiles | Expected Components | Target Phase | Status |")
    md.append("|---|---|---|---|:---:|:---:|:---:|")

    for p in roadmap:
        man = ", ".join(f"`{m}`" for m in p["manifests"]) if p["manifests"] else "—"
        lock = ", ".join(f"`{l}`" for l in p["lockfiles"]) if p["lockfiles"] else "—"
        phase = "Phase 2" if any(k in p["path"] for k in ["php", "ruby", "dotnet"]) else "Phase 3/4"
        md.append(f"| `{p['path']}` | {p['ecosystem']} | {man} | {lock} | {p['total_components']} | {phase} | 🔮 **UNSUPPORTED (Roadmap)** |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 3. Dependency Complexity Test Cases")
    md.append("")
    md.append("These 11 dedicated test fixtures exercise edge cases, syntax variations, and dependency graph complexities.")
    md.append("")
    md.append("| Test Category | Project Path | Description | Manifests / Lockfiles | Components | Expected Engine Behavior |")
    md.append("|---|---|---|---|:---:|---|")

    for p in test_cases:
        man_lock = ", ".join(f"`{m}`" for m in (p["manifests"] + p["lockfiles"])) if (p["manifests"] + p["lockfiles"]) else "Custom"
        behavior = "Safe Recovery / Parse Error" if "malformed" in p["path"] else "Correct Resolution & Scope"
        md.append(f"| **{p['ecosystem']}** | `{p['path']}` | {p['description']} | {man_lock} | {p['total_components']} | {behavior} |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 4. Summary Statistics & File Type Coverage")
    md.append("")
    md.append("### Project Counts by Category")
    md.append("")
    md.append("| Category | Projects | Total Expected Components | Expected Scanner Verdict |")
    md.append("|---|:---:|:---:|:---:|")
    md.append(f"| **Fully Supported Ecosystems** | {len(fully_supported)} | {fs_comps} ({fs_direct} direct + {fs_trans} transitive) | **PASS** |")
    md.append(f"| **Roadmap Ecosystems** | {len(roadmap)} | {rm_comps} | **UNSUPPORTED** |")
    md.append(f"| **Complexity Test Cases** | {len(test_cases)} | {tc_comps} | **PASS / SAFE RECOVERY** |")
    md.append(f"| **Total** | **{len(projects)}** | **{total_comps}** | — |")
    md.append("")
    md.append("### File Type & Format Coverage")
    md.append("")
    md.append("| File Type / Format | Count in Suite | Ecosystems Covered |")
    md.append("|---|:---:|---|")
    md.append("| `package.json` | 15+ | npm, Yarn, Test Cases |")
    md.append("| `package-lock.json` | 10+ | npm schemas v1, v2, v3 |")
    md.append("| `yarn.lock` | 2 | Yarn Classic (v1), Yarn Berry (v2/v3/v4) |")
    md.append("| `npm-shrinkwrap.json` | 1 | Production npm shrinkwrap lock |")
    md.append("| `requirements.txt` / `requirements.in` | 4+ | pip, constraints, markers, hashes |")
    md.append("| `pyproject.toml` / `poetry.lock` | 1 each | Poetry TOML specifications |")
    md.append("| `Pipfile` / `Pipfile.lock` | 1 each | Pipenv JSON lock specification |")
    md.append("| `.whl` (Wheel metadata) | 1 | Python compiled archive `METADATA` |")
    md.append("| `go.mod` / `go.sum` | 2 | Go modules and `h1:` cryptographic tree hashes |")
    md.append("| `pom.xml` | 4 | Maven single POM, multi-module parent/child POMs |")
    md.append("| `.jar` (Archive metadata) | 1 | JAR `MANIFEST.MF` and Maven `pom.properties` |")
    md.append("| `Cargo.toml` / `Cargo.lock` | 3 / 1 | Rust workspace and Cargo lockfile v3 |")
    md.append("| Native Binaries (`.so`, `.dll`) | 2 | ELF 64-bit `DT_NEEDED`, PE32 Import Table |")
    md.append("| `Dockerfile` | 3 | Single-stage, multi-stage, pinned SHA-256 digest |")
    md.append("| `docker-compose.yml` | 1 | Docker Compose multi-service images |")
    md.append("| Kubernetes YAML | 2 | K8s Deployment & Service image declarations |")
    md.append("| GitHub Actions (`.github/workflows/*.yml`) | 2 | CI/CD pipeline `uses:` action steps |")
    md.append("| AI/ML Models | 6 | GGUF, SafeTensors, ONNX, PyTorch, TFLite, Keras |")
    md.append("| Roadmap Manifests | 12+ | Composer, Gemfile, NuGet, Pub, SPM, Mix, Cabal, R, Conan, vcpkg |")
    md.append("")

    return "\n".join(md)

def main():
    parser = argparse.ArgumentParser(description="Generate INVENTORY_MATRIX.md from repository metadata.")
    parser.add_argument("--check", action="store_true", help="Check if INVENTORY_MATRIX.md is up to date without overwriting.")
    args = parser.parse_args()

    print(f"Scanning repository at: {REPO_ROOT}")
    projects = scan_repository()
    print(f"Discovered {len(projects)} sample projects and test suites.")

    content = generate_markdown(projects)
    target_path = os.path.join(REPO_ROOT, "INVENTORY_MATRIX.md")

    if args.check:
        if not os.path.exists(target_path):
            print("Error: INVENTORY_MATRIX.md does not exist.", file=sys.stderr)
            sys.exit(1)
        with open(target_path, "r", encoding="utf-8") as f:
            existing = f.read()
        if existing.strip() != content.strip():
            print("Error: INVENTORY_MATRIX.md is out of date. Run generate-inventory.py to update it.", file=sys.stderr)
            sys.exit(1)
        print("Verification PASS: INVENTORY_MATRIX.md is completely up to date.")
    else:
        with open(target_path, "w", encoding="utf-8") as f:
            f.write(content + "\n")
        print(f"Successfully wrote updated INVENTORY_MATRIX.md ({len(content)} bytes).")

if __name__ == "__main__":
    main()

