// src/crypto.js
// Node.js crypto module primitives for CBOM source-level scanning
import crypto from 'node:crypto';

export function encryptAes256Gcm(plaintext, key32) {
  const iv = crypto.randomBytes(12);
  const cipher = crypto.createCipheriv('aes-256-gcm', key32, iv);
  const encrypted = Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
  return { iv, encrypted, authTag: cipher.getAuthTag() };
}

export function hashSha256(data) {
  return crypto.createHash('sha256').update(data).digest('hex');
}

export function deriveKeyScrypt(password, salt) {
  return crypto.scryptSync(password, salt, 32);
}

export function generateEcdsaP256KeyPair() {
  return crypto.generateKeyPairSync('ec', { namedCurve: 'prime256v1' });
}
