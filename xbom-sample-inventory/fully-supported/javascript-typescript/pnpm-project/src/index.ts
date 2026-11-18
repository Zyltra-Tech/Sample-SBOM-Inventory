import fastify from 'fastify';
import { z } from 'zod';

const server = fastify();
const UserSchema = z.object({ id: z.string(), name: z.string() });
