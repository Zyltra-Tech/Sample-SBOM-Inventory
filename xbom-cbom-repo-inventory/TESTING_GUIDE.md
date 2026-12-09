# XBOM CBOM Repository Inventory – Testing Guide

This guide explains how to validate the CBOM + SBOM sample inventory, run the XBOM scanner against every sample, interpret CBOM and SBOM results, add new cryptographic test cases, and integrate everything into CI/CD.

---

## Table of Contents

- [Prerequisites](#prerequisites)
- [Environment Setup](#environment-setup)
- [Running Inventory Validation](#running-inventory-validation)
- [Running Scanner Tests](#running-scanner-tests)
- [Interpreting Results](#interpreting-results)
- [Adding New Test Cases](#adding-new-test-cases)
- [Troubleshooting](#troubleshooting)
- [CI/CD Integration](#cicd-integration)

---

## Prerequisites

| Requirement | Minimum Version | Notes |
|---|---|---|
| **Python** | 3.8+ | Required for all validation and test scripts |
| **XBOM scanner binary** | Latest stable | Required only for engine tests (not for validation) |
| **Git** | 2.30+ | For cloning the repository |
| **JSON support** | Built-in | Python's `json` module; no extra packages needed |

> [!NOTE]
> The validation script (`validate-inventory.py`) has **zero external dependencies** — it uses only the Python standard library. The engine test script (`run-engine-tests.py`) also uses only the standard library but requires the XBOM scanner binary to be installed and accessible.

---

## Environment Setup

### 1. Clone the repository

```bash
git clone https://github.com/cybertix/xbom-cbom-repo-inventory.git
cd xbom-cbom-repo-inventory
```

### 2. Verify Python version

```bash
python --version
# Python 3.8.0 or higher
```

### 3. (Optional) Create a virtual environment

While the scripts have no dependencies beyond the standard library, a virtual environment keeps things tidy:

```bash
python -m venv .venv

# Linux / macOS
source .venv/bin/activate

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1
```

### 4. Verify the XBOM scanner

```bash
xbom --version
# xbom v2.x.x
```

If the scanner is not on your `PATH`, note its full path — you'll pass it via `--scanner-path`.

### 5. Verify the repository structure

```bash
python scripts/validate-inventory.py --dry-run
```

This prints what the script *would* check without actually running assertions.

---

## Running Inventory Validation

The validation script checks the **structural integrity** of the sample inventory — it does **not** invoke the XBOM scanner. Use it to confirm that:

- Every sample directory contains the expected manifest/lockfile files.
- Every sample has a valid `expected-results.json`.
- All `expected-results.json` files conform to the required schema.
- No build artifacts (`node_modules/`, `target/`, `__pycache__/`, etc.) are committed.

### Basic usage

```bash
python scripts/validate-inventory.py
```

### Options

| Flag | Description | Default |
|---|---|---|
| `--path <dir>` | Root path of the sample inventory | `.` (current directory) |
| `--category <name>` | Validate only one category: `fully-supported`, `roadmap`, or `test-cases` | All |
| `--ecosystem <name>` | Validate a single ecosystem (e.g., `python`, `rust`) | All |
| `--strict` | Fail on warnings (e.g., missing optional files) | Off |
| `--dry-run` | Print checks without running assertions | Off |
| `--json` | Output results as JSON | Off |
| `--verbose` | Print detailed file-level checks | Off |

### Example: Validate only Python samples

```bash
python scripts/validate-inventory.py --ecosystem python --verbose
```

### Expected output

```
=== XBOM Sample Inventory Validation ===

[PASS]  fully-supported/javascript-typescript/npm-project/
          ✓ package.json exists
          ✓ package-lock.json exists
          ✓ expected-results.json valid (18 components)
          ✓ Source files present (2 files)
          ✓ No build artifacts

[PASS]  fully-supported/javascript-typescript/yarn-classic-project/
          ...

[PASS]  fully-supported/python/pip-project/
          ✓ requirements.txt exists
          ✓ requirements.in exists
          ✓ expected-results.json valid (8 components)
          ✓ Source files present (2 files)
          ✓ No build artifacts

...

═══════════════════════════════════════════
  RESULTS
  ───────
  Fully Supported:  19 / 19  PASS
  Roadmap:           9 /  9  PRESENT (not validated)
  Test Cases:       11 / 11  PASS
  ───────
  ✅  Inventory validation PASSED
═══════════════════════════════════════════
```

### Exit codes

| Code | Meaning |
|---|---|
| `0` | All checks passed |
| `1` | One or more checks failed |
| `2` | Script error (bad arguments, missing directory, etc.) |

---

## Running Scanner Tests

The engine test script **invokes the XBOM scanner** on each sample project and compares its output against the corresponding `expected-results.json`.

### Basic usage

```bash
# Run combined SBOM + CBOM validation against a configured engine binary
python scripts/run-engine-tests.py \
  --engine-path /path/to/xbom \
  --mode combined \
  --format cyclonedx

# Run CBOM-only validation in mock simulation mode
python scripts/run-engine-tests.py --mock --mode cbom
```

### Options

| Flag | Description | Default |
|---|---|---|
| `--engine-path <path>` | Path to the XBOM scanner binary or CLI executable | None (triggers mock if omitted) |
| `--engine-args <args>` | Additional CLI flags passed to the scanner | None |
| `--mode <mode>` | Validation scope: `sbom`, `cbom`, or `combined` | `combined` |
| `--format <fmt>` | Scanner output format: `cyclonedx` or `spdx` | `cyclonedx` |
| `--target <path>` | Filter tests by project path (e.g. `cbom-crypto-assets`, `python`, `cbom-weak-deprecated`) | `all` |
| `--mock` | Run in mock simulation mode without requiring engine binary | Auto if no engine path |
| `--report-json <file>` | Path to output machine-readable JSON validation report | `validation-report.json` |
| `--report-md <file>` | Path to output Markdown validation report | `VALIDATION_REPORT.md` |

### Example: Test only Go with verbose output

```bash
python scripts/run-engine-tests.py \
  --scanner-path /usr/local/bin/xbom \
  --ecosystem golang \
  --verbose
```

### Example: Full run with JSON report

```bash
python scripts/run-engine-tests.py \
  --scanner-path ./xbom \
  --output-format cyclonedx \
  --continue-on-failure \
  --parallel 4 \
  --report results/scan-report.json \
  --report-format json
```

### Expected output

```
=== XBOM Engine Test Suite ===

Scanner: /usr/local/bin/xbom v2.3.1
Format:  CycloneDX 1.5
Date:    2024-12-01T10:30:00Z

[PASS]    fully-supported/javascript-typescript/npm-project/
            Expected: 18 components | Found: 18 components | Match: 100%

[PASS]    fully-supported/python/poetry-project/
            Expected: 19 components | Found: 19 components | Match: 100%

[PARTIAL] fully-supported/java-maven/parent-pom-app/
            Expected: 12 components | Found: 10 components | Match: 83%
            Missing: commons-logging:1.2, commons-codec:1.15

[UNSUPPORTED] roadmap/php-composer/
            Ecosystem not yet supported. Skipped.

...

═══════════════════════════════════════════════════
  RESULTS SUMMARY
  ───────────────
  PASS:         16 / 19  fully-supported projects
  PARTIAL:       2 / 19
  FAIL:          1 / 19
  UNSUPPORTED:   9 /  9  roadmap projects
  ───────────────
  ❌  Engine tests FAILED (1 failure, 2 partial)
═══════════════════════════════════════════════════
```

---

## Interpreting Results

Each sample project receives one of four result statuses:

### PASS ✅

The scanner detected **all** expected components with the correct names, versions, and relationships.

**Criteria:**
- 100% of direct components found with exact version match.
- 100% of transitive components found (version may be a compatible range).
- No unexpected components flagged as errors.

### PARTIAL ⚠️

The scanner detected **most** expected components but missed some, or detected extra components not in the baseline.

**Criteria:**
- ≥ 80% of expected components found.
- Missing components are listed in the report.
- This result warrants investigation but is not necessarily a scanner bug (the `expected-results.json` may need updating).

### FAIL ❌

The scanner **missed a significant number** of expected components, or produced clearly incorrect output.

**Criteria:**
- < 80% of expected components found, **or**
- Scanner exited with a non-zero exit code, **or**
- Output could not be parsed as valid CycloneDX/SPDX.

### UNSUPPORTED 🔮

The ecosystem is on the roadmap but **not yet implemented** in the XBOM scanner.

**Criteria:**
- Project is in the `roadmap/` directory.
- Scanner is not expected to produce results.
- Does not count toward pass/fail statistics.

### Accuracy Metrics

The engine test script calculates:

| Metric | Formula |
|---|---|
| **Precision** | True positives / (True positives + False positives) |
| **Recall** | True positives / (True positives + False negatives) |
| **F1 Score** | 2 × (Precision × Recall) / (Precision + Recall) |
| **Component Match %** | Found components / Expected components × 100 |

A **True Positive** is a component in both scanner output and `expected-results.json` with matching name and version.
A **False Positive** is a component in scanner output but not in `expected-results.json`.
A **False Negative** is a component in `expected-results.json` but missing from scanner output.

---

## Adding New Test Cases

### Step-by-step

1. **Choose the appropriate directory:**
   - `fully-supported/<ecosystem>/` — the scanner already handles this ecosystem.
   - `roadmap/<ecosystem>/` — the scanner does not yet support this ecosystem.
   - `test-cases/<scenario>/` — edge-case or cross-ecosystem tests.

2. **Create the project directory:**
   ```bash
   mkdir -p fully-supported/python/conda-project
   ```

3. **Add realistic project files:**
   - Manifest file(s) with **real, publicly available** package names and **pinned** versions.
   - Lockfile(s) with structurally valid content (at least 5–10 transitive dependencies).
   - Source file(s) that import/use the declared dependencies.
   - A `README.md` describing the sample.

4. **Create `expected-results.json`:**
   ```json
   {
     "ecosystem": "python",
     "manifest_files": ["environment.yml"],
     "source_of_truth": "Manually derived from manifest/lockfile",
     "fixture_version": "1.0.0",
     "components": [
       {
         "name": "numpy",
         "version": "1.24.3",
         "purl": "pkg:pypi/numpy@1.24.3",
         "relationship": "direct",
         "scope": "production",
         "source_file": "environment.yml"
       }
     ],
     "dependency_relationships": [
       {"from": "numpy", "to": "setuptools", "type": "depends-on"}
     ]
   }
   ```

5. **Update `INVENTORY_MATRIX.md`:**
   Add a row to the appropriate table with the project path, manifest files, and expected component count.

6. **Validate:**
   ```bash
   python scripts/validate-inventory.py --ecosystem python --verbose
   ```

7. **Test (if scanner supports the ecosystem):**
   ```bash
   python scripts/run-engine-tests.py --scanner-path /path/to/xbom --ecosystem python
   ```

8. **Commit and open a PR.**

### Checklist for new samples

- [ ] Uses only real, publicly available package names
- [ ] Versions are pinned (not floating ranges)
- [ ] Lockfile is structurally valid
- [ ] Source files import/use declared dependencies
- [ ] `expected-results.json` is present and valid
- [ ] `README.md` describes the sample
- [ ] No build artifacts committed
- [ ] No secrets, credentials, or tokens
- [ ] `INVENTORY_MATRIX.md` updated

---

## Troubleshooting

### Common Issues

#### 1. `validate-inventory.py` fails with "Missing expected-results.json"

**Cause:** A sample directory was created without the required results file.

**Fix:** Create `expected-results.json` in the sample directory using the schema documented in the [README](README.md#contributing).

---

#### 2. Scanner exits with "unsupported manifest type"

**Cause:** The XBOM scanner doesn't recognise the manifest file format.

**Fix:**
- Verify the manifest file is in a supported format (check scanner docs).
- If the ecosystem is on the roadmap, this is expected — the test will report **UNSUPPORTED**.

---

#### 3. Component match is < 100% but scanner appears correct

**Cause:** The `expected-results.json` may be outdated or incomplete.

**Fix:**
1. Re-examine the manifest and lockfile to determine the correct component list.
2. Update `expected-results.json`.
3. Bump the `fixture_version` field.
4. Re-run the test.

---

#### 4. Scanner hangs or times out

**Cause:** The scanner may be attempting network requests (e.g., resolving dependencies from a registry).

**Fix:**
- Use `--timeout <seconds>` to cap execution time.
- Check if the scanner has an `--offline` flag.
- Verify the sample doesn't reference private registries that are unreachable.

---

#### 5. "Permission denied" when running scripts on Windows

**Cause:** PowerShell execution policy may block `.py` scripts or the scanner binary.

**Fix:**
```powershell
# Run the script explicitly with Python
python scripts\validate-inventory.py

# If the scanner binary is blocked, check its properties
Get-ExecutionPolicy
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

---

#### 6. JSON parse errors in expected-results.json

**Cause:** Malformed JSON (trailing commas, unquoted keys, etc.).

**Fix:**
```bash
# Validate JSON syntax
python -m json.tool expected-results.json
```

---

#### 7. Lockfile validation warnings

**Cause:** Lockfiles in this repository are **intentionally abbreviated** — they contain enough transitive dependencies for testing but not necessarily every dependency a real install would produce.

**Fix:** These warnings are informational. The scanner should still detect the components that are present. If the warning is about a missing integrity hash, this is expected.

---

## CI/CD Integration

### GitHub Actions

Create `.github/workflows/validate-inventory.yml`:

```yaml
name: Validate Sample Inventory

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  validate-structure:
    name: Validate Inventory Structure
    runs-on: ubuntu-latest
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Run inventory validation
        run: python scripts/validate-inventory.py --strict --json > validation-results.json

      - name: Upload validation results
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: validation-results
          path: validation-results.json

  scanner-tests:
    name: Run Scanner Tests
    runs-on: ubuntu-latest
    needs: validate-structure
    steps:
      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: Download XBOM scanner
        run: |
          curl -sSL https://releases.cybertix.io/xbom/latest/xbom-linux-amd64 -o xbom
          chmod +x xbom

      - name: Run engine tests
        run: |
          python scripts/run-engine-tests.py \
            --scanner-path ./xbom \
            --output-format cyclonedx \
            --continue-on-failure \
            --parallel 4 \
            --report scan-report.md \
            --report-format markdown

      - name: Upload scan report
        uses: actions/upload-artifact@v4
        if: always()
        with:
          name: scan-report
          path: scan-report.md

      - name: Post results to PR
        if: github.event_name == 'pull_request'
        uses: marocchino/sticky-pull-request-comment@v2
        with:
          path: scan-report.md
```

### Key CI/CD considerations

| Concern | Recommendation |
|---|---|
| **Scanner version pinning** | Pin the scanner version in CI to avoid flaky tests from upstream changes. |
| **Parallel execution** | Use `--parallel 4` to speed up runs without overwhelming the CI runner. |
| **Timeout** | Set `--timeout 120` to prevent hung scanners from blocking the pipeline. |
| **Roadmap ecosystems** | Roadmap projects report **UNSUPPORTED** and do not affect the exit code. |
| **Artifact retention** | Upload JSON/Markdown reports as build artifacts for debugging. |
| **Branch protection** | Require the `validate-structure` job to pass before merging PRs. |
