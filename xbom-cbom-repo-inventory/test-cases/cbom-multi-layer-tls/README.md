# CBOM Multi-Layer TLS Reference Graph Test Case (`cbom-multi-layer-tls`)

Tests repository-level CBOM linking across protocol, cipher suite, algorithms, and X.509 certificate:

- `configs/envoy-tls.yaml` + `src/tls_client.py`: `TLSv1.3` -> `TLS_AES_256_GCM_SHA384` -> (`AES-256-GCM`, `SHA-384`, `X25519`)
- `certs/edge-tls.crt`: ECDSA P-256 certificate (`signatureAlgorithmRef` -> `ECDSA-P256-SHA256`)
