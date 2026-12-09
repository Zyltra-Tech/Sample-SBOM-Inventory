# Cryptographic Key Material & JWKS Fixture (`key-material`)

Validates repository-level CBOM discovery of `related-crypto-material` assets:

- `keys/ecdsa-p256-public.pem`: SPKI PEM ECDSA P-256 public key.
- `keys/rsa-2048-public.pem`: SPKI PEM RSA-2048 public key.
- `keys/id_ed25519.pub`: OpenSSH Ed25519 public key.
- `keys/jwks.json`: RFC 7517 JSON Web Key Set (`ES256`, `EdDSA`).
- `src/key_loader.py`: RFC 5869 `HKDF-SHA256` key derivation and public key inventory loader.
