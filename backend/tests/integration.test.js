import test from 'node:test';
import assert from 'node:assert/strict';
import mongoose from 'mongoose';
import { MongoMemoryServer } from 'mongodb-memory-server';
import { createApp } from '../src/app.js';
import { User } from '../src/models/User.js';
import { Submission } from '../src/models/Submission.js';

let mongod;
let server;
let baseUrl;

test.before(async () => {
  mongod = await MongoMemoryServer.create();
  await mongoose.connect(mongod.getUri());
  await User.syncIndexes();
  await Submission.syncIndexes();

  // Higher per-suite limit so multi-step integration journeys don't trip the default 10-req auth limiter
  const app = createApp({
    rateLimits: {
      global: { windowMs: 60_000, limit: 500 },
      auth: { windowMs: 60_000, limit: 100 },
      judge: { windowMs: 60_000, limit: 100 },
      aiTutor: { windowMs: 60_000, limit: 100 },
    },
  });
  server = app.listen(0);
  const { port } = server.address();
  baseUrl = `http://127.0.0.1:${port}`;
});

test.after(async () => {
  if (server) {
    await new Promise((resolve) => server.close(resolve));
  }
  await mongoose.disconnect();
  if (mongod) {
    await mongod.stop();
  }
});

test.beforeEach(async () => {
  await User.deleteMany({});
  await Submission.deleteMany({});
});

async function registerUser({ username, email, password, name }) {
  const res = await fetch(`${baseUrl}/api/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username, email, password, name }),
  });
  return { res, body: await res.json() };
}

test('GET /api/health reports mongo: connected with live MongoDB Memory Server', async () => {
  const res = await fetch(`${baseUrl}/api/health`);
  assert.equal(res.status, 200);
  const body = await res.json();
  assert.equal(body.ok, true);
  assert.equal(body.mongo, 'connected');
  assert.equal(body.database, 'connected');
});

test('real Mongoose register, duplicate conflict (409), login (200), and wrong password (401)', async () => {
  const first = await registerUser({
    username: 'alice_dev',
    email: 'alice@example.com',
    password: 'password123',
    name: 'Alice Dev',
  });
  assert.equal(first.res.status, 201);
  assert.equal(first.body.user.username, 'alice_dev');
  assert.ok(first.body.token);

  // Verify persisted in real MongoDB User collection
  const stored = await User.findById(first.body.user.id);
  assert.ok(stored);
  assert.equal(stored.email, 'alice@example.com');
  assert.notEqual(stored.passwordHash, 'password123');

  // Duplicate username -> 409
  const dupUsername = await registerUser({
    username: 'ALICE_DEV',
    email: 'other@example.com',
    password: 'password123',
    name: 'Other',
  });
  assert.equal(dupUsername.res.status, 409);

  // Duplicate email -> 409
  const dupEmail = await registerUser({
    username: 'bob_dev',
    email: 'alice@example.com',
    password: 'password123',
    name: 'Bob',
  });
  assert.equal(dupEmail.res.status, 409);

  // Valid login -> 200
  const loginOk = await fetch(`${baseUrl}/api/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: 'alice_dev', password: 'password123' }),
  });
  assert.equal(loginOk.status, 200);
  const loginBody = await loginOk.json();
  assert.equal(loginBody.user.id, first.body.user.id);
  assert.ok(loginBody.token);

  // Wrong password -> 401
  const loginBad = await fetch(`${baseUrl}/api/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: 'alice_dev', password: 'wrong-password' }),
  });
  assert.equal(loginBad.status, 401);
});

test('real Mongoose bookmarks, drafts, solved problems, submissions, and bundle hydration', async () => {
  const { body: reg } = await registerUser({
    username: 'charlie_dsa',
    email: 'charlie@example.com',
    password: 'password123',
    name: 'Charlie',
  });
  const userId = reg.user.id;
  const authHeaders = {
    Authorization: `Bearer ${reg.token}`,
    'Content-Type': 'application/json',
  };

  // Toggle bookmark ON then OFF
  let res = await fetch(`${baseUrl}/api/users/${userId}/bookmarks`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ problemId: 'arrays_two-sum' }),
  });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), {
    bookmarkedProblemIds: ['arrays_two-sum'],
    bookmarked: true,
  });

  res = await fetch(`${baseUrl}/api/users/${userId}/bookmarks`, {
    headers: { Authorization: `Bearer ${reg.token}` },
  });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { bookmarkedProblemIds: ['arrays_two-sum'] });

  // Save code draft in Mongoose Map
  res = await fetch(`${baseUrl}/api/users/${userId}/drafts`, {
    method: 'PUT',
    headers: authHeaders,
    body: JSON.stringify({
      problemId: 'arrays_two-sum',
      language: 'python',
      code: 'class Solution:\n    pass',
    }),
  });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true, key: 'arrays_two-sum::python' });

  // Record solved problem and XP progression
  res = await fetch(`${baseUrl}/api/users/${userId}/solved`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ problemId: 'arrays_two-sum', xpEarned: 550 }),
  });
  assert.equal(res.status, 200);
  const solvedBody = await res.json();
  assert.equal(solvedBody.user.problemsSolved, 1);
  assert.equal(solvedBody.user.xp, 550);
  assert.equal(solvedBody.user.level, 2);
  assert.deepEqual(solvedBody.solvedProblemIds, ['arrays_two-sum']);

  // Duplicate solved call does not double-count XP
  res = await fetch(`${baseUrl}/api/users/${userId}/solved`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({ problemId: 'arrays_two-sum', xpEarned: 550 }),
  });
  assert.equal(res.status, 200);
  assert.equal((await res.json()).user.xp, 550);

  // Save submission to real Submission collection
  res = await fetch(`${baseUrl}/api/users/${userId}/submissions`, {
    method: 'POST',
    headers: authHeaders,
    body: JSON.stringify({
      problemId: 'arrays_two-sum',
      problemTitle: 'Two Sum',
      language: 'python',
      code: 'class Solution:\n    def twoSum(self, nums, target):\n        return [0, 1]',
      status: 'ACCEPTED',
      executionTimeMs: 14,
    }),
  });
  assert.equal(res.status, 201);
  const subBody = await res.json();
  assert.equal(subBody.submission.status, 'ACCEPTED');
  assert.equal(subBody.submission.language, 'python');

  // Verify full bundle hydration from MongoDB
  res = await fetch(`${baseUrl}/api/users/${userId}`, {
    headers: { Authorization: `Bearer ${reg.token}` },
  });
  assert.equal(res.status, 200);
  const bundle = await res.json();
  assert.deepEqual(bundle.bookmarkedProblemIds, ['arrays_two-sum']);
  assert.deepEqual(bundle.solvedProblemIds, ['arrays_two-sum']);
  assert.equal(bundle.drafts['arrays_two-sum::python'], 'class Solution:\n    pass');
  assert.equal(bundle.submissions.length, 1);
  assert.equal(bundle.submissions[0].problemTitle, 'Two Sum');

  // Delete draft and verify removal in MongoDB
  res = await fetch(
    `${baseUrl}/api/users/${userId}/drafts?problemId=arrays_two-sum&language=python`,
    { method: 'DELETE', headers: { Authorization: `Bearer ${reg.token}` } }
  );
  assert.equal(res.status, 200);

  const afterDelete = await fetch(`${baseUrl}/api/users/${userId}`, {
    headers: { Authorization: `Bearer ${reg.token}` },
  });
  const afterBundle = await afterDelete.json();
  assert.equal(afterBundle.drafts['arrays_two-sum::python'], undefined);
});

test('real Mongoose leaderboard sorts by XP/solved descending and omits sensitive fields', async () => {
  const u1 = await registerUser({
    username: 'rank_low',
    email: 'low@example.com',
    password: 'password123',
    name: 'Low XP',
  });
  const u2 = await registerUser({
    username: 'rank_top',
    email: 'top@example.com',
    password: 'password123',
    name: 'Top XP',
  });
  const u3 = await registerUser({
    username: 'rank_mid',
    email: 'mid@example.com',
    password: 'password123',
    name: 'Mid XP',
  });

  await fetch(`${baseUrl}/api/users/${u1.body.user.id}/solved`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${u1.body.token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ problemId: 'p1', xpEarned: 50 }),
  });
  await fetch(`${baseUrl}/api/users/${u2.body.user.id}/solved`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${u2.body.token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ problemId: 'p1', xpEarned: 300 }),
  });
  await fetch(`${baseUrl}/api/users/${u3.body.user.id}/solved`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${u3.body.token}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ problemId: 'p1', xpEarned: 150 }),
  });

  const res = await fetch(`${baseUrl}/api/leaderboard`);
  assert.equal(res.status, 200);
  const { users } = await res.json();
  assert.deepEqual(
    users.map((u) => u.username),
    ['rank_top', 'rank_mid', 'rank_low']
  );
  for (const entry of users) {
    assert.equal(entry.email, undefined);
    assert.equal(entry.passwordHash, undefined);
  }
});

test('cross-user access to private user endpoints is blocked with 403 Forbidden', async () => {
  const userA = await registerUser({
    username: 'owner_a',
    email: 'owner_a@example.com',
    password: 'password123',
    name: 'Owner A',
  });
  const userB = await registerUser({
    username: 'intruder_b',
    email: 'intruder_b@example.com',
    password: 'password123',
    name: 'Intruder B',
  });

  const targetId = userA.body.user.id;
  const intruderHeaders = {
    Authorization: `Bearer ${userB.body.token}`,
    'Content-Type': 'application/json',
  };

  const checks = [
    fetch(`${baseUrl}/api/users/${targetId}`, { headers: intruderHeaders }),
    fetch(`${baseUrl}/api/users/${targetId}/bookmarks`, { headers: intruderHeaders }),
    fetch(`${baseUrl}/api/users/${targetId}/bookmarks`, {
      method: 'POST',
      headers: intruderHeaders,
      body: JSON.stringify({ problemId: 'two-sum' }),
    }),
    fetch(`${baseUrl}/api/users/${targetId}/drafts`, {
      method: 'PUT',
      headers: intruderHeaders,
      body: JSON.stringify({ problemId: 'two-sum', language: 'python', code: 'pass' }),
    }),
    fetch(`${baseUrl}/api/users/${targetId}/profile`, {
      method: 'PUT',
      headers: intruderHeaders,
      body: JSON.stringify({ name: 'Hacked' }),
    }),
    fetch(`${baseUrl}/api/users/${targetId}/solved`, {
      method: 'POST',
      headers: intruderHeaders,
      body: JSON.stringify({ problemId: 'two-sum', xpEarned: 999 }),
    }),
    fetch(`${baseUrl}/api/users/${targetId}/submissions`, {
      method: 'POST',
      headers: intruderHeaders,
      body: JSON.stringify({
        problemId: 'two-sum',
        language: 'python',
        code: 'pass',
        status: 'ACCEPTED',
      }),
    }),
  ];

  const responses = await Promise.all(checks);
  for (const r of responses) {
    assert.equal(r.status, 403);
  }
});
