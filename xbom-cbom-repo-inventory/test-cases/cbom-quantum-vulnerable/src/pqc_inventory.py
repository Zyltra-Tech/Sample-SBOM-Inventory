"""
PQC Readiness Inventory Fixture (Python).
Combines Shor-vulnerable RSA/ECDSA with NIST PQC ML-KEM-768 and ML-DSA-65
metadata for quantum-safety classification tests.
"""

import hashlib

QUANTUM_MIGRATION_TARGET = {
    "replace_kex": {"from": "X25519", "to": "ML-KEM-768"},
    "replace_sig": {"from": "ECDSA-P256", "to": "ML-DSA-65"},
    "retain_symmetric": "AES-256-GCM",
    "retain_hash": "SHA-384",
}


def sha384_digest(payload: bytes) -> str:
    return hashlib.sha384(payload).hexdigest()
