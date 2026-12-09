// src/crypto.js
const crypto = require('node:crypto');

function encryptAes256Cbc(plaintext, key32, iv16) {
  const cipher = crypto.createCipheriv('aes-256-cbc', key32, iv16);
  return Buffer.concat([cipher.update(plaintext, 'utf8'), cipher.final()]);
}

function generateRsa2048() {
  return crypto.generateKeyPairSync('rsa', { modulusLength: 2048 });
}

function sha256Hex(data) {
  return crypto.createHash('sha256').update(data).digest('hex');
}

module.exports = { encryptAes256Cbc, generateRsa2048, sha256Hex };
