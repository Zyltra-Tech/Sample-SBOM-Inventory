# CBOM Cryptographic Assets — Repository-Level Fixtures

This directory contains dedicated repository-level Cryptographic Bill of Materials (CBOM) fixtures following the **CycloneDX 1.6 `cryptographic-asset`** specification:

- [`x509-certificates/`](x509-certificates/README.md): X.509 PEM certificates (ECDSA P-256 leaf, RSA-2048 CA, legacy expired RSA-1024) and PKCS#10 CSR.
- [`key-material/`](key-material/README.md): Public keys (SPKI PEM, OpenSSH `id_ed25519.pub`), RFC 7517 JWKS (`jwks.json`), and HKDF-SHA256 derivation code.
- [`tls-ssh-configs/`](tls-ssh-configs/README.md): Protocol and cipher-suite configuration files (`nginx-tls.conf`, `sshd_config`, `openssl.cnf`).
- [`pqc-hybrid/`](pqc-hybrid/README.md): Post-Quantum Cryptography (FIPS 203 `ML-KEM-768`, FIPS 204 `ML-DSA-65`, FIPS 205 `SLH-DSA-SHA2-128f`, hybrid `X25519MLKEM768`).

> [!NOTE]
> All certificates, CSRs, and public keys in this directory are non-production sample fixtures generated solely for CBOM scanner validation. No private keys or production credentials are stored.
