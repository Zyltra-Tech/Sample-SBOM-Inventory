# XBOM Sample Inventory – Inventory Matrix

> A comprehensive catalogue of every sample project and test fixture in this repository.
> Use this document as the single source of truth for XBOM SBOM Engine regression testing.

**Last updated:** 2026-11-18  
**Dataset Version:** 2.0.0  
**Total Cataloged Projects:** 54  
**Total Documented Components:** 268

---

## Table of Contents

- [1. Fully Supported Ecosystems](#1-fully-supported-ecosystems)
- [2. Roadmap Ecosystems (Unsupported)](#2-roadmap-ecosystems-unsupported)
- [3. Dependency Complexity Test Cases](#3-dependency-complexity-test-cases)
- [4. Summary Statistics & File Type Coverage](#4-summary-statistics--file-type-coverage)

---

## 1. Fully Supported Ecosystems

These 8 ecosystems are production-ready. Every sample project is expected to pass all XBOM scanner tests.

| Project Path | Ecosystem | Manifests | Lockfiles | Direct Deps | Transitive Deps | Total Components | Status |
|---|---|---|---|:---:|:---:|:---:|:---:|
| `fully-supported/ai-ml-models/gguf` | ai-ml-models | — | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/keras` | ai-ml-models | — | — | 2 | 0 | 2 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/onnx` | ai-ml-models | — | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/pytorch` | ai-ml-models | — | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/safetensors` | ai-ml-models | — | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/tflite` | ai-ml-models | — | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/binary-fixtures/elf` | c-cpp-native | — | — | 3 | 0 | 3 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/binary-fixtures/pe` | c-cpp-native | — | — | 3 | 0 | 3 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/c-project` | c-cpp-native | `Makefile` | — | 4 | 0 | 4 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/cpp-project` | c-cpp-native | `CMakeLists.txt` | — | 2 | 0 | 2 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker-compose` | docker-compose | `docker-compose.yml` | — | 4 | 0 | 4 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/multi-stage` | docker | `Dockerfile` | — | 0 | 2 | 2 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/pinned-digest` | docker | `Dockerfile` | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/single-stage` | docker | `Dockerfile` | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/containers-iac/github-actions` | github-actions | `.github/workflows/ci.yml`, `.github/workflows/security.yml` | — | 6 | 0 | 6 | **PASS (Supported)** |
| `fully-supported/containers-iac/kubernetes` | kubernetes | `deployment.yaml`, `service.yaml` | — | 2 | 0 | 2 | **PASS (Supported)** |
| `fully-supported/dotnet` | nuget | `SampleApp.csproj`, `packages.config` | `packages.lock.json` | 4 | 1 | 5 | **PASS (Supported)** |
| `fully-supported/golang/sample-app` | golang | `go.mod` | `go.sum` | 6 | 9 | 15 | **PASS (Supported)** |
| `fully-supported/java-maven/gradle-project` | maven | `build.gradle` | `gradle.lockfile` | 3 | 0 | 3 | **PASS (Supported)** |
| `fully-supported/java-maven/jar-metadata` | maven | `MANIFEST.MF`, `pom.properties`, `sample-library-1.5.0.jar` | — | 1 | 0 | 1 | **PASS (Supported)** |
| `fully-supported/java-maven/parent-pom-app` | maven | `pom.xml`, `core/pom.xml`, `api/pom.xml` | — | 8 | 0 | 8 | **PASS (Supported)** |
| `fully-supported/java-maven/simple-app` | maven | `pom.xml` | — | 7 | 0 | 8 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/bun-project` | npm | `package.json` | `bun.lock` | 2 | 0 | 2 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/npm-project` | npm | `package.json` | `package-lock.json` | 12 | 6 | 18 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/pnpm-project` | npm | `package.json` | `pnpm-lock.yaml` | 2 | 0 | 2 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/shrinkwrap-project` | npm | `package.json` | `npm-shrinkwrap.json` | 3 | 4 | 7 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/yarn-berry-project` | npm | `package.json`, `.yarnrc.yml` | `yarn.lock` | 5 | 2 | 7 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/yarn-classic-project` | npm | `package.json` | `yarn.lock` | 7 | 12 | 19 | **PASS (Supported)** |
| `fully-supported/php` | composer | `composer.json` | `composer.lock` | 4 | 3 | 7 | **PASS (Supported)** |
| `fully-supported/python/pip-project` | pypi | `requirements.txt`, `requirements.in`, `constraints.txt`, `requirements-dev.txt` | — | 11 | 0 | 11 | **PASS (Supported)** |
| `fully-supported/python/pipenv-project` | pypi | `Pipfile` | `Pipfile.lock` | 4 | 9 | 13 | **PASS (Supported)** |
| `fully-supported/python/poetry-project` | pypi | `pyproject.toml` | `poetry.lock` | 9 | 13 | 22 | **PASS (Supported)** |
| `fully-supported/python/uv-project` | pypi | `pyproject.toml` | `uv.lock` | 3 | 0 | 3 | **PASS (Supported)** |
| `fully-supported/python/wheel-metadata` | pypi | `METADATA`, `xbom_sample_library-1.0.0-py3-none-any.whl` | — | 5 | 0 | 5 | **PASS (Supported)** |
| `fully-supported/ruby` | rubygems | `Gemfile` | `Gemfile.lock` | 5 | 0 | 5 | **PASS (Supported)** |
| `fully-supported/rust/sample-workspace` | cargo | `Cargo.toml`, `crates/core/Cargo.toml`, `crates/cli/Cargo.toml` | `Cargo.lock` | 7 | 9 | 16 | **PASS (Supported)** |
| `fully-supported/swift-objectivec` | swift-pm-cocoapods | — | `Package.resolved`, `Podfile.lock` | 3 | 0 | 3 | **PASS (Supported)** |

---

## 2. Roadmap Ecosystems (Unsupported)

> [!WARNING]
> **ROADMAP — NOT CURRENTLY SUPPORTED**
> These ecosystems exist as reference fixtures for future parser implementations.
> The XBOM scanner must report **UNSUPPORTED** for these samples.

| Project Path | Ecosystem | Manifests | Lockfiles | Expected Components | Target Phase | Status |
|---|---|---|---|:---:|:---:|:---:|
| `roadmap/cpp-package-managers/conan` | conan | `conanfile.txt` | `conan.lock` | 3 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/cpp-package-managers/vcpkg` | vcpkg | `vcpkg.json` | — | 3 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/dart-flutter` | pub | `pubspec.yaml` | `pubspec.lock` | 6 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/elixir-erlang` | hex | — | `mix.lock`, `rebar.lock` | 3 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/haskell` | hackage | — | `cabal.project.freeze`, `stack.yaml.lock` | 3 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/r` | cran | — | `renv.lock` | 3 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |

---

## 3. Dependency Complexity Test Cases

These 11 dedicated test fixtures exercise edge cases, syntax variations, and dependency graph complexities.

| Test Category | Project Path | Description | Manifests / Lockfiles | Components | Expected Engine Behavior |
|---|---|---|---|:---:|---|
| **dev-dependencies** | `test-cases/dev-dependencies` | Tests strict classification of devDependencies (scope=optional) vs production dependencies (scope=required). | Custom | 4 | Correct Resolution & Scope |
| **direct-dependencies** | `test-cases/direct-dependencies` | Tests pure direct dependencies with zero transitive sub-dependencies. | Custom | 2 | Correct Resolution & Scope |
| **duplicate-dependencies** | `test-cases/duplicate-dependencies` | Tests multi-version coexistence of the same package name (semver 6.3.1 vs semver 7.5.4). | Custom | 4 | Correct Resolution & Scope |
| **edge-cases** | `test-cases/edge-cases` | Tests empty manifest resilience and cycle detection in dependency graphs without infinite recursion. | Custom | 2 | Correct Resolution & Scope |
| **git-dependencies** | `test-cases/git-dependencies` | Tests resolution of packages sourced directly from Git repository URLs and commit revisions. | Custom | 2 | Correct Resolution & Scope |
| **local-dependencies** | `test-cases/local-dependencies` | Tests file: and relative path dependencies to ensure internal libraries are cataloged without registry lookup failure. | Custom | 2 | Correct Resolution & Scope |
| **malformed-manifests** | `test-cases/malformed-manifests` | Tests parser error recovery and safe failure without engine crash or unhandled exception. | Custom | 0 | Safe Recovery / Parse Error |
| **optional-dependencies** | `test-cases/optional-dependencies` | Tests optionalDependencies classification as scope=optional vs required dependencies. | Custom | 2 | Correct Resolution & Scope |
| **scoped-packages** | `test-cases/scoped-packages` | Tests handling of scoped npm packages (@namespace/package-name) and URL encoding in PURLs. | Custom | 3 | Correct Resolution & Scope |
| **transitive-dependencies** | `test-cases/transitive-dependencies` | Tests deep multi-tier transitive dependency graph (express -> accepts -> mime-types -> mime-db). | Custom | 5 | Correct Resolution & Scope |
| **version-conflicts** | `test-cases/version-conflicts` | Tests resolution of conflicting nested version constraints. | Custom | 6 | Correct Resolution & Scope |

---

## 4. Summary Statistics & File Type Coverage

### Project Counts by Category

| Category | Projects | Total Expected Components | Expected Scanner Verdict |
|---|:---:|:---:|:---:|
| **Fully Supported Ecosystems** | 37 | 215 (144 direct + 70 transitive) | **PASS** |
| **Roadmap Ecosystems** | 6 | 21 | **UNSUPPORTED** |
| **Complexity Test Cases** | 11 | 32 | **PASS / SAFE RECOVERY** |
| **Total** | **54** | **268** | — |

### File Type & Format Coverage

| File Type / Format | Count in Suite | Ecosystems Covered |
|---|:---:|---|
| `package.json` | 15+ | npm, Yarn, Test Cases |
| `package-lock.json` | 10+ | npm schemas v1, v2, v3 |
| `yarn.lock` | 2 | Yarn Classic (v1), Yarn Berry (v2/v3/v4) |
| `npm-shrinkwrap.json` | 1 | Production npm shrinkwrap lock |
| `requirements.txt` / `requirements.in` | 4+ | pip, constraints, markers, hashes |
| `pyproject.toml` / `poetry.lock` | 1 each | Poetry TOML specifications |
| `Pipfile` / `Pipfile.lock` | 1 each | Pipenv JSON lock specification |
| `.whl` (Wheel metadata) | 1 | Python compiled archive `METADATA` |
| `go.mod` / `go.sum` | 2 | Go modules and `h1:` cryptographic tree hashes |
| `pom.xml` | 4 | Maven single POM, multi-module parent/child POMs |
| `.jar` (Archive metadata) | 1 | JAR `MANIFEST.MF` and Maven `pom.properties` |
| `Cargo.toml` / `Cargo.lock` | 3 / 1 | Rust workspace and Cargo lockfile v3 |
| Native Binaries (`.so`, `.dll`) | 2 | ELF 64-bit `DT_NEEDED`, PE32 Import Table |
| `Dockerfile` | 3 | Single-stage, multi-stage, pinned SHA-256 digest |
| `docker-compose.yml` | 1 | Docker Compose multi-service images |
| Kubernetes YAML | 2 | K8s Deployment & Service image declarations |
| GitHub Actions (`.github/workflows/*.yml`) | 2 | CI/CD pipeline `uses:` action steps |
| AI/ML Models | 6 | GGUF, SafeTensors, ONNX, PyTorch, TFLite, Keras |
| Roadmap Manifests | 12+ | Composer, Gemfile, NuGet, Pub, SPM, Mix, Cabal, R, Conan, vcpkg |

