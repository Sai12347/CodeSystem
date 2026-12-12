import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Router } from 'express';
import { LocalJudge } from '../../../frontend/judge/localJudge.ts';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..', '..');

const judge = new LocalJudge({ repoRoot });
const router = Router();

router.get('/health', (_req, res) => {
  res.json(judge.health());
});

const ALLOWED_LANGUAGES = new Set([
  'java', 'python', 'cpp', 'c', 'javascript', 'typescript', 'go',
  'rust', 'csharp', 'kotlin', 'swift', 'ruby', 'php',
]);
const MAX_CODE_CHARS = 100_000;

function validateJudgeRequest(req, res, next) {
  const { problemId, language, code } = req.body || {};
  if (typeof problemId !== 'string' || !problemId.trim()) {
    return res.status(400).json({ error: 'problemId is required.' });
  }
  const normalizedLang = typeof language === 'string' ? language.trim().toLowerCase() : '';
  if (!ALLOWED_LANGUAGES.has(normalizedLang)) {
    return res.status(400).json({
      error: `Unsupported language '${language || ''}'. Supported: ${Array.from(ALLOWED_LANGUAGES).join(', ')}.`,
    });
  }
  if (typeof code !== 'string' || code.length > MAX_CODE_CHARS) {
    return res.status(400).json({ error: `code must be a string up to ${MAX_CODE_CHARS} characters.` });
  }
  req.body = { problemId: problemId.trim(), language: normalizedLang, code };
  return next();
}

router.post('/run', validateJudgeRequest, async (req, res, next) => {
  try {
    const verdict = await judge.evaluate(req.body, true);
    res.json(verdict);
  } catch (err) {
    next(err);
  }
});

router.post('/submit', validateJudgeRequest, async (req, res, next) => {
  try {
    const verdict = await judge.evaluate(req.body, false);
    res.json(verdict);
  } catch (err) {
    next(err);
  }
});

export default router;
