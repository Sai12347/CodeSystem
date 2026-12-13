import test from 'node:test';
import assert from 'node:assert/strict';
import bcrypt from 'bcryptjs';
import { createApp } from '../src/app.js';
import { User } from '../src/models/User.js';
import { signSessionToken } from '../src/middleware/authMiddleware.js';

/**
 * Express API tests (Code0 Task 4). Mongoose model methods are stubbed so the suite
 * runs without a live MongoDB instance while still exercising routes, validation,
 * controllers, and the global error handler end-to-end over HTTP.
 */
test('GET /api/health returns MERN stack metadata', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/health`);
    assert.equal(res.status, 200);
    const body = await res.json();
    assert.equal(body.ok, true);
    assert.match(body.stack, /MERN/);
  } finally {
    server.close();
  }
});

test('CORS allows *.ai.studio and same-origin custom hosts without returning 500', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();

  try {
    const aiStudioRes = await fetch(`http://127.0.0.1:${port}/api/health`, {
      headers: { Origin: 'https://codesystem.ai.studio' },
    });
    assert.equal(aiStudioRes.status, 200);
    assert.equal(aiStudioRes.headers.get('access-control-allow-origin'), 'https://codesystem.ai.studio');

    const sameOriginRes = await fetch(`http://127.0.0.1:${port}/api/health`, {
      headers: {
        Origin: 'https://custom-app.example.com',
        'X-Forwarded-Host': 'custom-app.example.com',
      },
    });
    assert.equal(sameOriginRes.status, 200);
    assert.equal(sameOriginRes.headers.get('access-control-allow-origin'), 'https://custom-app.example.com');

    const disallowedRes = await fetch(`http://127.0.0.1:${port}/api/health`, {
      headers: { Origin: 'https://evil.example.net' },
    });
    assert.equal(disallowedRes.status, 200);
    assert.equal(disallowedRes.headers.get('access-control-allow-origin'), null);
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test('bookmark endpoints enforce auth/ownership and toggle MongoDB user bookmarks', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const userId = '507f1f77bcf86cd799439011';
  const otherUserId = '507f1f77bcf86cd799439022';
  const user = {
    _id: userId,
    username: 'bookmarker',
    email: 'bookmarker@example.com',
    bookmarkedProblemIds: [],
    async save() {},
  };
  const token = signSessionToken(user);
  const authHeaders = { Authorization: `Bearer ${token}` };
  const originalFindById = User.findById;

  User.findById = async (id) => (String(id) === userId ? user : null);

  try {
    const url = `http://127.0.0.1:${port}/api/users/${userId}/bookmarks`;

    // Unauthenticated requests are rejected with 401
    let res = await fetch(url);
    assert.equal(res.status, 401);

    // Accessing another user's bookmarks is rejected with 403
    res = await fetch(`http://127.0.0.1:${port}/api/users/${otherUserId}/bookmarks`, {
      headers: authHeaders,
    });
    assert.equal(res.status, 403);

    res = await fetch(url, { headers: authHeaders });
    assert.equal(res.status, 200);
    assert.deepEqual(await res.json(), { bookmarkedProblemIds: [] });

    res = await fetch(url, {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ problemId: ' arrays ' }),
    });
    assert.equal(res.status, 200);
    assert.deepEqual(await res.json(), {
      bookmarkedProblemIds: ['arrays'],
      bookmarked: true,
    });

    res = await fetch(url, {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ problemId: 'arrays' }),
    });
    assert.equal(res.status, 200);
    assert.deepEqual(await res.json(), {
      bookmarkedProblemIds: [],
      bookmarked: false,
    });

    res = await fetch(`http://127.0.0.1:${port}/api/users/not-an-object-id/bookmarks`, {
      headers: authHeaders,
    });
    assert.equal(res.status, 403);

    res = await fetch(url, {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ problemId: '  ' }),
    });
    assert.equal(res.status, 400);

    // Reject unsupported submission language instead of coercing silently
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/submissions`, {
      method: 'POST',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        problemId: 'two-sum',
        language: 'cobol',
        code: 'DISPLAY 1.',
        status: 'ACCEPTED',
      }),
    });
    assert.equal(res.status, 400);

    // Reject unsafe avatarUrl scheme in profile updates
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/profile`, {
      method: 'PUT',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ avatarUrl: 'javascript:alert(1)' }),
    });
    assert.equal(res.status, 400);

    // Reject unsupported language or unsafe problemId keys in code drafts
    res = await fetch(`http://127.0.0.1:${port}/api/users/${userId}/drafts`, {
      method: 'PUT',
      headers: { ...authHeaders, 'Content-Type': 'application/json' },
      body: JSON.stringify({ problemId: 'two-sum', language: 'cobol', code: 'DISPLAY 1.' }),
    });
    assert.equal(res.status, 400);

    // Reject unverified email-only payload on /api/auth/google
    res = await fetch(`http://127.0.0.1:${port}/api/auth/google`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email: 'spoof@example.com', name: 'Spoof' }),
    });
    assert.equal(res.status, 400);

    User.findById = async () => null;
    res = await fetch(url, { headers: authHeaders });
    assert.equal(res.status, 401);
  } finally {
    User.findById = originalFindById;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('GET /api/leaderboard returns sorted public users and forwards errors', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const originalFind = User.find;
  const user = {
    _id: '507f1f77bcf86cd799439011',
    username: 'learner',
    name: 'Learner',
    avatarUrl: '/avatar.png',
    level: 2,
    xp: 750,
    problemsSolved: 4,
    streakDays: 3,
    email: 'private@example.com',
    passwordHash: 'secret',
  };
  const query = {
    sortBy: null,
    limitValue: null,
    projection: null,
    sort(value) {
      this.sortBy = value;
      return this;
    },
    limit(value) {
      this.limitValue = value;
      return this;
    },
    select(value) {
      this.projection = value;
      return Promise.resolve([user]);
    },
  };

  User.find = () => query;

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/leaderboard`);
    assert.equal(res.status, 200);
    assert.deepEqual(await res.json(), {
      users: [
        {
          id: user._id,
          username: user.username,
          name: user.name,
          avatarUrl: user.avatarUrl,
          level: user.level,
          xp: user.xp,
          problemsSolved: user.problemsSolved,
          streakDays: user.streakDays,
        },
      ],
    });
    assert.deepEqual(query.sortBy, { xp: -1, problemsSolved: -1 });
    assert.equal(query.limitValue, 20);
    assert.equal(query.projection, '_id username name avatarUrl level xp problemsSolved streakDays');

    User.find = () => {
      throw new Error('database unavailable');
    };
    const failedRes = await fetch(`http://127.0.0.1:${port}/api/leaderboard`);
    assert.equal(failedRes.status, 500);
    assert.deepEqual(await failedRes.json(), { error: 'database unavailable' });
  } finally {
    User.find = originalFind;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('POST /api/auth/register returns 201 Created with user and token', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const originalExists = User.exists;
  const originalCreate = User.create;
  let createdPayload = null;

  User.exists = async () => null;
  User.create = async (data) => {
    createdPayload = data;
    return new User(data);
  };

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: 'newcoder',
        email: 'newcoder@example.com',
        password: 'password123',
        name: 'New Coder',
      }),
    });

    assert.equal(res.status, 201);
    const body = await res.json();
    assert.equal(body.message, 'Account registered successfully');
    assert.equal(typeof body.token, 'string');
    assert.ok(body.token.length > 0);
    assert.equal(body.user.username, 'newcoder');
    assert.equal(body.user.email, 'newcoder@example.com');
    assert.equal(body.user.name, 'New Coder');
    assert.equal(body.user.passwordHash, undefined);
    assert.match(res.headers.get('set-cookie') || '', /codesystem_session=/);
    assert.ok(createdPayload?.passwordHash);
    assert.equal(await bcrypt.compare('password123', createdPayload.passwordHash), true);
  } finally {
    User.exists = originalExists;
    User.create = originalCreate;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('POST /api/auth/register returns 409 Conflict for duplicate username', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const originalExists = User.exists;
  const originalCreate = User.create;
  let createCalled = false;

  User.exists = async (filter) => (filter?.usernameLower ? { _id: 'existing-id' } : null);
  User.create = async () => {
    createCalled = true;
    throw new Error('User.create should not be called');
  };

  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/auth/register`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: 'existinguser',
        email: 'unique@example.com',
        password: 'password123',
      }),
    });

    assert.equal(res.status, 409);
    const body = await res.json();
    assert.match(body.error, /already taken/i);
    assert.equal(createCalled, false);
  } finally {
    User.exists = originalExists;
    User.create = originalCreate;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('POST /api/auth/register returns 400 Bad Request for invalid input', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const originalExists = User.exists;
  User.exists = async () => {
    throw new Error('Validation should reject before querying MongoDB');
  };

  try {
    const url = `http://127.0.0.1:${port}/api/auth/register`;
    const post = (body) =>
      fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });

    let res = await post({ username: 'validuser', email: 'not-an-email', password: 'password123' });
    assert.equal(res.status, 400);
    assert.match((await res.json()).error, /valid email/i);

    res = await post({ username: 'a!', email: 'ok@example.com', password: 'password123' });
    assert.equal(res.status, 400);
    assert.match((await res.json()).error, /username/i);

    res = await post({ username: 'validuser', email: 'ok@example.com', password: '123' });
    assert.equal(res.status, 400);
    assert.match((await res.json()).error, /at least 6/i);
  } finally {
    User.exists = originalExists;
    await new Promise((resolve) => server.close(resolve));
  }
});

test('unknown API routes return JSON 404', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  try {
    const res = await fetch(`http://127.0.0.1:${port}/api/does-not-exist`);
    assert.equal(res.status, 404);
    assert.deepEqual(await res.json(), { error: 'API route not found.' });
  } finally {
    await new Promise((resolve) => server.close(resolve));
  }
});

test('POST /api/auth/login returns 200 OK with valid credentials and 401 with wrong password', async () => {
  const app = createApp();
  const server = app.listen(0);
  const { port } = server.address();
  const originalFindOne = User.findOne;
  const passwordHash = await bcrypt.hash('secret123', 4);
  const mockUser = new User({
    username: 'coder',
    usernameLower: 'coder',
    email: 'coder@example.com',
    passwordHash,
    name: 'Coder',
  });

  User.findOne = async () => mockUser;

  try {
    const url = `http://127.0.0.1:${port}/api/auth/login`;

    const okRes = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: 'coder',
        password: 'secret123',
      }),
    });
    assert.equal(okRes.status, 200);
    const okBody = await okRes.json();
    assert.equal(okBody.message, 'Login successful');
    assert.equal(typeof okBody.token, 'string');
    assert.ok(okBody.token.length > 0);
    assert.equal(okBody.user.username, 'coder');
    assert.equal(okBody.user.email, 'coder@example.com');
    assert.match(okRes.headers.get('set-cookie') || '', /codesystem_session=/);

    const badRes = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        username: 'coder',
        password: 'wrong-password',
      }),
    });
    assert.equal(badRes.status, 401);
    const badBody = await badRes.json();
    assert.match(badBody.error, /invalid username\/email or password/i);
  } finally {
    User.findOne = originalFindOne;
    await new Promise((resolve) => server.close(resolve));
  }
});
