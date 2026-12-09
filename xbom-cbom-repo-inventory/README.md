# XBOM CBOM Repository Inventory (`xbom-cbom-repo-inventory`)

A **repository-level Cryptographic Bill of Materials (CBOM) & SBOM regression-testing dataset** for the **XBOM Engine**, aligned with **CycloneDX 1.6 `cryptographic-asset`** specifications.

Every sample in this repository combines realistic package manifests/lockfiles with **repository-level cryptographic assets** — source-code crypto API calls across 12+ languages, X.509 certificates, public keys, JWKS, TLS/SSH configurations, Post-Quantum Cryptography (PQC) profiles, and weak/deprecated crypto test cases — each paired with a verified `expected-results.json` baseline.

> [!NOTE]
> This repository contains **sample fixtures only** — no production code, no real private keys, no real secrets, and no malware. All certificates, CSRs, and public keys are ephemeral non-production test fixtures safe to clone, inspect, and scan.

---

## Repository Structure

```
xbom-cbom-repo-inventory/
├── README.md                        # Repository overview & CBOM quick start
├── INVENTORY_MATRIX.md              # Auto-generated SBOM + CBOM matrix (61 projects)
├── TESTING_GUIDE.md                 # Validation & test harness guide
├── supported_languages.md           # Supported SBOM + CBOM languages & primitives
├── VALIDATION_REPORT.md             # Latest test harness execution report
├── VALIDATION_REPORT_TEMPLATE.md    # Report template for live engine runs
├── Report.md                        # CBOM & SBOM Inventory baseline summary
├── LICENSE                          # Apache-2.0
│
├── fully-supported/                 # Production-ready SBOM + CBOM samples
│   ├── cbom-crypto-assets/          #   Dedicated repo-level CBOM fixtures:
│   │   ├── x509-certificates/       #     X.509 PEM certs (ECDSA-P256, RSA-2048, legacy RSA-1024) + CSR
│   │   ├── key-material/            #     SPKI PEM public keys, SSH id_ed25519.pub, JWKS, HKDF-SHA256
│   │   ├── tls-ssh-configs/         #     nginx-tls.conf, sshd_config, openssl.cnf
│   │   └── pqc-hybrid/              #     NIST FIPS 203/204/205 (ML-KEM-768, ML-DSA-65, SLH-DSA)
│   ├── javascript-typescript/       #   npm, Bun, pnpm, Yarn, Shrinkwrap + node:crypto
│   ├── python/                      #   pip, Poetry, Pipenv, uv, Wheel + hashlib/hmac/ssl/pbkdf2
│   ├── golang/                      #   Go modules + crypto/aes, crypto/ecdsa, crypto/ed25519, crypto/tls
│   ├── java-maven/                  #   Maven, Gradle, parent-POM + JCE Cipher/Signature/PBKDF2
│   ├── rust/                        #   Cargo workspace + crypto primitives
│   ├── c-cpp-native/                #   C/C++ OpenSSL EVP/TLS + ELF/PE binaries
│   ├── containers-iac/              #   Docker, Compose (+ X.509 cert), Kubernetes TLS Secret, GHA SHA-256
│   ├── ai-ml-models/                #   GGUF, SafeTensors, ONNX, Keras, TFLite, PyTorch + SHA-256 provenance
│   ├── php/                         #   Composer + OpenSSL / Sodium / Argon2id
│   ├── ruby/                        #   Bundler + JWT HS256 / OpenSSL AES-GCM / ECDSA
│   ├── dotnet/                      #   NuGet + System.Security.Cryptography (AesGcm, ECDsa, PBKDF2)
│   └── swift-objectivec/            #   SPM / CocoaPods + CryptoKit (AES.GCM, ChaChaPoly, Curve25519)
│
├── roadmap/                         # Planned ecosystem reference fixtures
│   ├── dart-flutter/
│   ├── elixir-erlang/
│   ├── haskell/
│   ├── r/
│   └── cpp-package-managers/
│
├── test-cases/                      # Dependency complexity + CBOM policy test cases
│   ├── cbom-weak-deprecated/        #   MD5, SHA-1, 3DES-CBC, AES-128-ECB, RC4, SSLv3, TLSv1.0
│   ├── cbom-quantum-vulnerable/     #   Shor-vulnerable vs Grover vs PQC NIST security levels
│   ├── cbom-multi-layer-tls/        #   Protocol -> CipherSuite -> Algorithm -> Cert reference graph
│   └── ...                          #   11 SBOM complexity suites (transitive, conflicts, malformed, etc.)
│
├── expected-results/                # Centralized ground-truth baselines
│   ├── cbom-inventory/              #   all-crypto-assets.json (consolidated CBOM catalog)
│   ├── cyclonedx/                   #   sample-cbom-baseline.json & sample-cdx-baseline.json (1.6)
│   ├── spdx/                        #   sample-spdx-baseline.json
│   ├── language-detection/          #   matrix.json (61 projects)
│   ├── dependency-extraction/       #   all-components.json
│   └── dependency-relationships/    #   graph-edges.json
│
└── scripts/                         # Validation & test harness scripts
    ├── validate-inventory.py        #   Structural, SBOM & CycloneDX 1.6 CBOM schema validator
    ├── generate-inventory.py        #   Generates INVENTORY_MATRIX.md
    └── run-engine-tests.py          #   Runs engine (--mode sbom|cbom|combined) & compares baselines
```

---

## Quick Start

```bash
# 1. Validate repository structure, files, and CycloneDX 1.6 CBOM schemas
python scripts/validate-inventory.py --verbose

# 2. Run test harness in mock mode (combined SBOM + CBOM verification)
python scripts/run-engine-tests.py --mock --mode combined --format cyclonedx

# 3. Run CBOM-only verification against a live XBOM scanner binary
python scripts/run-engine-tests.py --engine-path /path/to/xbom --mode cbom --format cyclonedx

# 4. Verify INVENTORY_MATRIX.md is up to date
python scripts/generate-inventory.py --check
```
