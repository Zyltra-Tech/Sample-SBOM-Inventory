"""
Cryptographic session helper for pipenv-project CBOM validation.
"""

import hashlib
import hmac
import ssl


def session_token_mac(secret: bytes, session_id: str) -> str:
    return hmac.new(secret, session_id.encode("utf-8"), hashlib.sha256).hexdigest()


def tls12_plus_context() -> ssl.SSLContext:
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    return ctx
