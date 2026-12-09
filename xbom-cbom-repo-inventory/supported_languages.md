# Supported Languages, Ecosystems & CBOM Cryptographic Coverage

This document provides a comprehensive reference of all programming languages, package managers, lockfiles, binaries, Infrastructure as Code (IaC), AI/ML model formats, and **repository-level CBOM (Cryptographic Bill of Materials)** assets covered by the **XBOM CBOM + SBOM Engine**.

---

## 0. Repository-Level CBOM Asset Coverage (CycloneDX 1.6)

| CBOM Asset Type (`assetType`) | Scanned Artifacts & APIs | Example Primitives / Standards | Fixture Location |
|---|---|---|---|
| **Algorithms** (`algorithm`) | Source AST / crypto API calls across Python, JS/TS, Go, Java, Rust, C/C++, PHP, Ruby, .NET, Swift; TLS/SSH/OpenSSL configs | `AES-256-GCM`, `ChaCha20-Poly1305`, `SHA-256/384/512`, `SHA3-256`, `BLAKE2b`, `HMAC-SHA256`, `PBKDF2`, `Argon2id`, `scrypt`, `ECDSA-P256`, `Ed25519`, `RSA-2048`, `ML-KEM-768`, `ML-DSA-65`, weak `MD5`/`SHA-1`/`3DES`/`RC4`/`AES-ECB` | `fully-supported/*`, `test-cases/cbom-*` |
| **Certificates** (`certificate`) | X.509 PEM/CRT files, PKCS#10 CSRs, Docker Compose & Envoy TLS certs | `X.509` leaf & CA certificates (`ECDSA-P256-SHA256`, `RSA-2048-SHA256`, expired `RSA-1024`) | `fully-supported/cbom-crypto-assets/x509-certificates` |
| **Related Crypto Material** (`related-crypto-material`) | SPKI PEM public keys, OpenSSH `.pub` keys, RFC 7517 `jwks.json`, Kubernetes `kubernetes.io/tls` secrets | `public-key` (`P-256`, `RSA-2048`, `Ed25519`), `JWK` (`ES256`, `EdDSA`), `secret-key` | `fully-supported/cbom-crypto-assets/key-material` |
| **Protocols** (`protocol`) | `nginx-tls.conf`, `sshd_config`, `openssl.cnf`, Envoy YAML, Python `ssl`, Go `crypto/tls`, C OpenSSL | `TLSv1.3`, `TLSv1.2`, `SSHv2`, legacy `TLSv1.0`/`SSLv3` | `fully-supported/cbom-crypto-assets/tls-ssh-configs` |

---

## 1. Ecosystem Support Matrix

| Language / Ecosystem | Package Manager / Tool | Lockfiles & Manifests | AST Reachability | Binary / Archive Inspection | Vulnerability Matching (OSV + NVD) | Support Status |
|---|---|---|:---:|:---:|:---:|:---:|
| **JavaScript / TypeScript** | npm, Yarn (v1/Berry) | `package-lock.json`, `yarn.lock`, `npm-shrinkwrap.json` | **Yes** (`.js`, `.ts`, `.tsx`, `.jsx`) | — | **Full** (OSV `npm` + NVD) | **Fully Supported** |
| **Python** | pip, Poetry, Pipenv | `requirements.txt`, `poetry.lock`, `Pipfile.lock`, `requirements.in` | **Yes** (`.py`, `.pyw`) | `.whl` (Wheel metadata) | **Full** (OSV `PyPI` + NVD) | **Fully Supported** |
| **Go (Golang)** | Go Modules | `go.mod`, `go.sum` | **Yes** (`.go`) | — | **Full** (OSV `Go` + NVD) | **Fully Supported** |
| **Java / JVM** | Apache Maven, Gradle | `pom.xml`, `pom.properties` | Roadmap | `.jar` (Manifest & Maven properties) | **Full** (OSV `Maven` + NVD) | **Supported (Manifest & Archive)** |
| **Rust** | Cargo | `Cargo.lock` | Roadmap | — | **Full** (OSV `crates.io` + NVD) | **Supported (Lockfile)** |
| **C / C++ / Native** | Native Compilers | Shared Libraries (`.so`, `.dll`, `.dylib`, `.exe`) | — | **Yes** (ELF `DT_NEEDED`, PE Import Table) | **Full** (NVD CPE 2.3) | **Supported (Native Binary)** |
| **Containers & IaC** | Docker, GitHub Actions | `Dockerfile`, `.github/workflows/*.yml` | — | **Yes** (`FROM` images, `uses:` actions) | **Full** (OSV + NVD) | **Supported (IaC)** |
| **AI / ML Models** | Hugging Face, PyTorch, ONNX | GGUF, SafeTensors, ONNX, Checkpoints | — | **Yes** (Magic headers & cryptographic hashes) | File Provenance | **Supported (Model Assets)** |
| **PHP** | Composer | `composer.json`, `composer.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **Ruby** | Bundler / RubyGems | `Gemfile`, `Gemfile.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **C# / .NET** | NuGet | `packages.lock.json`, `.csproj`, `packages.config` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **Dart / Flutter** | Pub | `pubspec.lock`, `pubspec.yaml` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **Swift / Obj-C** | Swift Package Manager, CocoaPods | `Package.resolved`, `Podfile.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **Elixir / Erlang** | Mix, Rebar3 | `mix.lock`, `rebar.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **Haskell** | Cabal, Stack | `cabal.project.freeze`, `stack.yaml.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **R** | CRAN, renv | `renv.lock` | Planned | — | Planned | **Not Supported (Roadmap)** |
| **C/C++ Package Managers** | Conan, vcpkg | `conan.lock`, `vcpkg.json` | Planned | — | Planned | **Not Supported (Roadmap)** |

---

## 2. Detailed Breakdown: Fully Supported Languages & Capabilities

### 2.1 JavaScript & TypeScript (Node.js Ecosystem)
* **Supported Manifests & Lockfiles**:
  * `package-lock.json` (Schemas v1, v2, and v3)
  * `npm-shrinkwrap.json`
  * `yarn.lock` (v1 classic and Yarn Modern / Berry formats)
* **Features**:
  * Direct vs. transitive dependency hierarchy extraction.
  * Exact semantic version pinning, tarball URLs, and SHA-512 / SHA-1 integrity verification.
  * Automatic `node_modules` deduplication and alias resolution.
* **AST Reachability**:
  * Scans `.js`, `.mjs`, `.cjs`, `.jsx`, `.ts`, `.mts`, `.cts`, and `.tsx`.
  * Detects ES module imports (`import ... from '...'`), dynamic imports (`import('...')`), and CommonJS requires (`require('...')`).
  * Classifies packages into:
    * `scope="required"`: Actively referenced in source files or transitive dependencies of active packages.
    * `scope="optional"`: Unused packages, linters, test harnesses, and dev dependencies.
* **Identifiers Generated**:
  * PURL: `pkg:npm/<package>@<version>` or `pkg:npm/<scope>/<package>@<version>`
  * CPE 2.3: `cpe:2.3:a:<package>:<package>:<version>:*:*:*:*:*:*:*`
* **Vulnerability Feeds**: Google OSV (`npm`) and NIST NVD 2.0 via CPE 2.3 matching.

---

### 2.2 Python
* **Supported Manifests & Lockfiles**:
  * `requirements.txt` (standard, version-pinned `==`, minimum `>=`), environment markers (`; python_version >= '3.10'`), hashes (`--hash=sha256:...`), inline comments, sub-requirements (`-r base.txt`), and constraints (`-c constraints.txt`).
  * `requirements.in` / `*-requirements.txt` / `*_requirements.txt`.
  * `Pipfile.lock` (v1 format, extracts both `default` and `develop` sections).
  * `poetry.lock` (Poetry v1 and v2 TOML format, packages array with hashes and dependency lists).
  * `.whl` (Python Wheel archives, extracts `dist-info/METADATA` and `Requires-Dist`).
* **AST Reachability**:
  * Uses Python's native `ast` module (with robust regex fallback) across `.py` and `.pyw` files.
  * Resolves root package names against declared dependencies (e.g. `import PIL` mapped to `Pillow`, `import yaml` mapped to `PyYAML`).
  * Marks actively imported libraries as `scope="required"`.
* **Identifiers Generated**:
  * PURL: `pkg:pypi/<package>@<version>`
  * CPE 2.3: `cpe:2.3:a:<package>:<package>:<version>:*:*:*:*:*:*:*`
* **Vulnerability Feeds**: Google OSV (`PyPI`) and NIST NVD 2.0.

---

### 2.3 Go (Golang)
* **Supported Manifests & Lockfiles**:
  * `go.mod`: Module definitions, `require` blocks (single and grouped), direct dependencies, and `// indirect` markers.
  * `go.sum`: Exact semantic versions and `h1:` cryptographic tree hashes.
* **AST Reachability**:
  * Scans all `.go` source files for single (`import "..."`) and block (`import (...)`) statements.
  * Automatically separates actively imported packages from test-only or indirect dependencies.
* **Identifiers Generated**:
  * PURL: `pkg:golang/<module_path>@<version>`
  * CPE 2.3: `cpe:2.3:a:<vendor>:<module>:<version>:*:*:*:*:*:*:*`
* **Vulnerability Feeds**: Google OSV (`Go`) and NIST NVD 2.0.

---

### 2.4 Java / JVM (Maven & Archives)
* **Supported Manifests & Archives**:
  * `pom.xml`: Maven Project Object Model parser extracting `groupId`, `artifactId`, `version`, `scope` (`compile`, `test`, `provided`, `runtime`), and dependency hierarchies.
  * `.jar` Archives: Native zero-CLI archive streaming that inspects `META-INF/maven/**/pom.properties` and parses `META-INF/MANIFEST.MF` (extracting `Bundle-SymbolicName`, `Implementation-Title`, `Implementation-Version`).
* **AST Reachability**:
  * Scope-based resolution from `pom.xml` (`compile`/`runtime` marked as `required`; `test` marked as `optional`). Java AST syntax tree parsing is scheduled for an upcoming release.
* **Identifiers Generated**:
  * PURL: `pkg:maven/<groupId>/<artifactId>@<version>`
  * CPE 2.3: `cpe:2.3:a:<groupId>:<artifactId>:<version>:*:*:*:*:*:*:*`
* **Vulnerability Feeds**: Google OSV (`Maven`) and NIST NVD 2.0.

---

### 2.5 Rust
* **Supported Manifests & Lockfiles**:
  * `Cargo.lock` (v1, v2, and v3 TOML specifications).
  * Extracts packages, exact versions, sources (`registry+https://github.com/rust-lang/crates.io-index`), checksums, and dependency arrays.
* **Identifiers Generated**:
  * PURL: `pkg:cargo/<package>@<version>`
  * CPE 2.3: `cpe:2.3:a:<package>:<package>:<version>:*:*:*:*:*:*:*`
* **Vulnerability Feeds**: Google OSV (`crates.io`) and NIST NVD 2.0.

---

### 2.6 Native Binaries & Shared Libraries (C / C++ / System)
* **Supported Formats**:
  * **ELF (Executable and Linkable Format)**: `.so` shared objects, Linux executables (32-bit and 64-bit).
    * Zero-CLI parsing of ELF header, section headers, `.dynamic` section, and `DT_NEEDED` string table entries.
  * **PE (Portable Executable)**: Windows `.dll` and `.exe` binaries (PE32 and PE32+).
    * Parses PE COFF headers, optional headers, and the Import Directory Table to extract all linked dynamic libraries.
* **Identifiers Generated**:
  * PURL: `pkg:generic/<binary_name>@latest`
  * CPE 2.3: `cpe:2.3:a:local:<binary_name>:latest:*:*:*:*:*:*:*`

---

### 2.7 Infrastructure as Code (IaC) & CI/CD Pipelines
* **Supported Formats**:
  * `Dockerfile` / `*.dockerfile`: Multi-stage build parsing extracting base images, platforms (`--platform=...`), tags, and SHA-256 image digests.
  * GitHub Actions Workflows (`.github/workflows/*.yml`, `.github/workflows/*.yaml`): Parses all `uses: <owner>/<action>@<version>` steps.
* **Identifiers Generated**:
  * Docker: `pkg:docker/<image>@<tag>`
  * GitHub Actions: `pkg:githubactions/<owner>/<action>@<version>`

---

### 2.8 AI / ML Models & Weights
* **Supported Model Formats**:
  * GGUF (`.gguf` magic `GGUF`)
  * SafeTensors (`.safetensors`)
  * ONNX (`.onnx`)
  * PyTorch Checkpoints (`.pt`, `.pth`, `.bin` pickle protocols 2-5)
  * TensorFlow Lite (`.tflite` magic `TFL3`)
  * Keras (`.h5`, `.keras`)
* **Capabilities**:
  * File classification, SHA-256 and gitoid hashing, and license detection for AI model files.

---

### 2.9 Universal SPDX License Detection
* **Detection Engine**: Native Sørensen–Dice bigram coefficient matching against the official SPDX corpus (similarity threshold $\ge 0.82$).
* **Supported Licenses**: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, GPL-2.0, GPL-3.0, LGPL-2.1, LGPL-3.0, AGPL-3.0, MPL-2.0, ISC, Unlicense, CC0-1.0, and standard proprietary / commercial license headers.

---

## 3. Currently NOT Supported (Roadmap)

The following languages and packaging ecosystems are **not currently parsed** into package-level components. However, their source code files are still indexed at the VFS level, hashed ($\text{SHA-256}$, $\text{gitoid}$), and cataloged for licenses.

| Ecosystem / Language | Missing Manifest / Lockfile | Planned PURL Scheme | Status & Roadmap Phase |
|---|---|---|:---:|
| **PHP** | `composer.json`, `composer.lock` | `pkg:composer/<vendor>/<package>@<version>` | **Phase 2** (High Priority) |
| **Ruby** | `Gemfile`, `Gemfile.lock` | `pkg:gem/<package>@<version>` | **Phase 2** (High Priority) |
| **C# / .NET** | `packages.lock.json`, `.csproj`, `packages.config` | `pkg:nuget/<package>@<version>` | **Phase 2** (High Priority) |
| **Dart / Flutter** | `pubspec.yaml`, `pubspec.lock` | `pkg:pub/<package>@<version>` | **Phase 3** (Medium Priority) |
| **Swift / Objective-C** | `Package.resolved` (SPM), `Podfile.lock` (CocoaPods) | `pkg:swift/...`, `pkg:cocoapods/...` | **Phase 3** (Medium Priority) |
| **Elixir / Erlang** | `mix.lock` (Hex), `rebar.lock` | `pkg:hex/<package>@<version>` | **Phase 3** (Medium Priority) |
| **Haskell** | `cabal.project.freeze`, `stack.yaml.lock` | `pkg:hackage/<package>@<version>` | **Phase 4** (Planned) |
| **R** | `renv.lock` | `pkg:cran/<package>@<version>` | **Phase 4** (Planned) |
| **C/C++ Package Mgrs** | `conan.lock` (Conan), `vcpkg.json` (vcpkg) | `pkg:conan/...`, `pkg:vcpkg/...` | **Phase 4** (Planned) |
| **Raw OCI Layer Tarballs** | Docker daemon `.tar` / OCI layer archive unpacker | `pkg:oci/...` | **Phase 4** (Planned) |
| **IaC Manifests** | Terraform `.terraform.lock.hcl`, Helm `Chart.lock` | `pkg:terraform/...`, `pkg:helm/...` | **Phase 4** (Planned) |

---

## 4. Vulnerability & Threat Intelligence Coverage

When any supported component is detected, it is correlated against four authoritative security feeds:

```
+-----------------------------------------------------------------------------------+
|                            Component Detected (PURL / CPE)                        |
+-----------------------------------------------------------------------------------+
                                         │
                 ┌───────────────────────┼────────────────────────┐
                 ▼                       ▼                        ▼
        [ Google OSV API ]      [ NIST NVD 2.0 API ]     [ CISA KEV Feed ]
         • PyPI, npm, Go,        • CVE-202X-XXXX          • Actively exploited
           Maven, Cargo            CPE 2.3 matching         in the wild
                 │                       │                        │
                 └───────────────────────┼────────────────────────┘
                                         ▼
                             [ FIRST.org EPSS Feed ]
                              • Probability of exploit
                                in next 30 days
                                         │
                                         ▼
                 [ Contextual Toxic Combination Scoring (CTS) ]
                  CTS = Severity * Reachability * InTheWild * EPSS
```

1. **Google OSV (Open Source Vulnerabilities)**:
   * Real-time automated querying for `npm`, `PyPI`, `Go`, `Maven`, and `crates.io`.
   * Maps Git commit ranges, semantic version ranges, and fixed versions.
2. **NIST NVD 2.0 (National Vulnerability Database)**:
   * Authenticated REST API 2.0 queries using API Key (`NVD_API_KEY`).
   * CPE 2.3 hardware/software matching for CVE identifiers.
3. **CISA KEV (Known Exploited Vulnerabilities Catalog)**:
   * Flags vulnerabilities verified by the Cybersecurity & Infrastructure Security Agency as actively exploited in the wild ($3.5\times$ risk multiplier).
4. **FIRST.org EPSS (Exploit Prediction Scoring System)**:
   * Real-time exploit probability percentile ($0.00$ to $1.00$).

---

## 5. Output Standards Compliance

All analyzed components and dependencies are serialized into standards-compliant SBOM specifications:

* **CycloneDX 1.6 JSON** ([`sbom.cdx.json`](file:///d:/CODES/SBOM%20Scanner/sbom-output/sbom.cdx.json)):
  * Full dependency tree (`dependencies` array).
  * Component `scope` (`required` vs. `optional`).
  * Cryptographic file and package hashes ($\text{SHA-256}$, $\text{SHA-1}$, $\text{gitoid}$).
  * License declarations.
* **SPDX 3.0.1 JSON-LD** ([`sbom.spdx.json`](file:///d:/CODES/SBOM%20Scanner/sbom-output/sbom.spdx.json)):
  * Full element graph (`/SpdxDocument`, `SoftwareArtifact`, `Relationship`).
  * `DEPENDS_ON`, `CONTAINS`, and `DESCRIBES` relationship edges.

