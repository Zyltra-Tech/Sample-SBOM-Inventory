// src/crypto.ts
import crypto from 'node:crypto';

export function signHmacSha256(secret: Buffer, payload: string): string {
  return crypto.createHmac('sha256', secret).update(payload).digest('hex');
}

export function digestSha512(payload: string): string {
  return crypto.createHash('sha512').update(payload).digest('hex');
}
