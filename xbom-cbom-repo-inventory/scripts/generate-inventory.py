#!/usr/bin/env python3
"""
XBOM CBOM Repository Inventory - Inventory Matrix Generator
Scans repository, extracts SBOM + CBOM baselines, and generates INVENTORY_MATRIX.md.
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
    for dirpath, _, filenames in os.walk(REPO_ROOT):
        if any(part.startswith(".") for part in dirpath.split(os.sep)) or "scripts" in dirpath.split(os.sep):
            continue

        if "expected-results.json" in filenames:
            rel_dir = os.path.relpath(dirpath, REPO_ROOT).replace("\\", "/")
            exp_file = os.path.join(dirpath, "expected-results.json")
            try:
                with open(exp_file, "r", encoding="utf-8") as f:
                    data = json.load(f)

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
                crypto_files = data.get("crypto_files", [])
                components = data.get("components", [])
                crypto_assets = data.get("crypto_assets", [])

                direct_count = sum(1 for c in components if c.get("relationship") in ("direct", "root", "base_image", "model_asset"))
                transitive_count = sum(1 for c in components if c.get("relationship") in ("transitive", "build_stage", "runtime_stage"))

                projects.append({
                    "path": rel_dir,
                    "category": category,
                    "ecosystem": data.get("ecosystem", data.get("test_category", "Generic")),
                    "status": data.get("support_status", "unknown"),
                    "manifests": manifests,
                    "lockfiles": lockfiles,
                    "crypto_files": crypto_files,
                    "total_components": len(components),
                    "direct_components": direct_count,
                    "transitive_components": transitive_count,
                    "total_crypto_assets": len(crypto_assets),
                    "algorithms": sum(1 for a in crypto_assets if a.get("assetType") == "algorithm"),
                    "certificates": sum(1 for a in crypto_assets if a.get("assetType") == "certificate"),
                    "related_crypto_material": sum(1 for a in crypto_assets if a.get("assetType") == "related-crypto-material"),
                    "protocols": sum(1 for a in crypto_assets if a.get("assetType") == "protocol"),
                    "description": data.get("description", ""),
                })
            except Exception as e:
                print(f"Warning: Failed to parse {exp_file}: {e}", file=sys.stderr)

    return sorted(projects, key=lambda x: (x["category"], x["path"]))


def generate_markdown(projects):
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    fully_supported = [p for p in projects if p["category"] == "Fully Supported"]
    roadmap = [p for p in projects if p["category"] == "Roadmap"]
    test_cases = [p for p in projects if p["category"] == "Test Cases"]

    total_comps = sum(p["total_components"] for p in projects)
    total_crypto = sum(p["total_crypto_assets"] for p in projects)
    total_algs = sum(p["algorithms"] for p in projects)
    total_certs = sum(p["certificates"] for p in projects)
    total_keys = sum(p["related_crypto_material"] for p in projects)
    total_protos = sum(p["protocols"] for p in projects)

    fs_comps = sum(p["total_components"] for p in fully_supported)
    fs_crypto = sum(p["total_crypto_assets"] for p in fully_supported)
    rm_comps = sum(p["total_components"] for p in roadmap)
    rm_crypto = sum(p["total_crypto_assets"] for p in roadmap)
    tc_comps = sum(p["total_components"] for p in test_cases)
    tc_crypto = sum(p["total_crypto_assets"] for p in test_cases)

    md = []
    md.append("# XBOM CBOM Repository Inventory – Inventory Matrix")
    md.append("")
    md.append("> A comprehensive catalogue of every sample project, cryptographic fixture, and test case in this repository.")
    md.append("> Use this document as the single source of truth for XBOM CBOM + SBOM Engine regression testing.")
    md.append("")
    md.append(f"**Last updated:** {date_str}  ")
    md.append("**Dataset Version:** 2.1.0-cbom  ")
    md.append(f"**Total Cataloged Projects:** {len(projects)}  ")
    md.append(f"**Total Documented SBOM Components:** {total_comps}  ")
    md.append(f"**Total Documented CBOM Cryptographic Assets:** {total_crypto} ({total_algs} algorithms, {total_certs} certificates, {total_keys} key-material, {total_protos} protocols)")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## Table of Contents")
    md.append("")
    md.append("- [1. Fully Supported Ecosystems & CBOM Fixtures](#1-fully-supported-ecosystems--cbom-fixtures)")
    md.append("- [2. Roadmap Ecosystems (Unsupported)](#2-roadmap-ecosystems-unsupported)")
    md.append("- [3. Complexity & CBOM Policy Test Cases](#3-complexity--cbom-policy-test-cases)")
    md.append("- [4. Summary Statistics & Cryptographic Asset Coverage](#4-summary-statistics--cryptographic-asset-coverage)")
    md.append("")
    md.append("---")
    md.append("")
    md.append("## 1. Fully Supported Ecosystems & CBOM Fixtures")
    md.append("")
    md.append("These projects are production-ready test targets for repository-level CBOM cryptographic asset extraction and SBOM dependency scanning.")
    md.append("")
    md.append("| Project Path | Ecosystem | Manifests / Crypto Files | Lockfiles | SBOM Components | CBOM Crypto Assets | Status |")
    md.append("|---|---|---|---|:---:|:---:|:---:|")

    for p in fully_supported:
        man_items = p["manifests"] + p["crypto_files"]
        man = ", ".join(f"`{m}`" for m in man_items) if man_items else "—"
        lock = ", ".join(f"`{l}`" for l in p["lockfiles"]) if p["lockfiles"] else "—"
        md.append(f"| `{p['path']}` | {p['ecosystem']} | {man} | {lock} | {p['total_components']} | {p['total_crypto_assets']} | **PASS (Supported)** |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 2. Roadmap Ecosystems (Unsupported)")
    md.append("")
    md.append("> [!WARNING]")
    md.append("> **ROADMAP — NOT CURRENTLY SUPPORTED**")
    md.append("> These ecosystems exist as reference fixtures for future parser implementations.")
    md.append("")
    md.append("| Project Path | Ecosystem | Manifests | Lockfiles | Expected Components | CBOM Assets | Target Phase | Status |")
    md.append("|---|---|---|---|:---:|:---:|:---:|:---:|")

    for p in roadmap:
        man = ", ".join(f"`{m}`" for m in p["manifests"]) if p["manifests"] else "—"
        lock = ", ".join(f"`{l}`" for l in p["lockfiles"]) if p["lockfiles"] else "—"
        md.append(f"| `{p['path']}` | {p['ecosystem']} | {man} | {lock} | {p['total_components']} | {p['total_crypto_assets']} | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 3. Complexity & CBOM Policy Test Cases")
    md.append("")
    md.append("These dedicated test fixtures exercise dependency graph edge cases as well as weak/deprecated cryptography, PQC readiness, and multi-layer TLS CBOM linking.")
    md.append("")
    md.append("| Test Category | Project Path | Description | SBOM Components | CBOM Crypto Assets | Expected Engine Behavior |")
    md.append("|---|---|---|:---:|:---:|---|")

    for p in test_cases:
        if "malformed" in p["path"]:
            behavior = "Safe Recovery / Parse Error"
        elif p["path"].startswith("test-cases/cbom-"):
            behavior = "CBOM Asset & Policy Classification"
        else:
            behavior = "Correct Resolution & Scope"
        md.append(f"| **{p['ecosystem']}** | `{p['path']}` | {p['description']} | {p['total_components']} | {p['total_crypto_assets']} | {behavior} |")

    md.append("")
    md.append("---")
    md.append("")
    md.append("## 4. Summary Statistics & Cryptographic Asset Coverage")
    md.append("")
    md.append("### Project Counts by Category")
    md.append("")
    md.append("| Category | Projects | SBOM Components | CBOM Crypto Assets | Expected Scanner Verdict |")
    md.append("|---|:---:|:---:|:---:|:---:|")
    md.append(f"| **Fully Supported Ecosystems & CBOM** | {len(fully_supported)} | {fs_comps} | {fs_crypto} | **PASS** |")
    md.append(f"| **Roadmap Ecosystems** | {len(roadmap)} | {rm_comps} | {rm_crypto} | **UNSUPPORTED** |")
    md.append(f"| **Complexity & CBOM Test Cases** | {len(test_cases)} | {tc_comps} | {tc_crypto} | **PASS / SAFE RECOVERY** |")
    md.append(f"| **Total** | **{len(projects)}** | **{total_comps}** | **{total_crypto}** | — |")
    md.append("")
    md.append("### CBOM Asset Breakdown (CycloneDX 1.6 `cryptographic-asset`)")
    md.append("")
    md.append("| Asset Type (`cryptoProperties.assetType`) | Count | Examples Covered |")
    md.append("|---|:---:|---|")
    md.append(f"| **algorithm** | {total_algs} | AES-256-GCM, ChaCha20-Poly1305, SHA-256/384/512, SHA3-256, BLAKE2b, ECDSA-P256, Ed25519, RSA-2048, ML-KEM-768, ML-DSA-65, MD5/SHA-1/3DES/RC4 (weak) |")
    md.append(f"| **certificate** | {total_certs} | X.509 PEM certificates (`api-ecdsa-p256.crt`, `ca-rsa-2048.crt`, `legacy-rsa-1024.crt`, `edge-tls.crt`, `service.crt`) |")
    md.append(f"| **related-crypto-material** | {total_keys} | SPKI PEM public keys, OpenSSH `id_ed25519.pub`, RFC 7517 `jwks.json`, Kubernetes TLS Secret |")
    md.append(f"| **protocol** | {total_protos} | TLSv1.3, TLSv1.2, SSHv2, legacy SSLv3 / TLSv1.0 |")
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
