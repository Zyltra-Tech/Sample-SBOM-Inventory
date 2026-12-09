"""
Cryptographic digest & MAC helpers for uv-project CBOM validation.
"""

import hashlib
import hmac


def blake2b_checksum(data: bytes) -> str:
    return hashlib.blake2b(data, digest_size=32).hexdigest()


def hmac_sha512_tag(key: bytes, msg: bytes) -> str:
    return hmac.new(key, msg, hashlib.sha512).hexdigest()
