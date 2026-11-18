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

The XBOM SBOM Engine accurately identifies direct and transitive dependencies across modern package-management ecosystems.
This repository provides:

| Goal | How It's Achieved |
|---|---|
| **Known-good baselines** | Every sample ships with an `expected-results.json` that lists the exact components the scanner should emit. |
| **Broad ecosystem coverage** | **12 fully-supported ecosystems** (27 suites) today, 5 more on the roadmap. |
| **Modern 2026 Tooling** | First-class coverage for modern fast lockfiles: `uv.lock`, `bun.lock`, `pnpm-lock.yaml`, and `gradle.lockfile`. |
| **Edge-case coverage** | Dedicated `test-cases/` directory with monorepos, workspaces, pinned-vs-floating versions, optional/peer deps, and more. |
| **CI/CD integration** | Validation scripts exit non-zero on drift, so they plug straight into GitHub Actions or any CI pipeline. |
| **Living documentation** | [`INVENTORY_MATRIX.md`](xbom-sample-inventory/INVENTORY_MATRIX.md) catalogues every sample; [`TESTING_GUIDE.md`](xbom-sample-inventory/TESTING_GUIDE.md) explains how to run and extend the suite. |

---

## Repository Structure

```
xbom-sample-inventory/
├── README.md                        # Documentation reference
├── INVENTORY_MATRIX.md              # Full matrix of every sample project
├── TESTING_GUIDE.md                 # How to run and extend the test suite
├── VALIDATION_REPORT_TEMPLATE.md    # Template for scanner validation reports
├── LICENSE                          # Apache-2.0
│
├── fully-supported/                 # Production-ready ecosystem samples
│   ├── javascript-typescript/       #   npm, Yarn Classic, Yarn Berry, Shrinkwrap, Bun, pnpm
│   ├── python/                      #   pip, Poetry, Pipenv, Wheel metadata, uv
│   ├── golang/                      #   Go modules (go.mod, go.sum)
│   ├── java-maven/                  #   Simple POM, parent-child POM, JAR metadata, Gradle
│   ├── rust/                        #   Cargo workspace
│   ├── c-cpp-native/               #   Binary/PE/ELF metadata scanning
│   ├── containers-iac/             #   Dockerfile, Compose, Kubernetes, GitHub Actions
│   ├── ai-ml-models/               #   GGUF, SafeTensors, ONNX, Keras, TFLite, PyTorch
│   ├── php/                         #   Composer (composer.json, composer.lock)
│   ├── ruby/                        #   Bundler / RubyGems (Gemfile, Gemfile.lock)
│   ├── dotnet/                      #   NuGet (SampleApp.csproj, packages.lock.json)
│   └── swift-objectivec/            #   Swift PM (Package.resolved), CocoaPods (Podfile.lock)
│
├── roadmap/                         # Planned ecosystem samples (under active development)
│   ├── dart-flutter/                #   Pub (pubspec.lock, pubspec.yaml)
│   ├── elixir-erlang/               #   Mix (mix.lock), Rebar3 (rebar.lock)
│   ├── haskell/                     #   Cabal (cabal.project.freeze), Stack (stack.yaml.lock)
│   ├── r/                           #   CRAN (renv.lock)
│   └── cpp-package-managers/        #   Conan (conan.lock), vcpkg (vcpkg.json)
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
    ├── generate-inventory.py        #   Regenerates INVENTORY_MATRIX.md from disk
    └── run-engine-tests.py          #   Runs XBOM scanner and compares output
```

---

## Fully Supported Ecosystems

The following **12 ecosystems** (27 sample suites across 54 total test projects) are fully supported and validated:

| # | Ecosystem | Package Manager / Tool | Sample Project(s) |
|---|---|---|---|
| 1 | **JavaScript / TypeScript** | npm | `npm-project/` |
|   |  | Yarn Classic (v1) | `yarn-classic-project/` |
|   |  | Yarn Berry (v3+) | `yarn-berry-project/` |
|   |  | npm Shrinkwrap | `shrinkwrap-project/` |
|   |  | **pnpm (v6 lockfile)** | `pnpm-project/` |
|   |  | **Bun** | `bun-project/` |
| 2 | **Python** | pip | `pip-project/` |
|   |  | Poetry | `poetry-project/` |
|   |  | Pipenv | `pipenv-project/` |
|   |  | Wheel / METADATA | `wheel-metadata/` |
|   |  | **uv (fast lockfile)** | `uv-project/` |
| 3 | **Go** | Go Modules | `sample-app/` |
| 4 | **Java / JVM** | Maven (simple) | `simple-app/` |
|   |  | Maven (parent POM) | `parent-pom-app/` |
|   |  | JAR metadata | `jar-metadata/` |
|   |  | **Gradle (locked)** | `gradle-project/` |
| 5 | **Rust** | Cargo | `sample-workspace/` |
| 6 | **C / C++ / Native** | Binary metadata (ELF & PE) | `c-cpp-native/` |
| 7 | **Containers / IaC** | Docker | `docker/` |
|   |  | Docker Compose | `docker-compose/` |
|   |  | Kubernetes | `kubernetes/` |
|   |  | GitHub Actions | `github-actions/` |
| 8 | **AI / ML Models** | GGUF, SafeTensors, ONNX, Keras, TFLite, PyTorch | `ai-ml-models/` |
| 9 | **PHP** | Composer | `php/` (`composer.lock`) |
| 10 | **Ruby** | Bundler / RubyGems | `ruby/` (`Gemfile.lock`) |
| 11 | **C# / .NET** | NuGet | `dotnet/` (`packages.lock.json`, `SampleApp.csproj`) |
| 12 | **Swift / Objective-C** | Swift Package Manager & CocoaPods | `swift-objectivec/` (`Package.resolved`, `Podfile.lock`) |

---

## Roadmap Ecosystems

The following **5 ecosystems** are planned for upcoming XBOM engine releases.
Sample projects exist in the `roadmap/` directory:

| # | Ecosystem | Package Manager | Target Path |
|---|---|---|---|
| 1 | Dart / Flutter | pub | `roadmap/dart-flutter/` |
| 2 | Elixir / Erlang | Mix / Hex | `roadmap/elixir-erlang/` |
| 3 | Haskell | Cabal / Stack | `roadmap/haskell/` |
| 4 | R | renv | `roadmap/r/` |
| 5 | C++ Package Managers | Conan / vcpkg | `roadmap/cpp-package-managers/` |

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
==================================================
XBOM Sample Inventory - Consistency Validator
Repository Root: .../xbom-sample-inventory
==================================================

Validation Summary:
  Total Projects Scanned:    54
  Total Components Verified: 268
  Empty Files Found:         0
  Warnings:                  0
  Errors:                    0
--------------------------------------------------
Result: ALL VALIDATION CHECKS PASSED (100% Consistent)
```

---

## Security Notice

All dependencies in this repository are **pinned to known versions**. Some samples intentionally reference packages with known vulnerabilities to allow testing of CVE correlation engines:

- Vulnerability IDs and affected packages are documented in `expected-results.json` files where applicable.
- **Do not deploy any sample project to production environments.**
- No credentials, tokens, or private keys are stored in this repository.

---

## Contributing

To add a new ecosystem sample or test case:

1. Follow the directory structure of existing samples.
2. Provide at least one manifest file and one lockfile (if the ecosystem supports lockfiles).
3. Include minimal, realistic source code that references the declared dependencies.
4. Add an `expected-results.json` adhering to the standard schema (`project`, `support_status`, `components`).
5. Run `python xbom-sample-inventory/scripts/validate-inventory.py` to verify consistency.
6. Submit a pull request.

---

## License

This project is licensed under the Apache License 2.0. See [LICENSE](xbom-sample-inventory/LICENSE) for details.
