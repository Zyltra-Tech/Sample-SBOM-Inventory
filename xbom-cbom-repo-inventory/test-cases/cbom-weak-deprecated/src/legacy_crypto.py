"""
Weak & Deprecated Cryptography Test Fixture (Python).
Intentionally references deprecated hashes and insecure TLS defaults
for CBOM policy compliance and weak-crypto detection testing.
TEST FIXTURE ONLY — DO NOT USE IN PRODUCTION.
"""

import hashlib
import ssl


def legacy_md5_digest(data: bytes) -> str:
    return hashlib.md5(data).hexdigest()


def legacy_sha1_digest(data: bytes) -> str:
    return hashlib.sha1(data).hexdigest()


def legacy_tls_context() -> ssl.SSLContext:
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.minimum_version = ssl.TLSVersion.TLSv1
    return ctx
