# XBOM Scanner Validation Report

> **Template** — Copy this file and fill in the sections below after running the engine test suite.

---

## Report Metadata

| Field | Value |
|---|---|
| **Report Date** | `YYYY-MM-DD HH:MM:SS UTC` |
| **Report Author** | `<name or CI pipeline>` |
| **Scanner Name** | XBOM CBOM + SBOM Engine |
| **Scanner Version** | `vX.Y.Z` |
| **Scanner Commit** | `<git short hash>` |
| **Inventory Commit** | `<git short hash of xbom-cbom-repo-inventory>` |
| **Inventory Fixture Version** | `2.1.0-cbom` |
| **Output Format** | CycloneDX 1.6 (SBOM + CBOM `cryptographic-asset`) |
| **Host OS** | `<e.g., Ubuntu 22.04 / Windows 11 / macOS 14>` |
| **Python Version** | `<e.g., 3.11.5>` |
| **Run Duration** | `<e.g., 2m 34s>` |

---

## Executive Summary

<!-- 
Provide a 2–3 sentence summary of the overall results.
Example: "The XBOM scanner v2.3.1 achieved a 94.7% component match rate across 
19 fully-supported sample projects. Two Java/Maven samples had partial matches due 
to missing transitive dependencies. All roadmap ecosystems correctly reported as unsupported."
-->

`<Write summary here>`

---

## Summary Table

### Overall Results

| Metric | Count | Percentage |
|---|---|---|
| **Total Projects Tested** | `<n>` | — |
| **PASS** ✅ | `<n>` | `<n>%` |
| **PARTIAL** ⚠️ | `<n>` | `<n>%` |
| **FAIL** ❌ | `<n>` | `<n>%` |
| **UNSUPPORTED** 🔮 | `<n>` | — |

### Results by Ecosystem

| Ecosystem | Projects | PASS | PARTIAL | FAIL | Match % |
|---|---|---|---|---|---|
| JavaScript / TypeScript | 4 | `<n>` | `<n>` | `<n>` | `<n>%` |
| Python | 4 | `<n>` | `<n>` | `<n>` | `<n>%` |
| Go | 1 | `<n>` | `<n>` | `<n>` | `<n>%` |
| Java / Maven | 3 | `<n>` | `<n>` | `<n>` | `<n>%` |
| Rust | 1 | `<n>` | `<n>` | `<n>` | `<n>%` |
| C / C++ / Native | 1 | `<n>` | `<n>` | `<n>` | `<n>%` |
| Containers / IaC | 4 | `<n>` | `<n>` | `<n>` | `<n>%` |
| AI / ML Models | 1 | `<n>` | `<n>` | `<n>` | `<n>%` |
| **Fully Supported Total** | **19** | `<n>` | `<n>` | `<n>` | `<n>%` |

### Roadmap Ecosystems

| Ecosystem | Status |
|---|---|
| PHP (Composer) | 🔮 UNSUPPORTED |
| Ruby (Bundler) | 🔮 UNSUPPORTED |
| .NET (NuGet) | 🔮 UNSUPPORTED |
| Dart / Flutter | 🔮 UNSUPPORTED |
| Swift / Obj-C | 🔮 UNSUPPORTED |
| Elixir / Erlang | 🔮 UNSUPPORTED |
| Haskell (Cabal) | 🔮 UNSUPPORTED |
| R (renv) | 🔮 UNSUPPORTED |
| Conan / vcpkg | 🔮 UNSUPPORTED |

---

## Detailed Per-Ecosystem Results

### JavaScript / TypeScript

#### npm-project — `fully-supported/javascript-typescript/npm-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 18 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |
| **Precision** | `<n>%` |
| **Recall** | `<n>%` |
| **F1 Score** | `<n>` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| express | 4.18.2 | ✓ | ✓ / ✗ | ✅ / ❌ |
| lodash | 4.17.21 | ✓ | ✓ / ✗ | ✅ / ❌ |
| axios | 1.6.2 | ✓ | ✓ / ✗ | ✅ / ❌ |
| ... | ... | ... | ... | ... |

</details>

---

#### yarn-classic-project — `fully-supported/javascript-typescript/yarn-classic-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 22 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### yarn-berry-project — `fully-supported/javascript-typescript/yarn-berry-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 20 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### shrinkwrap-project — `fully-supported/javascript-typescript/shrinkwrap-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 16 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### Python

#### pip-project — `fully-supported/python/pip-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 8 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### poetry-project — `fully-supported/python/poetry-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 19 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### pipenv-project — `fully-supported/python/pipenv-project/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 15 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### wheel-metadata — `fully-supported/python/wheel-metadata/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 4 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### Go

#### sample-app — `fully-supported/golang/sample-app/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 14 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### Java / Maven

#### simple-app — `fully-supported/java-maven/simple-app/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 8 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### parent-pom-app — `fully-supported/java-maven/parent-pom-app/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 12 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### jar-metadata — `fully-supported/java-maven/jar-metadata/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 3 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### Rust

#### sample-workspace — `fully-supported/rust/sample-workspace/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 22 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### C / C++ / Native

#### c-cpp-native — `fully-supported/c-cpp-native/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 3 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### Containers / IaC

#### docker — `fully-supported/containers-iac/docker/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 4 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### docker-compose — `fully-supported/containers-iac/docker-compose/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 5 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### kubernetes — `fully-supported/containers-iac/kubernetes/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 3 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

#### github-actions — `fully-supported/containers-iac/github-actions/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 8 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

### AI / ML Models

#### ai-ml-models — `fully-supported/ai-ml-models/`

| Metric | Value |
|---|---|
| **Status** | ✅ PASS / ⚠️ PARTIAL / ❌ FAIL |
| **Expected Components** | 6 |
| **Found Components** | `<n>` |
| **Match %** | `<n>%` |

<details>
<summary>Component Details</summary>

| Component | Version | Expected | Found | Status |
|---|---|---|---|---|
| ... | ... | ... | ... | ... |

</details>

---

## Dependency Accuracy Metrics

### Aggregate Metrics (Fully Supported Only)

| Metric | Value |
|---|---|
| **Total Expected Components** | `<n>` |
| **Total Found Components** | `<n>` |
| **True Positives** | `<n>` |
| **False Positives** | `<n>` |
| **False Negatives** | `<n>` |
| **Overall Precision** | `<n>%` |
| **Overall Recall** | `<n>%` |
| **Overall F1 Score** | `<n>` |
| **Component Match Rate** | `<n>%` |

### Accuracy by Relationship Type

| Relationship | Expected | Found | Match % |
|---|---|---|---|
| Direct | `<n>` | `<n>` | `<n>%` |
| Transitive | `<n>` | `<n>` | `<n>%` |

### Accuracy by Scope

| Scope | Expected | Found | Match % |
|---|---|---|---|
| Production | `<n>` | `<n>` | `<n>%` |
| Development | `<n>` | `<n>` | `<n>%` |
| Optional | `<n>` | `<n>` | `<n>%` |

### Version Accuracy

| Metric | Value |
|---|---|
| **Exact version match** | `<n> / <total>` (`<n>%`) |
| **Compatible version (within range)** | `<n> / <total>` (`<n>%`) |
| **Version mismatch** | `<n> / <total>` (`<n>%`) |
| **Version not reported** | `<n> / <total>` (`<n>%`) |

---

## Known Limitations

<!-- 
Document any known limitations of the XBOM scanner that are revealed by this test run.
Examples:
- Scanner does not resolve Maven parent POM inheritance across multiple levels.
- Yarn Berry PnP mode produces different results than node_modules mode.
- Git URL dependencies are detected but version is reported as "0.0.0".
-->

| # | Limitation | Affected Ecosystem | Affected Projects | Severity | Ticket |
|---|---|---|---|---|---|
| 1 | `<description>` | `<ecosystem>` | `<project paths>` | Low / Medium / High | `<JIRA/GitHub issue>` |
| 2 | `<description>` | `<ecosystem>` | `<project paths>` | Low / Medium / High | `<JIRA/GitHub issue>` |
| 3 | `<description>` | `<ecosystem>` | `<project paths>` | Low / Medium / High | `<JIRA/GitHub issue>` |

---

## Test Case Results

### Edge-Case Test Summary

| Test Case | Expected Behaviour | Actual Result | Status |
|---|---|---|---|
| Monorepo / Multi-Ecosystem | Detect all ecosystems in a single repo | `<result>` | ✅ / ⚠️ / ❌ |
| Workspace Projects | Resolve workspace-hoisted dependencies | `<result>` | ✅ / ⚠️ / ❌ |
| Pinned vs. Floating Versions | Report resolved versions, not ranges | `<result>` | ✅ / ⚠️ / ❌ |
| Optional & Peer Dependencies | Tag optional/peer scopes correctly | `<result>` | ✅ / ⚠️ / ❌ |
| Private Registry References | Detect packages even from private registries | `<result>` | ✅ / ⚠️ / ❌ |
| Git URL Dependencies | Detect git-sourced dependencies | `<result>` | ✅ / ⚠️ / ❌ |
| Path Dependencies | Detect local file/path dependencies | `<result>` | ✅ / ⚠️ / ❌ |
| Circular Dependencies | Handle cycles without infinite loops | `<result>` | ✅ / ⚠️ / ❌ |
| Aliased Packages | Resolve npm aliases to real packages | `<result>` | ✅ / ⚠️ / ❌ |
| Platform-Specific Deps | Detect conditional dependencies | `<result>` | ✅ / ⚠️ / ❌ |
| Deprecated Packages | Flag deprecated packages | `<result>` | ✅ / ⚠️ / ❌ |

---

## Appendix

### A. Raw Scanner Output

<!-- Link to or embed the raw scanner output files -->

| Project | Output File |
|---|---|
| npm-project | `results/npm-project-cyclonedx.json` |
| yarn-classic-project | `results/yarn-classic-project-cyclonedx.json` |
| ... | ... |

### B. Environment Details

```
$ python --version
Python 3.x.x

$ xbom --version
xbom vX.Y.Z (commit: abc1234)

$ uname -a  # or systeminfo on Windows
<full OS details>
```

### C. Script Invocation

```bash
# Inventory validation
python scripts/validate-inventory.py --strict --json > validation-results.json

# Engine tests
python scripts/run-engine-tests.py \
  --scanner-path /path/to/xbom \
  --output-format cyclonedx \
  --continue-on-failure \
  --parallel 4 \
  --report scan-report.json \
  --report-format json
```

### D. Changelog

| Date | Author | Description |
|---|---|---|
| `YYYY-MM-DD` | `<name>` | Initial report |
| | | |

---

*Report generated using the [XBOM Sample Inventory](https://github.com/cybertix/xbom-sample-inventory) test suite.*
