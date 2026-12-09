// Quantum-Vulnerability Assessment Fixture (Go)
package pqcassessment

import (
	"crypto/aes"
	"crypto/cipher"
	"crypto/ecdsa"
	"crypto/elliptic"
	"crypto/rand"
	"crypto/rsa"
	"crypto/sha256"
	"crypto/sha512"
)

func ClassicalAsymmetricKeys() (*rsa.PrivateKey, *ecdsa.PrivateKey, error) {
	// Shor-vulnerable asymmetric primitives (nistQuantumSecurityLevel = 0)
	rsaKey, err := rsa.GenerateKey(rand.Reader, 2048)
	if err != nil {
		return nil, nil, err
	}
	ecKey, err := ecdsa.GenerateKey(elliptic.P256(), rand.Reader)
	if err != nil {
		return nil, nil, err
	}
	return rsaKey, ecKey, nil
}

func SymmetricAndHashes(key32 []byte, data []byte) ([32]byte, [48]byte, cipher.AEAD, error) {
	// Quantum-resistant symmetric (AES-256-GCM) and SHA-384/SHA-256
	block, err := aes.NewCipher(key32)
	if err != nil {
		return [32]byte{}, [48]byte{}, nil, err
	}
	aead, err := cipher.NewGCM(block)
	return sha256.Sum256(data), sha512.Sum384(data), aead, err
}
