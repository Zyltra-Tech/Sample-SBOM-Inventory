# XBOM Sample Inventory – Enterprise SBOM Engine Regression Dataset

[![License: Apache-2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](xbom-sample-inventory/LICENSE)
[![Validation](https://img.shields.io/badge/Inventory-Validated-brightgreen.svg)](#quick-start)

A **permanent regression-testing dataset** for the [XBOM SBOM Engine](https://github.com/cybertix/xbom).
Every sample in this repository is a self-contained, realistic project whose dependency graph has been manually catalogued so the XBOM scanner output can be compared against a known-good baseline.

> [!NOTE]
> This repository contains **sample projects only** — no production code, no real secrets, no malware.
> All files are safe to clone, inspect, and scan.

---

## Table of Contents

- [Purpose](#purpose)
- [Repository Structure](#repository-structure)
- [Fully Supported Ecosystems](#fully-supported-ecosystems)
- [Roadmap Ecosystems](#roadmap-ecosystems)
- [Quick Start](#quick-start)
- [Security Notice](#security-notice)
- [Contributing](#contributing)
- [License](#license)

---

## Purpose

The XBOM SBOM Engine must accurately identify every direct and transitive dependency in a wide range of package-management ecosystems.
This repository provides:

| Goal | How It's Achieved |
|---|---|
| **Known-good baselines** | Every sample ships with an `expected-results.json` that lists the exact components the scanner should emit. |
| **Broad ecosystem coverage** | 8 fully-supported ecosystems today, 9 more on the roadmap. |
| **Edge-case coverage** | Dedicated `test-cases/` directory with monorepos, workspaces, pinned-vs-floating versions, optional/peer deps, and more. |
| **CI/CD integration** | Validation scripts exit non-zero on drift, so they plug straight into GitHub Actions or any CI pipeline. |
| **Living documentation** | [`INVENTORY_MATRIX.md`](xbom-sample-inventory/INVENTORY_MATRIX.md) catalogues every sample; [`TESTING_GUIDE.md`](xbom-sample-inventory/TESTING_GUIDE.md) explains how to run and extend the suite. |

---

## Repository Structure

```
xbom-sample-inventory/
├── README.md                        # This file
├── INVENTORY_MATRIX.md              # Full matrix of every sample project
├── TESTING_GUIDE.md                 # How to run and extend the test suite
├── VALIDATION_REPORT_TEMPLATE.md    # Template for scanner validation reports
├── LICENSE                          # Apache-2.0
│
├── fully-supported/                 # Production-ready ecosystem samples
│   ├── javascript-typescript/       #   npm, Yarn Classic, Yarn Berry, Shrinkwrap
│   ├── python/                      #   pip, Poetry, Pipenv, Wheel metadata
│   ├── golang/                      #   Go modules
│   ├── java-maven/                  #   Simple POM, parent-child POM, JAR metadata
│   ├── rust/                        #   Cargo workspace
│   ├── c-cpp-native/               #   Binary/PE/ELF metadata scanning
│   ├── containers-iac/             #   Dockerfile, Compose, Kubernetes, GitHub Actions
│   └── ai-ml-models/               #   ONNX, SafeTensors, Pickle model metadata
│
├── roadmap/                         # Planned ecosystem samples (not yet scanned)
│   ├── php/
│   ├── ruby/
│   ├── dotnet/
│   ├── dart-flutter/
│   ├── swift-objectivec/
│   ├── elixir-erlang/
│   ├── haskell/
│   ├── r/
│   └── cpp-package-managers/
│
├── test-cases/                      # Dedicated scenario & edge-case test suites
│   ├── direct-dependencies/
│   ├── transitive-dependencies/
│   ├── duplicate-dependencies/
│   ├── version-conflicts/
│   ├── scoped-packages/
│   ├── git-dependencies/
│   ├── local-dependencies/
│   ├── optional-dependencies/
│   ├── dev-dependencies/
│   ├── malformed-manifests/
│   └── edge-cases/
│
├── expected-results/                # Centralized ground truth baselines
│   ├── language-detection/
│   ├── dependency-extraction/
│   ├── dependency-relationships/
│   ├── cyclonedx/
│   └── spdx/
│
└── scripts/                         # Automation & validation tooling
    ├── validate-inventory.py        #   Checks repo structure & expected-results files
    └── run-engine-tests.py          #   Runs XBOM scanner and compares output
```

---

## Fully Supported Ecosystems

The following **8 ecosystems** (19 sample projects) are fully supported and tested:

| # | Ecosystem | Package Manager | Sample Project(s) |
|---|---|---|---|
| 1 | **JavaScript / TypeScript** | npm | `npm-project/` |
|   |  | Yarn Classic (v1) | `yarn-classic-project/` |
|   |  | Yarn Berry (v3+) | `yarn-berry-project/` |
|   |  | npm Shrinkwrap | `shrinkwrap-project/` |
| 2 | **Python** | pip | `pip-project/` |
|   |  | Poetry | `poetry-project/` |
|   |  | Pipenv | `pipenv-project/` |
|   |  | Wheel / METADATA | `wheel-metadata/` |
| 3 | **Go** | Go Modules | `sample-app/` |
| 4 | **Java / Maven** | Maven (simple) | `simple-app/` |
|   |  | Maven (parent POM) | `parent-pom-app/` |
|   |  | JAR metadata | `jar-metadata/` |
| 5 | **Rust** | Cargo | `sample-workspace/` |
| 6 | **C / C++ / Native** | Binary metadata | `c-cpp-native/` |
| 7 | **Containers / IaC** | Docker | `docker/` |
|   |  | Docker Compose | `docker-compose/` |
|   |  | Kubernetes | `kubernetes/` |
|   |  | GitHub Actions | `github-actions/` |
| 8 | **AI / ML Models** | ONNX, SafeTensors, etc. | `ai-ml-models/` |

---

## Roadmap Ecosystems

The following **9 ecosystems** are planned for future XBOM support.
Sample projects exist in the `roadmap/` directory but are marked **UNSUPPORTED** in test results.

| # | Ecosystem | Package Manager | Target Path |
|---|---|---|---|
| 1 | PHP | Composer | `roadmap/php/` |
| 2 | Ruby | Bundler | `roadmap/ruby/` |
| 3 | .NET | NuGet | `roadmap/dotnet/` |
| 4 | Dart / Flutter | pub | `roadmap/dart-flutter/` |
| 5 | Swift / Obj-C | CocoaPods / SPM | `roadmap/swift-objectivec/` |
| 6 | Elixir / Erlang | Mix / Hex | `roadmap/elixir-erlang/` |
| 7 | Haskell | Cabal / Stack | `roadmap/haskell/` |
| 8 | R | renv | `roadmap/r/` |
| 9 | Conan / vcpkg | Conan / vcpkg | `roadmap/cpp-package-managers/` |

---

## Quick Start

### Prerequisites

- **Python 3.8+** (for validation scripts)
- **XBOM scanner binary** (for engine tests)
- **Git** (to clone this repo)

### 1. Clone the repository

```bash
git clone https://github.com/Zyltra-Tech/Sample-SBOM-Inventory.git
cd Sample-SBOM-Inventory
```

### 2. Validate the inventory structure

This checks that every sample project has the required manifest files, source files, and `expected-results.json`:

```bash
python xbom-sample-inventory/scripts/validate-inventory.py
```

Expected output:

```
[PASS]  fully-supported/javascript-typescript/npm-project/
[PASS]  fully-supported/javascript-typescript/yarn-classic-project/
...
All 50 projects validated.
```

### 3. Run engine tests against the XBOM scanner

```bash
# Run against a configured engine binary
python xbom-sample-inventory/scripts/run-engine-tests.py \
  --engine-path /path/to/xbom \
  --format cyclonedx

# Or run in mock simulation mode to test the validation harness
python xbom-sample-inventory/scripts/run-engine-tests.py --mock
```

This will:

1. Invoke the XBOM scanner on every sample project.
2. Parse the scanner's CycloneDX (or SPDX) output.
3. Compare detected components against each project's `expected-results.json`.
4. Print a summary and exit non-zero if any fully-supported sample fails.

See [TESTING_GUIDE.md](xbom-sample-inventory/TESTING_GUIDE.md) for detailed instructions, CI/CD integration, and troubleshooting.

---

## Security Notice

> [!IMPORTANT]
> **This repository is safe to use in any environment.**

- ✅ All package names and versions reference **real, publicly available** packages.
- ✅ All source code is **sample-only** — it demonstrates imports but performs no real work.
- ✅ **No secrets, credentials, API keys, or tokens** are included anywhere in this repository.
- ✅ **No malware, exploit code, or dangerous scripts** are present.
- ✅ **No `node_modules/`, virtual environments, or build artifacts** are committed.
- ✅ Lockfiles are **structurally valid** but may not include every transitive dependency a real install would produce.

If you discover any content that violates these guarantees, please open an issue immediately.

---

## Contributing

We welcome contributions! Here's how to add a new ecosystem or test case:

### Adding a New Ecosystem Sample

1. **Create the project directory** under the appropriate parent:
   - `fully-supported/<ecosystem>/` for production-ready ecosystems.
   - `roadmap/<ecosystem>/` for planned ecosystems.

2. **Include realistic files:**
   - Manifest file(s) (e.g., `package.json`, `pom.xml`, `go.mod`).
   - Lockfile(s) where applicable.
   - Source file(s) that `import`/`require` the declared dependencies.
   - A `README.md` describing the sample.

3. **Create `expected-results.json`** documenting every component the scanner should detect:
   ```json
   {
     "ecosystem": "your-ecosystem",
     "manifest_files": ["manifest-file"],
     "source_of_truth": "Manually derived from manifest/lockfile",
     "fixture_version": "1.0.0",
     "components": [
       {
         "name": "real-package-name",
         "version": "1.2.3",
         "purl": "pkg:type/name@version",
         "relationship": "direct",
         "scope": "production",
         "source_file": "manifest-file"
       }
     ]
   }
   ```

4. **Update [`INVENTORY_MATRIX.md`](xbom-sample-inventory/INVENTORY_MATRIX.md)** with the new project row.

5. **Run validation** to ensure everything is wired up:
   ```bash
   python xbom-sample-inventory/scripts/validate-inventory.py
   ```

6. **Open a pull request** with a clear description of the ecosystem and versions used.

### Guidelines

- Use **only real, publicly available** package names and valid version numbers.
- **Pin versions** wherever possible (`1.2.3`, not `^1.2.3`).
- Include **at least 3–5 direct dependencies** and **5–10 transitive dependencies** in lockfiles.
- Never commit `node_modules/`, `target/`, `__pycache__/`, or similar build artifacts.
- Never include real secrets, credentials, or tokens.

---

## License

This project is licensed under the **Apache License 2.0** — see the [LICENSE](xbom-sample-inventory/LICENSE) file for details.

```
Copyright 2024 Cybertix

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```
