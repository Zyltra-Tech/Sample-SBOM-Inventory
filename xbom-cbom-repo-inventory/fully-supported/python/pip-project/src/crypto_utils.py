"""
Cryptographic utilities for CBOM source-level discovery in pip-project.
Exercises SHA-256, HMAC-SHA256, TLSv1.3, and legacy MD5 checksums.
"""

import hashlib
import hmac
import ssl


def compute_sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sign_hmac_sha256(key: bytes, message: bytes) -> str:
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def legacy_md5_etag(payload: bytes) -> str:
    # Weak hash fixture for CBOM policy testing
    return hashlib.md5(payload).hexdigest()


def create_tls_client_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_3
    return ctx
