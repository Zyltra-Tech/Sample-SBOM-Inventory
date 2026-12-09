# CBOM Repository-Level Sample Inventory — Baseline Summary

**Dataset Version:** `2.1.0-cbom`  
**Output Standard:** CycloneDX `1.6` (`cryptographic-asset` + SBOM `library`/`application`/`container`/`machine-learning-model`)  
**Target Inventory:** `xbom-cbom-repo-inventory` (`61` cataloged projects)

---

## 1. Purpose & Scope

This repository extends the `xbom-sample-inventory` SBOM regression dataset into a **Repository-Level CBOM (Cryptographic Bill of Materials) Sample Inventory**. It preserves all 54 SBOM ecosystem & dependency-complexity projects while enriching them with source-level cryptographic API usage, IaC TLS/key configurations, dedicated cryptographic fixtures, and CBOM policy test cases.

---

## 2. CBOM Coverage Highlights

- **4 Dedicated CBOM Fixture Projects (`fully-supported/cbom-crypto-assets/`):**
  - `x509-certificates`: ASN.1-valid X.509 PEM certificates (`api-ecdsa-p256.crt`, `ca-rsa-2048.crt`, expired `legacy-rsa-1024.crt`) and PKCS#10 `service.csr`.
  - `key-material`: SPKI PEM public keys, OpenSSH `id_ed25519.pub`, RFC 7517 `jwks.json`, and RFC 5869 `HKDF-SHA256` derivation code.
  - `tls-ssh-configs`: `nginx-tls.conf`, `sshd_config`, and `openssl.cnf` covering `TLSv1.3`, `TLSv1.2`, `SSHv2`, cipher suites, and key exchange curves.
  - `pqc-hybrid`: Post-Quantum Cryptography fixtures (`ML-KEM-768` / FIPS 203, `ML-DSA-65` / FIPS 204, `SLH-DSA-SHA2-128f` / FIPS 205, `X25519MLKEM768`, `SHA3-256`).
- **3 Dedicated CBOM Policy & Classification Test Cases (`test-cases/cbom-*`):**
  - `cbom-weak-deprecated`: Detects broken/deprecated algorithms & protocols (`MD5`, `SHA-1`, `3DES-CBC`, `AES-128-ECB`, `RC4`, `SSLv3`, `TLSv1.0`).
  - `cbom-quantum-vulnerable`: Classifies Shor-vulnerable (`RSA-2048`, `ECDSA-P256`), Grover-reduced (`SHA-384`), and quantum-safe (`AES-256-GCM`, `ML-KEM-768`, `ML-DSA-65`) assets.
  - `cbom-multi-layer-tls`: Validates CycloneDX 1.6 `cryptoProperties` reference linking across `Protocol -> CipherSuite -> Algorithm -> Certificate`.
- **Cross-Language Repository Enrichment:**
  - Source-level cryptographic implementations added across Python, JavaScript/TypeScript, Go, Java, Rust, C/C++, PHP, Ruby, .NET/C#, Swift, Docker/Compose, Kubernetes, GitHub Actions, and AI/ML model provenance.

---

## 3. Verification Commands

Run structural validation, matrix verification, and test harness checks from the repository root:

```bash
python scripts/validate-inventory.py --verbose
python scripts/generate-inventory.py --check
python scripts/run-engine-tests.py --mock --mode combined --format cyclonedx
```
