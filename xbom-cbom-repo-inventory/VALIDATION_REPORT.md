# XBOM CBOM + SBOM Engine — Regression & Validation Report

**Execution Timestamp:** 2026-12-09T08:32:23.272666+00:00  
**Engine Mode:** Mock Simulation  
**Validation Scope:** COMBINED  
**Target Format:** CYCLONEDX  
**Total Projects Tested:** 61  

## Executive Summary

| Metric | Count | Percentage |
|---|:---:|:---:|
| **PASS** | 55 | 90.16% |
| **PARTIAL** | 0 | 0.0% |
| **FAIL** | 0 | 0.0% |
| **UNSUPPORTED (Roadmap)** | 6 | 9.84% |

---

## Project-by-Project Test Results

| Project Path | Ecosystem | Status | Match Rate | SBOM Matched | CBOM Assets Matched | Issues Detected |
|---|---|:---:|:---:|:---:|:---:|---|
| `fully-supported/ai-ml-models/gguf` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/keras` | ai-ml-models | 🟢 **PASS** | 100.0% | 2 / 2 | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/onnx` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/pytorch` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/safetensors` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/tflite` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/c-cpp-native/binary-fixtures/elf` | c-cpp-native | 🟢 **PASS** | 100.0% | 3 / 3 | 0 / 0 | None (100% Match) |
| `fully-supported/c-cpp-native/binary-fixtures/pe` | c-cpp-native | 🟢 **PASS** | 100.0% | 3 / 3 | 0 / 0 | None (100% Match) |
| `fully-supported/c-cpp-native/c-project` | c-cpp-native | 🟢 **PASS** | 100.0% | 4 / 4 | 2 / 2 | None (100% Match) |
| `fully-supported/c-cpp-native/cpp-project` | c-cpp-native | 🟢 **PASS** | 100.0% | 2 / 2 | 4 / 4 | None (100% Match) |
| `fully-supported/cbom-crypto-assets/key-material` | cbom-key-material | 🟢 **PASS** | 100.0% | 0 / 0 | 6 / 6 | None (100% Match) |
| `fully-supported/cbom-crypto-assets/pqc-hybrid` | cbom-pqc | 🟢 **PASS** | 100.0% | 0 / 0 | 5 / 5 | None (100% Match) |
| `fully-supported/cbom-crypto-assets/tls-ssh-configs` | cbom-protocols | 🟢 **PASS** | 100.0% | 0 / 0 | 7 / 7 | None (100% Match) |
| `fully-supported/cbom-crypto-assets/x509-certificates` | cbom-certificates | 🟢 **PASS** | 100.0% | 0 / 0 | 6 / 6 | None (100% Match) |
| `fully-supported/containers-iac/docker-compose` | docker-compose | 🟢 **PASS** | 100.0% | 4 / 4 | 3 / 3 | None (100% Match) |
| `fully-supported/containers-iac/docker/multi-stage` | docker | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `fully-supported/containers-iac/docker/pinned-digest` | docker | 🟢 **PASS** | 100.0% | 1 / 1 | 1 / 1 | None (100% Match) |
| `fully-supported/containers-iac/docker/single-stage` | docker | 🟢 **PASS** | 100.0% | 1 / 1 | 3 / 3 | None (100% Match) |
| `fully-supported/containers-iac/github-actions` | github-actions | 🟢 **PASS** | 100.0% | 6 / 6 | 1 / 1 | None (100% Match) |
| `fully-supported/containers-iac/kubernetes` | kubernetes | 🟢 **PASS** | 100.0% | 2 / 2 | 3 / 3 | None (100% Match) |
| `fully-supported/dotnet` | nuget | 🟢 **PASS** | 100.0% | 5 / 5 | 4 / 4 | None (100% Match) |
| `fully-supported/golang/sample-app` | golang | 🟢 **PASS** | 100.0% | 15 / 15 | 5 / 5 | None (100% Match) |
| `fully-supported/java-maven/gradle-project` | maven | 🟢 **PASS** | 100.0% | 3 / 3 | 3 / 3 | None (100% Match) |
| `fully-supported/java-maven/jar-metadata` | maven | 🟢 **PASS** | 100.0% | 1 / 1 | 0 / 0 | None (100% Match) |
| `fully-supported/java-maven/parent-pom-app` | maven | 🟢 **PASS** | 100.0% | 8 / 8 | 2 / 2 | None (100% Match) |
| `fully-supported/java-maven/simple-app` | maven | 🟢 **PASS** | 100.0% | 8 / 8 | 4 / 4 | None (100% Match) |
| `fully-supported/javascript-typescript/bun-project` | npm | 🟢 **PASS** | 100.0% | 2 / 2 | 2 / 2 | None (100% Match) |
| `fully-supported/javascript-typescript/npm-project` | npm | 🟢 **PASS** | 100.0% | 18 / 18 | 4 / 4 | None (100% Match) |
| `fully-supported/javascript-typescript/pnpm-project` | npm | 🟢 **PASS** | 100.0% | 2 / 2 | 2 / 2 | None (100% Match) |
| `fully-supported/javascript-typescript/shrinkwrap-project` | npm | 🟢 **PASS** | 100.0% | 7 / 7 | 1 / 1 | None (100% Match) |
| `fully-supported/javascript-typescript/yarn-berry-project` | npm | 🟢 **PASS** | 100.0% | 7 / 7 | 2 / 2 | None (100% Match) |
| `fully-supported/javascript-typescript/yarn-classic-project` | npm | 🟢 **PASS** | 100.0% | 19 / 19 | 3 / 3 | None (100% Match) |
| `fully-supported/php` | composer | 🟢 **PASS** | 100.0% | 7 / 7 | 4 / 4 | None (100% Match) |
| `fully-supported/python/pip-project` | pypi | 🟢 **PASS** | 100.0% | 11 / 11 | 4 / 4 | None (100% Match) |
| `fully-supported/python/pipenv-project` | pypi | 🟢 **PASS** | 100.0% | 13 / 13 | 3 / 3 | None (100% Match) |
| `fully-supported/python/poetry-project` | pypi | 🟢 **PASS** | 100.0% | 22 / 22 | 2 / 2 | None (100% Match) |
| `fully-supported/python/uv-project` | pypi | 🟢 **PASS** | 100.0% | 3 / 3 | 2 / 2 | None (100% Match) |
| `fully-supported/python/wheel-metadata` | pypi | 🟢 **PASS** | 100.0% | 5 / 5 | 0 / 0 | None (100% Match) |
| `fully-supported/ruby` | rubygems | 🟢 **PASS** | 100.0% | 5 / 5 | 4 / 4 | None (100% Match) |
| `fully-supported/rust/sample-workspace` | cargo | 🟢 **PASS** | 100.0% | 16 / 16 | 6 / 6 | None (100% Match) |
| `fully-supported/swift-objectivec` | swift-pm-cocoapods | 🟢 **PASS** | 100.0% | 3 / 3 | 4 / 4 | None (100% Match) |
| `roadmap/cpp-package-managers/conan` | conan | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | 0 / 0 | Roadmap / Parser Pending |
| `roadmap/cpp-package-managers/vcpkg` | vcpkg | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | 0 / 0 | Roadmap / Parser Pending |
| `roadmap/dart-flutter` | pub | 🔮 **UNSUPPORTED** | 0.0% | 0 / 6 | 0 / 0 | Roadmap / Parser Pending |
| `roadmap/elixir-erlang` | hex | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | 0 / 0 | Roadmap / Parser Pending |
| `roadmap/haskell` | hackage | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | 0 / 0 | Roadmap / Parser Pending |
| `roadmap/r` | cran | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | 0 / 0 | Roadmap / Parser Pending |
| `test-cases/cbom-multi-layer-tls` | cbom-multi-layer-tls | 🟢 **PASS** | 100.0% | 0 / 0 | 5 / 5 | None (100% Match) |
| `test-cases/cbom-quantum-vulnerable` | cbom-quantum-vulnerable | 🟢 **PASS** | 100.0% | 0 / 0 | 6 / 6 | None (100% Match) |
| `test-cases/cbom-weak-deprecated` | cbom-weak-deprecated | 🟢 **PASS** | 100.0% | 0 / 0 | 7 / 7 | None (100% Match) |
| `test-cases/dev-dependencies` | dev-dependencies | 🟢 **PASS** | 100.0% | 4 / 4 | 0 / 0 | None (100% Match) |
| `test-cases/direct-dependencies` | direct-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `test-cases/duplicate-dependencies` | duplicate-dependencies | 🟢 **PASS** | 100.0% | 3 / 4 | 0 / 0 | None (100% Match) |
| `test-cases/edge-cases` | edge-cases | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `test-cases/git-dependencies` | git-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `test-cases/local-dependencies` | local-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `test-cases/malformed-manifests` | malformed-manifests | 🟢 **PASS** | 100.0% | 0 / 0 | 0 / 0 | None (100% Match) |
| `test-cases/optional-dependencies` | optional-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | 0 / 0 | None (100% Match) |
| `test-cases/scoped-packages` | scoped-packages | 🟢 **PASS** | 100.0% | 3 / 3 | 0 / 0 | None (100% Match) |
| `test-cases/transitive-dependencies` | transitive-dependencies | 🟢 **PASS** | 100.0% | 5 / 5 | 0 / 0 | None (100% Match) |
| `test-cases/version-conflicts` | version-conflicts | 🟢 **PASS** | 100.0% | 4 / 6 | 0 / 0 | None (100% Match) |

---

## Next Steps
1. **CBOM Repository Scanner**: Run with `--engine-path <xbom-cli> --mode combined --format cyclonedx` to validate live CycloneDX 1.6 CBOM output.
2. **Continuous Integration**: Hook `scripts/validate-inventory.py` and `scripts/run-engine-tests.py` into CI workflows.

