// src/routes/users.js
// Users route module — demonstrates dynamic import()
import express from 'express';

const router = express.Router();

// In-memory user store for demonstration
const users = [
  { id: 1, name: 'Alice Johnson', email: 'alice@example.com', role: 'admin' },
  { id: 2, name: 'Bob Smith', email: 'bob@example.com', role: 'user' },
  { id: 3, name: 'Charlie Brown', email: 'charlie@example.com', role: 'user' },
];

// Validation schema loaded via dynamic import
async function validateUser(data) {
  // Dynamic import example — XBOM should detect this
  const validator = await import('joi');
  const Joi = validator.default;

  const schema = Joi.object({
    name: Joi.string().min(2).max(100).required(),
    email: Joi.string().email().required(),
    role: Joi.string().valid('admin', 'user', 'moderator').default('user'),
  });

  return schema.validate(data);
}

// GET /api/users — List all users
router.get('/', (req, res) => {
  res.json({ data: users, total: users.length });
});

// GET /api/users/:id — Get user by ID
router.get('/:id', (req, res) => {
  const user = users.find((u) => u.id === parseInt(req.params.id, 10));
  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }
  res.json({ data: user });
});

// POST /api/users — Create a new user
router.post('/', async (req, res) => {
  try {
    const { error, value } = await validateUser(req.body);
    if (error) {
      return res.status(400).json({ error: error.details[0].message });
    }

    const newUser = {
      id: users.length + 1,
      ...value,
    };
    users.push(newUser);

    res.status(201).json({ data: newUser });
  } catch (err) {
    res.status(500).json({ error: 'Failed to create user' });
  }
});

// DELETE /api/users/:id — Delete a user
router.delete('/:id', (req, res) => {
  const index = users.findIndex((u) => u.id === parseInt(req.params.id, 10));
  if (index === -1) {
    return res.status(404).json({ error: 'User not found' });
  }
  const deleted = users.splice(index, 1);
  res.json({ data: deleted[0], message: 'User deleted' });
});

export default router;
