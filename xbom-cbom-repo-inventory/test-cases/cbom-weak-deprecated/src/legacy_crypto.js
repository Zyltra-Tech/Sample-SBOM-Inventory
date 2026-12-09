// Weak & Deprecated Cryptography Test Fixture (Node.js)
// TEST FIXTURE ONLY — DO NOT USE IN PRODUCTION.
import crypto from 'node:crypto';

export function encryptLegacyDes(plaintext, key8Bytes, iv8Bytes) {
  const cipher = crypto.createCipheriv('des-ede3-cbc', key8Bytes, iv8Bytes);
  return Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
}

export function encryptInsecureAesEcb(plaintext, key16Bytes) {
  const cipher = crypto.createCipheriv('aes-128-ecb', key16Bytes, null);
  return Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
}
