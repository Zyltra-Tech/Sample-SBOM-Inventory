#!/usr/bin/env python3
"""
XBOM CBOM Repository Inventory - Consistency Validator
Performs structural, manifest, lockfile, SBOM, and CycloneDX 1.6 CBOM schema validation.
"""

import os
import sys
import json
import re
import argparse

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)

PURL_REGEX = re.compile(r"^pkg:[a-zA-Z0-9_\-\.]+/[a-zA-Z0-9_\-\.\%\@\/]+(@[a-zA-Z0-9_\-\.\+\:\@]+)?(\?.*)?$")

VALID_ASSET_TYPES = {
    "algorithm": "algorithmProperties",
    "certificate": "certificateProperties",
    "related-crypto-material": "relatedCryptoMaterialProperties",
    "protocol": "protocolProperties",
}


def validate_json_file(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            json.load(f)
        return True, None
    except Exception as e:
        return False, str(e)


def validate_project(project_dir, rel_path):
    errors = []
    warnings = []

    exp_file = os.path.join(project_dir, "expected-results.json")
    if not os.path.exists(exp_file):
        errors.append(f"Missing expected-results.json in {rel_path}")
        return errors, warnings

    valid_json, err_msg = validate_json_file(exp_file)
    if not valid_json:
        errors.append(f"Invalid JSON in {rel_path}/expected-results.json: {err_msg}")
        return errors, warnings

    with open(exp_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    for field in ["support_status"]:
        if field not in data:
            errors.append(f"expected-results.json in {rel_path} is missing required field: '{field}'")

    status = data.get("support_status")
    if status not in ("fully_supported", "roadmap", "unsupported"):
        errors.append(f"Invalid support_status '{status}' in {rel_path}")

    for field_name, label in [
        ("manifest_files", "manifest file"),
        ("lockfiles", "lockfile"),
        ("source_files", "source file"),
        ("crypto_files", "crypto file"),
    ]:
        for rel_fp in data.get(field_name, []):
            fp = os.path.join(project_dir, rel_fp)
            if not os.path.exists(fp):
                errors.append(f"Declared {label} not found: {rel_path}/{rel_fp}")

    for c in data.get("components", []):
        name = c.get("name")
        version = c.get("version")
        purl = c.get("purl")
        rel = c.get("relationship")

        if not name or not version:
            errors.append(f"Component missing name or version in {rel_path}: {c}")

        if purl and not PURL_REGEX.match(purl) and not purl.startswith("pkg:"):
            errors.append(f"Malformed PURL in {rel_path}: '{purl}'")

        if rel and rel not in ("direct", "transitive", "root", "parent", "base_image", "build_stage", "runtime_stage", "model_asset"):
            errors.append(f"Invalid component relationship '{rel}' for {name} in {rel_path}")

    # Validate CBOM crypto_assets
    for asset in data.get("crypto_assets", []):
        bom_ref = asset.get("bom-ref")
        name = asset.get("name")
        asset_type = asset.get("assetType")
        crypto_props = asset.get("cryptoProperties", {})
        loc = asset.get("location")

        if not bom_ref or not name:
            errors.append(f"Crypto asset missing bom-ref or name in {rel_path}: {asset}")

        if asset_type not in VALID_ASSET_TYPES:
            errors.append(f"Invalid crypto assetType '{asset_type}' for {name} in {rel_path}")
        else:
            if crypto_props.get("assetType") != asset_type:
                errors.append(f"Mismatched cryptoProperties.assetType for {name} in {rel_path}")
            required_sub = VALID_ASSET_TYPES[asset_type]
            if required_sub not in crypto_props:
                errors.append(f"Missing '{required_sub}' for {name} in {rel_path}")

        if loc and not os.path.exists(os.path.join(project_dir, loc)):
            errors.append(f"Crypto asset location not found: {rel_path}/{loc}")

    readme_path = os.path.join(project_dir, "README.md")
    parent_readme = os.path.join(os.path.dirname(project_dir), "README.md")
    if not os.path.exists(readme_path) and not os.path.exists(parent_readme):
        warnings.append(f"Missing README.md in {rel_path}")

    return errors, warnings


def check_for_empty_files(root_dir):
    empty_files = []
    for dirpath, _, filenames in os.walk(root_dir):
        if any(p.startswith(".") for p in dirpath.split(os.sep)):
            continue
        rel = os.path.relpath(dirpath, root_dir).replace("\\", "/")

        for fn in filenames:
            fp = os.path.join(dirpath, fn)
            if fn == "__init__.py" or "edge-cases/empty-project" in rel:
                continue
            try:
                if os.path.getsize(fp) == 0:
                    empty_files.append(os.path.join(rel, fn).replace("\\", "/"))
            except OSError:
                pass

    return empty_files


def main():
    parser = argparse.ArgumentParser(description="Validate consistency and integrity of XBOM CBOM sample inventory.")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable verbose diagnostic output.")
    args = parser.parse_args()

    print("==================================================")
    print("XBOM CBOM Repository Inventory - Validator")
    print(f"Repository Root: {REPO_ROOT}")
    print("==================================================")

    all_errors = []
    all_warnings = []
    total_projects = 0
    total_components = 0
    total_crypto_assets = 0

    for dirpath, _, filenames in os.walk(REPO_ROOT):
        if any(p.startswith(".") for p in dirpath.split(os.sep)) or "scripts" in dirpath.split(os.sep):
            continue

        if "expected-results.json" in filenames:
            total_projects += 1
            rel_path = os.path.relpath(dirpath, REPO_ROOT).replace("\\", "/")
            errors, warnings = validate_project(dirpath, rel_path)

            with open(os.path.join(dirpath, "expected-results.json"), "r", encoding="utf-8") as f:
                exp_data = json.load(f)
                comp_count = len(exp_data.get("components", []))
                crypto_count = len(exp_data.get("crypto_assets", []))
                total_components += comp_count
                total_crypto_assets += crypto_count

            if errors:
                all_errors.extend(errors)
                print(f"[FAIL] {rel_path} ({len(errors)} errors)")
                if args.verbose:
                    for err in errors:
                        print(f"       ERROR: {err}")
            elif args.verbose:
                print(f"[PASS] {rel_path} ({comp_count} SBOM, {crypto_count} CBOM assets)")

            all_warnings.extend(warnings)

    empty_files = check_for_empty_files(REPO_ROOT)
    for ef in empty_files:
        all_errors.append(f"Unexpected empty file detected: {ef}")

    print("\n--------------------------------------------------")
    print("Validation Summary:")
    print(f"  Total Projects Scanned:      {total_projects}")
    print(f"  Total SBOM Components:       {total_components}")
    print(f"  Total CBOM Crypto Assets:    {total_crypto_assets}")
    print(f"  Empty Files Found:           {len(empty_files)}")
    print(f"  Warnings:                    {len(all_warnings)}")
    print(f"  Errors:                      {len(all_errors)}")
    print("--------------------------------------------------")

    if all_errors:
        print("\nFAILURE DETAILS:")
        for err in all_errors:
            print(f"  - {err}")
        print("\nResult: VALIDATION FAILED")
        sys.exit(1)

    print("\nResult: ALL VALIDATION CHECKS PASSED (100% Consistent)")
    sys.exit(0)


if __name__ == "__main__":
    main()
