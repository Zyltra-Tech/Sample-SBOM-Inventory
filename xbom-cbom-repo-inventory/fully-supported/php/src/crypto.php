<?php
// Cryptographic primitives for PHP CBOM discovery

function encryptPayload(string $plaintext, string $key): array {
    $iv = random_bytes(12);
    $tag = '';
    $ciphertext = openssl_encrypt($plaintext, 'aes-256-gcm', $key, OPENSSL_RAW_DATA, $iv, $tag);
    return ['ciphertext' => $ciphertext, 'iv' => $iv, 'tag' => $tag];
}

function hashPasswordArgon2id(string $password): string {
    return password_hash($password, PASSWORD_ARGON2ID);
}

function signHmacSha256(string $data, string $key): string {
    return hash_hmac('sha256', $data, $key);
}

function generateEd25519Pair(): string {
    return sodium_crypto_sign_keypair();
}
