"""
Post-Quantum Cryptography (PQC) & Hybrid Key Exchange Fixture.
Demonstrates NIST FIPS 203 (ML-KEM-768), FIPS 204 (ML-DSA-65),
FIPS 205 (SLH-DSA-SHA2-128f), and SHA3-256 references for CBOM discovery.
"""

import hashlib
from dataclasses import dataclass

PQC_PROFILE = {
    "kem": "ML-KEM-768",
    "signature": "ML-DSA-65",
    "stateless_hash_sig": "SLH-DSA-SHA2-128f",
    "hybrid_kex": "X25519MLKEM768",
    "aead": "AES-256-GCM",
    "hash": "SHA3-256",
}


@dataclass(frozen=True)
class HybridSessionTranscript:
    kem_algorithm: str = "ML-KEM-768"
    sig_algorithm: str = "ML-DSA-65"
    transcript_digest_alg: str = "SHA3-256"

    def digest_transcript(self, transcript: bytes) -> str:
        return hashlib.sha3_256(transcript).hexdigest()
