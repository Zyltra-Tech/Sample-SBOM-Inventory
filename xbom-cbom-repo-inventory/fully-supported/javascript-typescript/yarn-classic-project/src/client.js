// src/client.js - CommonJS require style
const axios = require('axios');
const dayjs = require('dayjs');

function getTimestamp() {
  return dayjs().toISOString();
}

module.exports = { getTimestamp };
