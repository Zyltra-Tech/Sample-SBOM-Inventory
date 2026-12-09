# CBOM Weak & Deprecated Cryptography Test Case (`cbom-weak-deprecated`)

Tests whether the CBOM scanner detects broken, deprecated, and policy-violating cryptographic primitives and protocols:

- **Broken hashes**: `MD5`, `SHA-1`
- **Insecure ciphers / modes**: `3DES-CBC` (`des-ede3-cbc`), `AES-128-ECB`, `RC4`
- **Deprecated protocols**: `SSLv3`, `TLSv1.0`, `TLSv1.1`
