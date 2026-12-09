# XBOM CBOM Repository Inventory – Inventory Matrix

> A comprehensive catalogue of every sample project, cryptographic fixture, and test case in this repository.
> Use this document as the single source of truth for XBOM CBOM + SBOM Engine regression testing.

**Last updated:** 2026-12-09  
**Dataset Version:** 2.1.0-cbom  
**Total Cataloged Projects:** 61  
**Total Documented SBOM Components:** 268  
**Total Documented CBOM Cryptographic Assets:** 126 (100 algorithms, 5 certificates, 5 key-material, 16 protocols)

---

## Table of Contents

- [1. Fully Supported Ecosystems & CBOM Fixtures](#1-fully-supported-ecosystems--cbom-fixtures)
- [2. Roadmap Ecosystems (Unsupported)](#2-roadmap-ecosystems-unsupported)
- [3. Complexity & CBOM Policy Test Cases](#3-complexity--cbom-policy-test-cases)
- [4. Summary Statistics & Cryptographic Asset Coverage](#4-summary-statistics--cryptographic-asset-coverage)

---

## 1. Fully Supported Ecosystems & CBOM Fixtures

These projects are production-ready test targets for repository-level CBOM cryptographic asset extraction and SBOM dependency scanning.

| Project Path | Ecosystem | Manifests / Crypto Files | Lockfiles | SBOM Components | CBOM Crypto Assets | Status |
|---|---|---|---|:---:|:---:|:---:|
| `fully-supported/ai-ml-models/gguf` | ai-ml-models | — | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/keras` | ai-ml-models | — | — | 2 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/onnx` | ai-ml-models | — | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/pytorch` | ai-ml-models | — | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/safetensors` | ai-ml-models | — | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/ai-ml-models/tflite` | ai-ml-models | — | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/binary-fixtures/elf` | c-cpp-native | — | — | 3 | 0 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/binary-fixtures/pe` | c-cpp-native | — | — | 3 | 0 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/c-project` | c-cpp-native | `Makefile` | — | 4 | 2 | **PASS (Supported)** |
| `fully-supported/c-cpp-native/cpp-project` | c-cpp-native | `CMakeLists.txt` | — | 2 | 4 | **PASS (Supported)** |
| `fully-supported/cbom-crypto-assets/key-material` | cbom-key-material | `keys/ecdsa-p256-public.pem`, `keys/rsa-2048-public.pem`, `keys/id_ed25519.pub`, `keys/jwks.json` | — | 0 | 6 | **PASS (Supported)** |
| `fully-supported/cbom-crypto-assets/pqc-hybrid` | cbom-pqc | `configs/pqc-tls.yaml` | — | 0 | 5 | **PASS (Supported)** |
| `fully-supported/cbom-crypto-assets/tls-ssh-configs` | cbom-protocols | `configs/nginx-tls.conf`, `configs/sshd_config`, `configs/openssl.cnf` | — | 0 | 7 | **PASS (Supported)** |
| `fully-supported/cbom-crypto-assets/x509-certificates` | cbom-certificates | `certs/api-ecdsa-p256.crt`, `certs/ca-rsa-2048.crt`, `certs/legacy-rsa-1024.crt`, `certs/service.csr` | — | 0 | 6 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker-compose` | docker-compose | `docker-compose.yml`, `tls/service.crt` | — | 4 | 3 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/multi-stage` | docker | `Dockerfile` | — | 2 | 0 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/pinned-digest` | docker | `Dockerfile` | — | 1 | 1 | **PASS (Supported)** |
| `fully-supported/containers-iac/docker/single-stage` | docker | `Dockerfile`, `nginx-tls.conf` | — | 1 | 3 | **PASS (Supported)** |
| `fully-supported/containers-iac/github-actions` | github-actions | `.github/workflows/ci.yml`, `.github/workflows/security.yml` | — | 6 | 1 | **PASS (Supported)** |
| `fully-supported/containers-iac/kubernetes` | kubernetes | `deployment.yaml`, `service.yaml`, `tls-secret.yaml` | — | 2 | 3 | **PASS (Supported)** |
| `fully-supported/dotnet` | nuget | `SampleApp.csproj`, `packages.config` | `packages.lock.json` | 5 | 4 | **PASS (Supported)** |
| `fully-supported/golang/sample-app` | golang | `go.mod` | `go.sum` | 15 | 5 | **PASS (Supported)** |
| `fully-supported/java-maven/gradle-project` | maven | `build.gradle` | `gradle.lockfile` | 3 | 3 | **PASS (Supported)** |
| `fully-supported/java-maven/jar-metadata` | maven | `MANIFEST.MF`, `pom.properties`, `sample-library-1.5.0.jar` | — | 1 | 0 | **PASS (Supported)** |
| `fully-supported/java-maven/parent-pom-app` | maven | `pom.xml`, `core/pom.xml`, `api/pom.xml` | — | 8 | 2 | **PASS (Supported)** |
| `fully-supported/java-maven/simple-app` | maven | `pom.xml` | — | 8 | 4 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/bun-project` | npm | `package.json` | `bun.lock` | 2 | 2 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/npm-project` | npm | `package.json` | `package-lock.json` | 18 | 4 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/pnpm-project` | npm | `package.json` | `pnpm-lock.yaml` | 2 | 2 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/shrinkwrap-project` | npm | `package.json` | `npm-shrinkwrap.json` | 7 | 1 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/yarn-berry-project` | npm | `package.json`, `.yarnrc.yml` | `yarn.lock` | 7 | 2 | **PASS (Supported)** |
| `fully-supported/javascript-typescript/yarn-classic-project` | npm | `package.json` | `yarn.lock` | 19 | 3 | **PASS (Supported)** |
| `fully-supported/php` | composer | `composer.json` | `composer.lock` | 7 | 4 | **PASS (Supported)** |
| `fully-supported/python/pip-project` | pypi | `requirements.txt`, `requirements.in`, `constraints.txt`, `requirements-dev.txt` | — | 11 | 4 | **PASS (Supported)** |
| `fully-supported/python/pipenv-project` | pypi | `Pipfile` | `Pipfile.lock` | 13 | 3 | **PASS (Supported)** |
| `fully-supported/python/poetry-project` | pypi | `pyproject.toml` | `poetry.lock` | 22 | 2 | **PASS (Supported)** |
| `fully-supported/python/uv-project` | pypi | `pyproject.toml` | `uv.lock` | 3 | 2 | **PASS (Supported)** |
| `fully-supported/python/wheel-metadata` | pypi | `METADATA`, `xbom_sample_library-1.0.0-py3-none-any.whl` | — | 5 | 0 | **PASS (Supported)** |
| `fully-supported/ruby` | rubygems | `Gemfile` | `Gemfile.lock` | 5 | 4 | **PASS (Supported)** |
| `fully-supported/rust/sample-workspace` | cargo | `Cargo.toml`, `crates/core/Cargo.toml`, `crates/cli/Cargo.toml` | `Cargo.lock` | 16 | 6 | **PASS (Supported)** |
| `fully-supported/swift-objectivec` | swift-pm-cocoapods | — | `Package.resolved`, `Podfile.lock` | 3 | 4 | **PASS (Supported)** |

---

## 2. Roadmap Ecosystems (Unsupported)

> [!WARNING]
> **ROADMAP — NOT CURRENTLY SUPPORTED**
> These ecosystems exist as reference fixtures for future parser implementations.

| Project Path | Ecosystem | Manifests | Lockfiles | Expected Components | CBOM Assets | Target Phase | Status |
|---|---|---|---|:---:|:---:|:---:|:---:|
| `roadmap/cpp-package-managers/conan` | conan | `conanfile.txt` | `conan.lock` | 3 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/cpp-package-managers/vcpkg` | vcpkg | `vcpkg.json` | — | 3 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/dart-flutter` | pub | `pubspec.yaml` | `pubspec.lock` | 6 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/elixir-erlang` | hex | — | `mix.lock`, `rebar.lock` | 3 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/haskell` | hackage | — | `cabal.project.freeze`, `stack.yaml.lock` | 3 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |
| `roadmap/r` | cran | — | `renv.lock` | 3 | 0 | Phase 3/4 | 🔮 **UNSUPPORTED (Roadmap)** |

---

## 3. Complexity & CBOM Policy Test Cases

These dedicated test fixtures exercise dependency graph edge cases as well as weak/deprecated cryptography, PQC readiness, and multi-layer TLS CBOM linking.

| Test Category | Project Path | Description | SBOM Components | CBOM Crypto Assets | Expected Engine Behavior |
|---|---|---|:---:|:---:|---|
| **cbom-multi-layer-tls** | `test-cases/cbom-multi-layer-tls` | Tests multi-layer CBOM reference linking across TLS protocol, cipher suite, algorithms, and X.509 certificate. | 0 | 5 | CBOM Asset & Policy Classification |
| **cbom-quantum-vulnerable** | `test-cases/cbom-quantum-vulnerable` | Tests NIST quantum security level classification across Shor-vulnerable asymmetric, Grover-affected, and PQC algorithms. | 0 | 6 | CBOM Asset & Policy Classification |
| **cbom-weak-deprecated** | `test-cases/cbom-weak-deprecated` | Tests detection of broken hashes (MD5, SHA-1), insecure ciphers/modes (3DES, RC4, AES-128-ECB), and deprecated TLS/SSL protocols. | 0 | 7 | CBOM Asset & Policy Classification |
| **dev-dependencies** | `test-cases/dev-dependencies` | Tests strict classification of devDependencies (scope=optional) vs production dependencies (scope=required). | 4 | 0 | Correct Resolution & Scope |
| **direct-dependencies** | `test-cases/direct-dependencies` | Tests pure direct dependencies with zero transitive sub-dependencies. | 2 | 0 | Correct Resolution & Scope |
| **duplicate-dependencies** | `test-cases/duplicate-dependencies` | Tests multi-version coexistence of the same package name (semver 6.3.1 vs semver 7.5.4). | 4 | 0 | Correct Resolution & Scope |
| **edge-cases** | `test-cases/edge-cases` | Tests empty manifest resilience and cycle detection in dependency graphs without infinite recursion. | 2 | 0 | Correct Resolution & Scope |
| **git-dependencies** | `test-cases/git-dependencies` | Tests resolution of packages sourced directly from Git repository URLs and commit revisions. | 2 | 0 | Correct Resolution & Scope |
| **local-dependencies** | `test-cases/local-dependencies` | Tests file: and relative path dependencies to ensure internal libraries are cataloged without registry lookup failure. | 2 | 0 | Correct Resolution & Scope |
| **malformed-manifests** | `test-cases/malformed-manifests` | Tests parser error recovery and safe failure without engine crash or unhandled exception. | 0 | 0 | Safe Recovery / Parse Error |
| **optional-dependencies** | `test-cases/optional-dependencies` | Tests optionalDependencies classification as scope=optional vs required dependencies. | 2 | 0 | Correct Resolution & Scope |
| **scoped-packages** | `test-cases/scoped-packages` | Tests handling of scoped npm packages (@namespace/package-name) and URL encoding in PURLs. | 3 | 0 | Correct Resolution & Scope |
| **transitive-dependencies** | `test-cases/transitive-dependencies` | Tests deep multi-tier transitive dependency graph (express -> accepts -> mime-types -> mime-db). | 5 | 0 | Correct Resolution & Scope |
| **version-conflicts** | `test-cases/version-conflicts` | Tests resolution of conflicting nested version constraints. | 6 | 0 | Correct Resolution & Scope |

---

## 4. Summary Statistics & Cryptographic Asset Coverage

### Project Counts by Category

| Category | Projects | SBOM Components | CBOM Crypto Assets | Expected Scanner Verdict |
|---|:---:|:---:|:---:|:---:|
| **Fully Supported Ecosystems & CBOM** | 41 | 215 | 108 | **PASS** |
| **Roadmap Ecosystems** | 6 | 21 | 0 | **UNSUPPORTED** |
| **Complexity & CBOM Test Cases** | 14 | 32 | 18 | **PASS / SAFE RECOVERY** |
| **Total** | **61** | **268** | **126** | — |

### CBOM Asset Breakdown (CycloneDX 1.6 `cryptographic-asset`)

| Asset Type (`cryptoProperties.assetType`) | Count | Examples Covered |
|---|:---:|---|
| **algorithm** | 100 | AES-256-GCM, ChaCha20-Poly1305, SHA-256/384/512, SHA3-256, BLAKE2b, ECDSA-P256, Ed25519, RSA-2048, ML-KEM-768, ML-DSA-65, MD5/SHA-1/3DES/RC4 (weak) |
| **certificate** | 5 | X.509 PEM certificates (`api-ecdsa-p256.crt`, `ca-rsa-2048.crt`, `legacy-rsa-1024.crt`, `edge-tls.crt`, `service.crt`) |
| **related-crypto-material** | 5 | SPKI PEM public keys, OpenSSH `id_ed25519.pub`, RFC 7517 `jwks.json`, Kubernetes TLS Secret |
| **protocol** | 16 | TLSv1.3, TLSv1.2, SSHv2, legacy SSLv3 / TLSv1.0 |

