// src/crypto.js
const crypto = require('crypto');

function hmacSha256(key, data) {
  return crypto.createHmac('sha256', key).update(data).digest('hex');
}

module.exports = { hmacSha256 };
