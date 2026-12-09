# Post-Quantum & Hybrid Cryptography Fixture (`pqc-hybrid`)

Validates CBOM extraction and NIST quantum security level classification for standardized Post-Quantum Cryptography (PQC):

- **FIPS 203**: `ML-KEM-768` (NIST Quantum Security Level 3)
- **FIPS 204**: `ML-DSA-65` (NIST Quantum Security Level 3)
- **FIPS 205**: `SLH-DSA-SHA2-128f` (NIST Quantum Security Level 1)
- **Hybrid TLS 1.3 Key Exchange**: `X25519MLKEM768`
- **Quantum-Safe Symmetric & Hash**: `AES-256-GCM`, `SHA3-256`
