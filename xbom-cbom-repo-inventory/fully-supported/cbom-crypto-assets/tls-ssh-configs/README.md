# TLS & SSH Protocol Configuration Fixture (`tls-ssh-configs`)

Validates repository-level CBOM protocol, cipher suite, key exchange, and MAC extraction from infrastructure configuration files:

- `configs/nginx-tls.conf`: TLSv1.2 / TLSv1.3 cipher suites (`ECDHE-ECDSA-AES256-GCM-SHA384`, `ECDHE-ECDSA-CHACHA20-POLY1305`) and `X25519` / `P-256`.
- `configs/sshd_config`: SSHv2 (`Protocol 2`), `ssh-ed25519`, `curve25519-sha256`, `chacha20-poly1305@openssh.com`, `aes256-gcm@openssh.com`, `hmac-sha2-512-etm@openssh.com`.
- `configs/openssl.cnf`: OpenSSL minimum protocol `TLSv1.3` (`TLS_AES_256_GCM_SHA384`, `TLS_CHACHA20_POLY1305_SHA256`).
