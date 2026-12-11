const test = require('node:test');
const assert = require('node:assert/strict');
const Problem = require('../models/Problem');

test('accepts a valid problem and defaults status to Todo', () => {
  const problem = new Problem({
    title: 'Two Sum',
    difficulty: 'Easy',
    tags: ['array', 'hash-table'],
  });

  assert.equal(problem.status, 'Todo');
  assert.equal(problem.validateSync(), undefined);
});

test('rejects invalid title, URL, difficulty, status, and notes', () => {
  const problem = new Problem({
    title: 'x',
    url: 'ftp://example.com/problem',
    difficulty: 'Impossible',
    status: 'Done',
    notes: 'n'.repeat(1001),
  });

  const error = problem.validateSync();
  assert.ok(error.errors.title);
  assert.ok(error.errors.url);
  assert.ok(error.errors.difficulty);
  assert.ok(error.errors.status);
  assert.ok(error.errors.notes);
});