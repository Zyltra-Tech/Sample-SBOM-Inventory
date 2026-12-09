# CBOM Quantum-Vulnerability Classification Test Case (`cbom-quantum-vulnerable`)

Tests whether the CBOM scanner classifies cryptographic algorithms by `nistQuantumSecurityLevel`:

- **Quantum-Vulnerable (Shor's algorithm, level 0)**: `RSA-2048`, `ECDSA-P256`, `X25519`
- **Grover-Reduced (level 1 / 2)**: `SHA-256`
- **Quantum-Safe (level 3 / 5)**: `AES-256-GCM`, `SHA-384`, `ML-KEM-768`, `ML-DSA-65`
