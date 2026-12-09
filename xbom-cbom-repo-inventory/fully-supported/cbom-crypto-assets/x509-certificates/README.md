# X.509 Certificates & CSR Fixture (`x509-certificates`)

Sample X.509 PEM certificates and PKCS#10 Certificate Signing Request for CBOM certificate-inventory validation:

- `certs/api-ecdsa-p256.crt`: Active ECDSA P-256 leaf certificate signed with `SHA256withECDSA`.
- `certs/ca-rsa-2048.crt`: Active RSA-2048 root CA certificate (`BasicConstraints: CA=true`) signed with `SHA256withRSA`.
- `certs/legacy-rsa-1024.crt`: Expired legacy RSA-1024 certificate (`< 2048` bits) for weak-key and expiration policy validation.
- `certs/service.csr`: PKCS#10 CSR signed with `SHA256withRSA`.
