# XBOM Sample Inventory — Roadmap Ecosystems

> ⚠️ **ROADMAP — NOT CURRENTLY SUPPORTED by the XBOM SBOM Engine.**
> These samples exist for future parser development and testing.

This directory contains sample projects for ecosystems that are **planned for future support** in the XBOM SBOM Engine. They are organized into implementation phases based on priority and community demand.

## Implementation Phases

### Phase 2 — High Priority

| Ecosystem | Directory | Manifest Files | PURL Type |
|-----------|-----------|---------------|-----------|
| PHP (Composer) | [`php/`](php/) | `composer.json`, `composer.lock` | `pkg:composer/` |
| Ruby (Bundler) | [`ruby/`](ruby/) | `Gemfile`, `Gemfile.lock` | `pkg:gem/` |
| .NET (NuGet) | [`dotnet/`](dotnet/) | `*.csproj`, `packages.lock.json`, `packages.config` | `pkg:nuget/` |

### Phase 3 — Medium Priority

| Ecosystem | Directory | Manifest Files | PURL Type |
|-----------|-----------|---------------|-----------|
| Dart/Flutter (Pub) | [`dart-flutter/`](dart-flutter/) | `pubspec.yaml`, `pubspec.lock` | `pkg:pub/` |
| Swift/Objective-C (SPM, CocoaPods) | [`swift-objectivec/`](swift-objectivec/) | `Package.swift`, `Package.resolved`, `Podfile`, `Podfile.lock` | `pkg:swift/`, `pkg:cocoapods/` |
| Elixir/Erlang (Hex) | [`elixir-erlang/`](elixir-erlang/) | `mix.exs`, `mix.lock`, `rebar.lock` | `pkg:hex/` |

### Phase 4 — Planned

| Ecosystem | Directory | Manifest Files | PURL Type |
|-----------|-----------|---------------|-----------|
| Haskell (Cabal/Stack) | [`haskell/`](haskell/) | `*.cabal`, `cabal.project.freeze`, `stack.yaml`, `stack.yaml.lock` | `pkg:hackage/` |
| R (renv) | [`r/`](r/) | `renv.lock` | `pkg:cran/` |
| C++ (Conan/vcpkg) | [`cpp-package-managers/`](cpp-package-managers/) | `conanfile.txt`, `conan.lock`, `vcpkg.json` | `pkg:conan/`, `pkg:vcpkg/` |

## Purpose

These sample projects serve as:

1. **Parser Development Targets** — Real-world manifest/lockfile structures for building new parsers
2. **Test Fixtures** — Validated expected results for automated testing
3. **Format Documentation** — Reference examples of each ecosystem's dependency file formats

## Structure

Each project directory contains:

- **Manifest files** — The ecosystem's dependency declaration files
- **Lockfiles** — Resolved dependency versions (where applicable)
- **Sample source code** — Realistic code that imports/uses declared dependencies
- **README.md** — Description, roadmap notice, and expected PURL format
- **expected-results.json** — What the XBOM scanner should detect once support is implemented
