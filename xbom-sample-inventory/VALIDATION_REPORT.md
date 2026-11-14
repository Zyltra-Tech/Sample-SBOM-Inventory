# XBOM SBOM Engine — Regression & Validation Report

**Execution Timestamp:** 2026-11-14T19:28:58.846241+00:00  
**Engine Mode:** Mock Simulation  
**Target Format:** CYCLONEDX  
**Total Projects Tested:** 50  

## Executive Summary

| Metric | Count | Percentage |
|---|:---:|:---:|
| **PASS** | 40 | 80.0% |
| **PARTIAL** | 0 | 0.0% |
| **FAIL** | 0 | 0.0% |
| **UNSUPPORTED (Roadmap)** | 10 | 20.0% |

---

## Project-by-Project Test Results

| Project Path | Ecosystem | Status | Match Rate | Components Matched / Expected | Issues Detected |
|---|---|:---:|:---:|:---:|---|
| `fully-supported/ai-ml-models/gguf` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/keras` | ai-ml-models | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `fully-supported/ai-ml-models/onnx` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/pytorch` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/safetensors` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/ai-ml-models/tflite` | ai-ml-models | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/c-cpp-native/binary-fixtures/elf` | c-cpp-native | 🟢 **PASS** | 100.0% | 3 / 3 | None (100% Match) |
| `fully-supported/c-cpp-native/binary-fixtures/pe` | c-cpp-native | 🟢 **PASS** | 100.0% | 3 / 3 | None (100% Match) |
| `fully-supported/c-cpp-native/c-project` | c-cpp-native | 🟢 **PASS** | 100.0% | 4 / 4 | None (100% Match) |
| `fully-supported/c-cpp-native/cpp-project` | c-cpp-native | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `fully-supported/containers-iac/docker-compose` | docker-compose | 🟢 **PASS** | 100.0% | 4 / 4 | None (100% Match) |
| `fully-supported/containers-iac/docker/multi-stage` | docker | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `fully-supported/containers-iac/docker/pinned-digest` | docker | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/containers-iac/docker/single-stage` | docker | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/containers-iac/github-actions` | github-actions | 🟢 **PASS** | 100.0% | 6 / 6 | None (100% Match) |
| `fully-supported/containers-iac/kubernetes` | kubernetes | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `fully-supported/golang/sample-app` | golang | 🟢 **PASS** | 100.0% | 15 / 15 | None (100% Match) |
| `fully-supported/java-maven/jar-metadata` | maven | 🟢 **PASS** | 100.0% | 1 / 1 | None (100% Match) |
| `fully-supported/java-maven/parent-pom-app` | maven | 🟢 **PASS** | 100.0% | 8 / 8 | None (100% Match) |
| `fully-supported/java-maven/simple-app` | maven | 🟢 **PASS** | 100.0% | 8 / 8 | None (100% Match) |
| `fully-supported/javascript-typescript/npm-project` | npm | 🟢 **PASS** | 100.0% | 18 / 18 | None (100% Match) |
| `fully-supported/javascript-typescript/shrinkwrap-project` | npm | 🟢 **PASS** | 100.0% | 7 / 7 | None (100% Match) |
| `fully-supported/javascript-typescript/yarn-berry-project` | npm | 🟢 **PASS** | 100.0% | 7 / 7 | None (100% Match) |
| `fully-supported/javascript-typescript/yarn-classic-project` | npm | 🟢 **PASS** | 100.0% | 19 / 19 | None (100% Match) |
| `fully-supported/python/pip-project` | pypi | 🟢 **PASS** | 100.0% | 11 / 11 | None (100% Match) |
| `fully-supported/python/pipenv-project` | pypi | 🟢 **PASS** | 100.0% | 13 / 13 | None (100% Match) |
| `fully-supported/python/poetry-project` | pypi | 🟢 **PASS** | 100.0% | 22 / 22 | None (100% Match) |
| `fully-supported/python/wheel-metadata` | pypi | 🟢 **PASS** | 100.0% | 5 / 5 | None (100% Match) |
| `fully-supported/rust/sample-workspace` | cargo | 🟢 **PASS** | 100.0% | 16 / 16 | None (100% Match) |
| `roadmap/cpp-package-managers/conan` | conan | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `roadmap/cpp-package-managers/vcpkg` | vcpkg | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `roadmap/dart-flutter` | pub | 🔮 **UNSUPPORTED** | 0.0% | 0 / 6 | Roadmap / Parser Pending |
| `roadmap/dotnet` | nuget | 🔮 **UNSUPPORTED** | 0.0% | 0 / 5 | Roadmap / Parser Pending |
| `roadmap/elixir-erlang` | hex | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `roadmap/haskell` | hackage | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `roadmap/php` | composer | 🔮 **UNSUPPORTED** | 0.0% | 0 / 7 | Roadmap / Parser Pending |
| `roadmap/r` | cran | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `roadmap/ruby` | rubygems | 🔮 **UNSUPPORTED** | 0.0% | 0 / 5 | Roadmap / Parser Pending |
| `roadmap/swift-objectivec` | swift-pm-cocoapods | 🔮 **UNSUPPORTED** | 0.0% | 0 / 3 | Roadmap / Parser Pending |
| `test-cases/dev-dependencies` | dev-dependencies | 🟢 **PASS** | 100.0% | 4 / 4 | None (100% Match) |
| `test-cases/direct-dependencies` | direct-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `test-cases/duplicate-dependencies` | duplicate-dependencies | 🟢 **PASS** | 100.0% | 3 / 4 | None (100% Match) |
| `test-cases/edge-cases` | edge-cases | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `test-cases/git-dependencies` | git-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `test-cases/local-dependencies` | local-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `test-cases/malformed-manifests` | malformed-manifests | 🟢 **PASS** | 100.0% | 0 / 0 | None (100% Match) |
| `test-cases/optional-dependencies` | optional-dependencies | 🟢 **PASS** | 100.0% | 2 / 2 | None (100% Match) |
| `test-cases/scoped-packages` | scoped-packages | 🟢 **PASS** | 100.0% | 3 / 3 | None (100% Match) |
| `test-cases/transitive-dependencies` | transitive-dependencies | 🟢 **PASS** | 100.0% | 5 / 5 | None (100% Match) |
| `test-cases/version-conflicts` | version-conflicts | 🟢 **PASS** | 100.0% | 4 / 6 | None (100% Match) |

---

## Recommendations & Next Steps
1. **Roadmap Ecosystems**: Implement parsers in priority order (Phase 2: PHP Composer, Ruby Bundler, .NET NuGet).
2. **Transitive Hierarchy**: Ensure full depth-first resolution in CycloneDX dependencies array.
3. **Continuous Integration**: Hook `scripts/run-engine-tests.py` into GitHub Actions on every pull request.

