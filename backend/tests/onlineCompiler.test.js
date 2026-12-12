import test from 'node:test';
import assert from 'node:assert/strict';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import {
  validateOnlineCompilerUrl,
  getOnlineCompilerConfig,
  executeOnOnlineCompiler,
  runProblemOnOnlineCompiler,
  resetOnlineCompilerCache,
} from '../../judge-data/harness/multilang/onlineCompilerClient.mjs';
import { LocalJudge } from '../../frontend/judge/localJudge.ts';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..', '..');
const harnessDir = path.join(repoRoot, 'judge-data', 'harness');

test('validateOnlineCompilerUrl enforces HTTPS and blocks loopback/private hosts', () => {
  assert.equal(
    validateOnlineCompilerUrl('https://api.onlinecompiler.io/api/run-code-sync/'),
    'https://api.onlinecompiler.io/api/run-code-sync/'
  );
  assert.throws(() => validateOnlineCompilerUrl('http://api.onlinecompiler.io/api/run-code-sync/'), /https/);
  assert.throws(() => validateOnlineCompilerUrl('https://localhost/api/run-code-sync/'), /private|loopback/i);
  assert.throws(() => validateOnlineCompilerUrl('https://127.0.0.1/api/run-code-sync/'), /private|loopback/i);
  assert.throws(() => validateOnlineCompilerUrl('https://169.254.169.254/latest/meta-data/'), /private|loopback/i);
  assert.throws(() => validateOnlineCompilerUrl('https://10.0.0.5/run'), /private|loopback/i);
});

test('executeOnOnlineCompiler sends Authorization header, parses output, and redacts leaked keys', async () => {
  resetOnlineCompilerCache();
  let capturedUrl = '';
  let capturedHeaders = {};
  let capturedBody = null;

  const mockFetch = async (url, init) => {
    if (init.method === 'GET') {
      return new Response(JSON.stringify(['openjdk-25', 'python-3.14', 'g++-15', 'gcc-15', 'javascript-node-24', 'go-1.26']), {
        status: 200,
        headers: { 'Content-Type': 'application/json' },
      });
    }
    capturedUrl = url;
    capturedHeaders = init.headers;
    capturedBody = JSON.parse(init.body);
    return new Response(
      JSON.stringify({ output: '0 1\n', error: '', status: 'success', exit_code: 0, time: '0.025' }),
      { status: 200, headers: { 'Content-Type': 'application/json' } }
    );
  };

  const result = await executeOnOnlineCompiler(
    { language: 'java', code: 'public class Main {}', input: '4 9\n2 7 11 15\n' },
    { env: { ONLINECOMPILER_API_KEY: 'test-secret-key-xyz' }, fetchImpl: mockFetch }
  );

  assert.equal(capturedUrl, 'https://api.onlinecompiler.io/api/run-code-sync/');
  assert.equal(capturedHeaders.Authorization, 'test-secret-key-xyz');
  assert.equal(capturedBody.compiler, 'openjdk-25');
  assert.equal(result.stdout, '0 1\n');
  assert.equal(result.exitCode, 0);
  assert.equal(result.timedOut, false);
  assert.equal(result.timeMs, 25);

  // Verify secret redaction when upstream error echoes the key
  const errorFetch = async (_url, init) => {
    if (init.method === 'GET') return new Response('[]', { status: 404 });
    return new Response('Invalid key: test-secret-key-xyz', { status: 401 });
  };
  await assert.rejects(
    () => executeOnOnlineCompiler(
      { language: 'go', code: 'package main', input: '' },
      { env: { ONLINECOMPILER_API_KEY: 'test-secret-key-xyz' }, fetchImpl: errorFetch }
    ),
    (err) => {
      assert.match(err.message, /401/);
      assert.doesNotMatch(err.message, /test-secret-key-xyz/);
      assert.match(err.message, /\[REDACTED\]/);
      return true;
    }
  );
});

test('runProblemOnOnlineCompiler bundles harnesses and parses JSONL verdicts for Java, C++, and Go', async () => {
  resetOnlineCompilerCache();
  const sampleProblem = {
    signature: {
      kind: 'function',
      method: 'twoSum',
      params: [
        { name: 'nums', type: 'int[]' },
        { name: 'target', type: 'int' },
      ],
      returns: 'int[]',
    },
  };
  const sampleTests = [{ id: 't1', input: { nums: [2, 7, 11, 15], target: 9 } }];

  const seenBodies = [];
  const mockFetch = async (_url, init) => {
    if (init.method === 'GET') return new Response('[]', { status: 404 });
    const body = JSON.parse(init.body);
    seenBodies.push(body);
    return new Response(
      JSON.stringify({
        output: JSON.stringify({ id: 't1', status: 'OK', output: [0, 1], timeMs: 1.5, stdout: '' }) + '\n',
        error: '',
        exit_code: 0,
      }),
      { status: 200, headers: { 'Content-Type': 'application/json' } }
    );
  };

  for (const [language, userCode, expectedSnippet] of [
    ['java', 'class Solution { public int[] twoSum(int[] nums, int target) { return new int[]{0,1}; } }', 'public class Main'],
    ['cpp', 'class Solution { public: vector<int> twoSum(vector<int>& nums, int target) { return {0,1}; } };', 'ostream& out = cout;'],
    ['go', 'func twoSum(nums []int, target int) []int { return []int{0, 1} }', 'f := os.Stdout'],
    ['rust', 'impl Solution { pub fn two_sum(nums: Vec<i32>, target: i32) -> Vec<i32> { vec![0, 1] } }', 'struct Solution;'],
    ['csharp', 'public class Solution { public int[] TwoSum(int[] nums, int target) { return new int[]{0, 1}; } }', 'class Program'],
    ['kotlin', 'class Solution { fun twoSum(nums: IntArray, target: Int): IntArray { return intArrayOf(0, 1) } }', 'fun main()'],
    ['swift', 'class Solution { func twoSum(_ nums: [Int], _ target: Int) -> [Int] { return [0, 1] } }', 'import Foundation'],
    ['ruby', 'class Solution\n  def two_sum(nums, target)\n    [0, 1]\n  end\nend', "require 'json'"],
    ['php', '<?php\nclass Solution { function twoSum($nums, $target) { return [0, 1]; } }', 'json_encode'],
  ]) {
    const { rawResults, outcome } = await runProblemOnOnlineCompiler(
      { harnessDir, language, problem: sampleProblem, tests: sampleTests, userCode, adapterCode: null },
      { env: { ONLINECOMPILER_API_KEY: 'mock-key' }, fetchImpl: mockFetch }
    );
    assert.equal(outcome.compileError, null);
    assert.deepEqual(rawResults.get('t1')?.output, [0, 1]);
    assert.ok(seenBodies.at(-1).code.includes(expectedSnippet), `${language} payload should contain ${expectedSnippet}`);
  }
});

test('LocalJudge.health reports all 13 languages available when ONLINECOMPILER_API_KEY is configured', () => {
  const prevKey = process.env.ONLINECOMPILER_API_KEY;
  const prevMode = process.env.JUDGE_EXECUTION_MODE;
  try {
    process.env.ONLINECOMPILER_API_KEY = 'configured-test-key';
    process.env.JUDGE_EXECUTION_MODE = 'auto';
    assert.equal(getOnlineCompilerConfig().configured, true);

    const judge = new LocalJudge({ repoRoot });
    const h = judge.health();
    assert.equal(h.onlineCompilerConfigured, true);
    assert.equal(h.engine, 'local+onlinecompiler');
    for (const lang of [
      'java',
      'python',
      'cpp',
      'c',
      'javascript',
      'typescript',
      'go',
      'rust',
      'csharp',
      'kotlin',
      'swift',
      'ruby',
      'php',
    ]) {
      assert.equal(h.languages[lang], true, `${lang} should be available when OnlineCompiler key is set`);
    }
  } finally {
    if (prevKey === undefined) delete process.env.ONLINECOMPILER_API_KEY;
    else process.env.ONLINECOMPILER_API_KEY = prevKey;
    if (prevMode === undefined) delete process.env.JUDGE_EXECUTION_MODE;
    else process.env.JUDGE_EXECUTION_MODE = prevMode;
  }
});
