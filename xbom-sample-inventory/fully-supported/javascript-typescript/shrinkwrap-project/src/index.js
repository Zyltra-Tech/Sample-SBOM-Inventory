// src/index.js
import Fastify from 'fastify';
import pino from 'pino';

const logger = pino({ level: 'info' });
const fastify = Fastify({ logger: true });

fastify.get('/ping', async (request, reply) => {
  return { pong: true };
});

export default fastify;
