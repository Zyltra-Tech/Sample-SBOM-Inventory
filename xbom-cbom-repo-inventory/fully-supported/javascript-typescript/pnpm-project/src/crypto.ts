// src/crypto.ts
import crypto from 'node:crypto';

export function encryptChaCha20Poly1305(plaintext: string, key32: Buffer) {
  const iv = crypto.randomBytes(12);
  const cipher = crypto.createCipheriv('chacha20-poly1305', key32, iv, { authTagLength: 16 });
  const ciphertext = Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
  return { iv, ciphertext, authTag: cipher.getAuthTag() };
}

export function generateEd25519KeyPair() {
  return crypto.generateKeyPairSync('ed25519');
}
