import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Router } from 'express';
import { LocalJudge } from '../../../frontend/judge/localJudge.ts';
import { requireAuth } from '../middleware/authMiddleware.js';
import { judgeRequestSchema, validateBody } from '../middleware/validate.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..', '..');

const judge = new LocalJudge({ repoRoot });
const router = Router();

router.get('/health', (_req, res) => {
  res.json(judge.health());
});

router.post('/run', requireAuth, validateBody(judgeRequestSchema), async (req, res, next) => {
  try {
    const verdict = await judge.evaluate(req.body, true);
    res.json(verdict);
  } catch (err) {
    next(err);
  }
});

router.post('/submit', requireAuth, validateBody(judgeRequestSchema), async (req, res, next) => {
  try {
    const verdict = await judge.evaluate(req.body, false);
    res.json(verdict);
  } catch (err) {
    next(err);
  }
});

export default router;
