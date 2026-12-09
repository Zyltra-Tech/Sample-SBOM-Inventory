"""
Sample key material & JWKS loader for CBOM repository-level validation.
Demonstrates loading public keys, parsing JWKS metadata, and deriving
a symmetric session key via HKDF-SHA256 using Python stdlib primitives.
"""

import hashlib
import hmac
import json
from pathlib import Path


def hkdf_sha256(ikm: bytes, salt: bytes, info: bytes, length: int = 32) -> bytes:
    """Derive key material using RFC 5869 HKDF with HMAC-SHA256."""
    prk = hmac.new(salt or b"\x00" * 32, ikm, hashlib.sha256).digest()
    okm = b""
    t = b""
    counter = 1
    while len(okm) < length:
        t = hmac.new(prk, t + info + bytes([counter]), hashlib.sha256).digest()
        okm += t
        counter += 1
    return okm[:length]


def load_public_inventory(base_dir: Path) -> dict:
    jwks_path = base_dir / "keys" / "jwks.json"
    ec_pub_path = base_dir / "keys" / "ecdsa-p256-public.pem"
    rsa_pub_path = base_dir / "keys" / "rsa-2048-public.pem"
    ssh_pub_path = base_dir / "keys" / "id_ed25519.pub"

    jwks = json.loads(jwks_path.read_text(encoding="utf-8"))
    return {
        "jwks_kids": [k["kid"] for k in jwks.get("keys", [])],
        "ec_pem_bytes": len(ec_pub_path.read_bytes()),
        "rsa_pem_bytes": len(rsa_pub_path.read_bytes()),
        "ssh_key_type": ssh_pub_path.read_text(encoding="utf-8").split()[0],
    }
