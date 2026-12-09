// src/crypto.js
import crypto from 'node:crypto';

export function hkdfSha384(ikm, salt, info) {
  return crypto.hkdfSync('sha384', ikm, salt, info, 32);
}

export function aes256GcmSeal(data, key32, iv12) {
  const cipher = crypto.createCipheriv('aes-256-gcm', key32, iv12);
  return Buffer.concat([cipher.update(data), cipher.final()]);
}
