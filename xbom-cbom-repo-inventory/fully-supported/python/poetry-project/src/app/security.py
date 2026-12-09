"""
Password KDF and TLS security helpers for poetry-project CBOM validation.
"""

import hashlib
import secrets
import ssl


def derive_password_key(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 600_000, dklen=32)


def generate_csprng_nonce() -> bytes:
    return secrets.token_bytes(32)


def strict_tls_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    return ctx
