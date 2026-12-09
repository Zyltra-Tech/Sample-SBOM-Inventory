//! Cryptographic capability descriptors and primitives for CBOM validation.

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum CipherSuite {
    Aes256Gcm,
    ChaCha20Poly1305,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum HashAlgorithm {
    Sha256,
    Sha384,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum SignatureScheme {
    Ed25519,
    EcdsaP256,
}

pub fn default_crypto_profile() -> (CipherSuite, HashAlgorithm, SignatureScheme) {
    (
        CipherSuite::Aes256Gcm,
        HashAlgorithm::Sha256,
        SignatureScheme::Ed25519,
    )
}
