import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createApp } from '../src/app.js';
import { connectDatabase } from '../src/config/db.js';
import { resolveGeminiModel } from '../src/controllers/aiTutorController.js';
import { User } from '../src/models/User.js';
import { signSessionToken } from '../src/middleware/authMiddleware.js';
import { getOnlineCompilerConfig } from '../../judge-data/harness/multilang/onlineCompilerClient.mjs';
import { LocalJudge } from '../../frontend/judge/localJudge.ts';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..');

test('Helmet sets security headers and removes X-Powered-By', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/health`);
    assert.equal(res.status, 200);
    assert.equal(res.headers.get('x-content-type-options'), 'nosniff');
    assert.equal(res.headers.get('x-powered-by'), null);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test('Rate limiters return JSON 429 after exceeding auth and AI tutor limits', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const prevGeminiKey = process.env.GEMINI_API_KEY;
  const originalExists = User.exists;
  delete process.env.GEMINI_API_KEY;
  User.exists = async () => null;

  try {
    // /api/auth/* limit is 10 per 15 minutes -> 11th request must return JSON 429
    let lastAuthRes;
    for (let i = 0; i < 11; i++) {
      lastAuthRes = await fetch(`http://127.0.0.1:${port}/api/auth/check-username?username=okuser`);
    }
    assert.equal(lastAuthRes.status, 429);
    const authLimitBody = await lastAuthRes.json();
    assert.match(authLimitBody.error, /too many authentication attempts/i);

    // /api/ai-tutor/explain limit is 10 per minute -> 11th request must return JSON 429
    let lastAiRes;
    for (let i = 0; i < 11; i++) {
      lastAiRes = await fetch(`http://127.0.0.1:${port}/api/ai-tutor/explain`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query: 'Explain binary search' }),
      });
    }
    assert.equal(lastAiRes.status, 429);
    const aiLimitBody = await lastAiRes.json();
    assert.match(aiLimitBody.error, /rate limit exceeded/i);
  } finally {
    User.exists = originalExists;
    if (prevGeminiKey !== undefined) process.env.GEMINI_API_KEY = prevGeminiKey;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('POST /api/judge/run and /api/judge/submit require authentication (401 without token)', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();

  try {
    const payload = JSON.stringify({
      problemId: 'two-sum',
      language: 'python',
      code: 'class Solution:\n    def twoSum(self, nums, target):\n        return [0, 1]',
    });

    const runRes = await fetch(`http://127.0.0.1:${port}/api/judge/run`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: payload,
    });
    assert.equal(runRes.status, 401);
    const runBody = await runRes.json();
    assert.match(runBody.error, /authentication required/i);

    const submitRes = await fetch(`http://127.0.0.1:${port}/api/judge/submit`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: payload,
    });
    assert.equal(submitRes.status, 401);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test('Centralized Zod validation returns 400 in { error, details } format across routes', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const userId = '507f1f77bcf86cd799439011';
  const mockUser = {
    _id: userId,
    username: 'validator',
    email: 'validator@example.com',
  };
  const token = signSessionToken(mockUser);
  const authHeaders = {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json',
  };
  const originalFindById = User.findById;
  User.findById = async (id) => (String(id) === userId ? mockUser : null);

  try {
    // Register invalid payload
    let res = await fetch(`http://127.0.0.1:${port}/api/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ username: 'x', email: 'bad', password: '123' }),
    });
    assert.equal(res.status, 400);
    let body = await res.json();
    assert.equal(typeof body.error, 'string');
    assert.ok(Array.isArray(body.details) && body.details.length >= 2);

    // Judge unsupported language
    res = await fetch(`http://127.0.0.1:${port}/api/judge/run`, {
      method: 'POST',
      headers: authHeaders,
      body: JSON.stringify({ problemId: 'two-sum', language: 'cobol', code: 'DISPLAY 1.' }),
    });
    assert.equal(res.status, 400);
    body = await res.json();
    assert.equal(typeof body.error, 'string');
    assert.ok(Array.isArray(body.details) && body.details.length >= 1);

    // Judge oversized body (>100kb) -> 413
    res = await fetch(`http://127.0.0.1:${port}/api/judge/run`, {
      method: 'POST',
      headers: authHeaders,
      body: JSON.stringify({ problemId: 'two-sum', language: 'python', code: 'x'.repeat(110_000) }),
    });
    assert.equal(res.status, 413);

    // AI tutor empty query
    res = await fetch(`http://127.0.0.1:${port}/api/ai-tutor/explain`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: '   ' }),
    });
    assert.equal(res.status, 400);
    body = await res.json();
    assert.ok(Array.isArray(body.details) && body.details[0].field === 'query');

    // Profile update with unknown field (strict schema)
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/profile`, {
      method: 'PUT',
      headers: authHeaders,
      body: JSON.stringify({ passwordHash: 'injected' }),
    });
    assert.equal(res.status, 400);
    body = await res.json();
    assert.ok(Array.isArray(body.details) && body.details.length >= 1);

    // Bookmark empty problemId
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/bookmarks`, {
      method: 'POST',
      headers: authHeaders,
      body: JSON.stringify({ problemId: '' }),
    });
    assert.equal(res.status, 400);
    body = await res.json();
    assert.ok(Array.isArray(body.details) && body.details[0].field === 'problemId');

    // Draft invalid problemId containing '$'
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/drafts`, {
      method: 'PUT',
      headers: authHeaders,
      body: JSON.stringify({ problemId: '$gt', language: 'python', code: 'pass' }),
    });
    assert.equal(res.status, 400);
    body = await res.json();
    assert.ok(Array.isArray(body.details) && body.details.length >= 1);
  } finally {
    User.findById = originalFindById;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('JUDGE_EXECUTION_MODE defaults to remote-only in production and disables local toolchains', async () => {
  const prodConfig = getOnlineCompilerConfig({ NODE_ENV: 'production' });
  assert.equal(prodConfig.mode, 'remote-only');
  assert.equal(prodConfig.localDisabled, true);

  const prevMode = process.env.JUDGE_EXECUTION_MODE;
  const prevKey = process.env.ONLINECOMPILER_API_KEY;
  try {
    process.env.JUDGE_EXECUTION_MODE = 'remote-only';
    delete process.env.ONLINECOMPILER_API_KEY;

    const judge = new LocalJudge({ repoRoot });
    const h = judge.health();
    assert.equal(h.executionMode, 'remote-only');
    assert.equal(h.localExecutionDisabled, true);
    assert.equal(h.pythonAvailable, false);
    assert.equal(h.javascriptAvailable, false);

    const verdict = await judge.evaluate(
      { problemId: 'two-sum', language: 'python', code: 'class Solution:\n    pass' },
      true
    );
    assert.equal(verdict.status, 'RUNTIME_ERROR');
    assert.match(verdict.error, /remote-only mode/i);
  } finally {
    if (prevMode === undefined) delete process.env.JUDGE_EXECUTION_MODE;
    else process.env.JUDGE_EXECUTION_MODE = prevMode;
    if (prevKey === undefined) delete process.env.ONLINECOMPILER_API_KEY;
    else process.env.ONLINECOMPILER_API_KEY = prevKey;
  }
});

test('Gemini model is read from process.env.GEMINI_MODEL and returns 503 when key is missing', async () => {
  assert.equal(resolveGeminiModel({ GEMINI_MODEL: 'gemini-custom-test' }), 'gemini-custom-test');
  assert.ok(resolveGeminiModel({}).length > 0);

  const prevKey = process.env.GEMINI_API_KEY;
  delete process.env.GEMINI_API_KEY;
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/ai-tutor/explain`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ query: 'Explain merge sort' }),
    });
    assert.equal(res.status, 503);
    const body = await res.json();
    assert.match(body.error, /GEMINI_API_KEY/i);
  } finally {
    if (prevKey !== undefined) process.env.GEMINI_API_KEY = prevKey;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('Production database startup fails fast when MONGODB_URI is missing or unreachable', async () => {
  await assert.rejects(
    () => connectDatabase('', { nodeEnv: 'production' }),
    /MONGODB_URI is required when NODE_ENV=production/i
  );

  await assert.rejects(
    () =>
      connectDatabase('mongodb://127.0.0.1:1/unreachable-test', {
        nodeEnv: 'production',
        serverSelectionTimeoutMS: 500,
      }),
    /Unable to connect to MongoDB in production/i
  );
});
