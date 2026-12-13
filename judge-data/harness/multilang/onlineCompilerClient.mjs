/**
 * Server-side OnlineCompiler.io client for CodeSystem.
 *
 * Reads ONLINECOMPILER_API_KEY exclusively from process.env, validates the target URL,
 * and executes all 7 supported languages (java, python, cpp, c, javascript, typescript, go)
 * inside OnlineCompiler.io's remote sandbox via POST /api/run-code-sync/.
 */
import { readFileSync } from 'node:fs';
import path from 'node:path';
import { generateCppHarness, generateCHarness, generateGoHarness } from './generators.mjs';
import {
  generateRustHarness,
  generateCSharpHarness,
  generateKotlinHarness,
  generateSwiftHarness,
  generateRubyHarness,
  generatePhpHarness,
} from './extraGenerators.mjs';

const DEFAULT_API_URL = 'https://api.onlinecompiler.io/api/run-code-sync/';
const DEFAULT_TIMEOUT_MS = 25_000;

export const DEFAULT_ONLINECOMPILER_IDS = {
  java: 'openjdk-25',
  python: 'python-3.14',
  cpp: 'g++-15',
  c: 'gcc-15',
  javascript: 'javascript-node-24',
  typescript: 'javascript-node-24',
  go: 'go-1.26',
  rust: 'rust-1.93',
  csharp: 'dotnet-csharp-10',
  kotlin: 'kotlin-2.4',
  swift: 'swift-6.4',
  ruby: 'ruby-4.0',
  php: 'php-8.5',
};

const PRIVATE_HOST_PATTERNS = [
  /^localhost$/i,
  /^127\./,
  /^10\./,
  /^192\.168\./,
  /^169\.254\./,
  /^172\.(1[6-9]|2\d|3[01])\./,
  /^0\./,
  /^\[?::1\]?$/i,
  /^\[?fe80:/i,
  /^\[?fc00:/i,
  /^\[?fd/i,
];

/**
 * Validates that the configured OnlineCompiler URL uses HTTPS and does not target
 * loopback, link-local, or private network addresses.
 */
export function validateOnlineCompilerUrl(rawUrl) {
  const value = (rawUrl || DEFAULT_API_URL).trim();
  let parsed;
  try {
    parsed = new URL(value);
  } catch {
    throw new Error('Invalid ONLINECOMPILER_API_URL configuration.');
  }
  if (parsed.protocol !== 'https:') {
    throw new Error('ONLINECOMPILER_API_URL must use https://.');
  }
  const host = parsed.hostname.toLowerCase();
  if (PRIVATE_HOST_PATTERNS.some((re) => re.test(host))) {
    throw new Error('ONLINECOMPILER_API_URL cannot target private or loopback addresses.');
  }
  return parsed.toString();
}

export function getOnlineCompilerConfig(env = process.env) {
  const apiKey = typeof env.ONLINECOMPILER_API_KEY === 'string' ? env.ONLINECOMPILER_API_KEY.trim() : '';
  const rawEnvMode = typeof env.JUDGE_EXECUTION_MODE === 'string' ? env.JUDGE_EXECUTION_MODE.trim().toLowerCase() : '';
  const isProd = typeof env.NODE_ENV === 'string' && env.NODE_ENV.trim().toLowerCase() === 'production';
  let mode;
  if (rawEnvMode === 'remote-only' || rawEnvMode === 'onlinecompiler' || rawEnvMode === 'local' || rawEnvMode === 'auto') {
    mode = rawEnvMode;
  } else {
    mode = isProd ? 'remote-only' : 'auto';
  }
  const apiUrl = env.ONLINECOMPILER_API_URL ? env.ONLINECOMPILER_API_URL.trim() : DEFAULT_API_URL;
  let overrides = {};
  if (env.ONLINECOMPILER_COMPILERS_JSON) {
    try {
      const parsed = JSON.parse(env.ONLINECOMPILER_COMPILERS_JSON);
      if (parsed && typeof parsed === 'object') overrides = parsed;
    } catch {
      // Ignore malformed optional override JSON and fall back to defaults
    }
  }
  return {
    configured: apiKey.length > 0,
    apiKey,
    apiUrl,
    mode,
    localDisabled: mode === 'remote-only' || mode === 'onlinecompiler',
    compilers: { ...DEFAULT_ONLINECOMPILER_IDS, ...overrides },
  };
}

function redactSecret(text, secret) {
  if (!text) return '';
  if (!secret) return text;
  return String(text).split(secret).join('[REDACTED]');
}

let cachedDiscoveredCompilers = null;

async function resolveCompilerId(language, config, fetchImpl) {
  if (config.compilers[language]) {
    // Allow explicit env override to win immediately
    if (process.env.ONLINECOMPILER_COMPILERS_JSON) {
      return config.compilers[language];
    }
  }
  if (cachedDiscoveredCompilers && cachedDiscoveredCompilers[language]) {
    return cachedDiscoveredCompilers[language];
  }

  // Best-effort discovery from /api/compilers once per process so version bumps never break execution
  try {
    const syncUrl = new URL(validateOnlineCompilerUrl(config.apiUrl));
    const listUrl = new URL('/api/compilers', syncUrl.origin).toString();
    const res = await fetchImpl(listUrl, {
      method: 'GET',
      headers: { Authorization: config.apiKey },
      signal: AbortSignal.timeout(5_000),
    });
    if (res.ok) {
      const data = await res.json();
      const ids = Array.isArray(data)
        ? data.map((item) => (typeof item === 'string' ? item : item?.id || item?.compiler || '')).filter(Boolean)
        : [];
      if (ids.length > 0) {
        const pick = (patterns, fallback) => {
          for (const pat of patterns) {
            const found = ids.find((id) => pat.test(id));
            if (found) return found;
          }
          return fallback;
        };
        cachedDiscoveredCompilers = {
          java: pick([/^openjdk/i, /^java-/i], config.compilers.java),
          python: pick([/^python-3\.\d+$/i, /^python-3/i, /^python/i], config.compilers.python),
          cpp: pick([/^g\+\+/i, /^cpp-/i], config.compilers.cpp),
          c: pick([/^gcc-/i, /^c-gcc/i], config.compilers.c),
          javascript: pick([/^javascript-node/i, /^node/i], config.compilers.javascript),
          typescript: pick([/^javascript-node/i, /^node/i], config.compilers.typescript),
          go: pick([/^go-1/i, /^go$/i, /^golang/i], config.compilers.go),
          rust: pick([/^rust-/i, /^rust$/i], config.compilers.rust),
          csharp: pick([/^dotnet-csharp/i, /^csharp/i], config.compilers.csharp),
          kotlin: pick([/^kotlin-/i, /^kotlin$/i], config.compilers.kotlin),
          swift: pick([/^swift-/i, /^swift$/i], config.compilers.swift),
          ruby: pick([/^ruby-/i, /^ruby$/i], config.compilers.ruby),
          php: pick([/^php-/i, /^php$/i], config.compilers.php),
        };
        if (cachedDiscoveredCompilers[language]) {
          return cachedDiscoveredCompilers[language];
        }
      }
    }
  } catch {
    // Discovery is optional; fall back silently to defaults
  }

  return config.compilers[language] || DEFAULT_ONLINECOMPILER_IDS[language];
}

export function resetOnlineCompilerCache() {
  cachedDiscoveredCompilers = null;
}

/**
 * Sends a single synchronous execution request to OnlineCompiler.io.
 */
export async function executeOnOnlineCompiler(
  { language, code, input = '' },
  { env = process.env, fetchImpl = fetch, timeoutMs = DEFAULT_TIMEOUT_MS } = {}
) {
  const config = getOnlineCompilerConfig(env);
  if (!config.configured) {
    throw new Error('ONLINECOMPILER_API_KEY is not configured on the server.');
  }
  const safeUrl = validateOnlineCompilerUrl(config.apiUrl);
  const compiler = await resolveCompilerId(language, config, fetchImpl);

  const response = await fetchImpl(safeUrl, {
    method: 'POST',
    headers: {
      Authorization: config.apiKey,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ compiler, code, input }),
    signal: AbortSignal.timeout(timeoutMs),
  });

  const rawText = await response.text();
  if (!response.ok) {
    const safeMsg = redactSecret(rawText.slice(0, 400), config.apiKey);
    throw new Error(`OnlineCompiler API error (${response.status}): ${safeMsg || response.statusText}`);
  }

  let data;
  try {
    data = JSON.parse(rawText);
  } catch {
    throw new Error('OnlineCompiler API returned a non-JSON response.');
  }

  const stdout = typeof data.output === 'string'
    ? data.output
    : typeof data.stdout === 'string'
      ? data.stdout
      : '';
  const stderr = typeof data.error === 'string'
    ? data.error
    : typeof data.stderr === 'string'
      ? data.stderr
      : '';
  const exitCode = typeof data.exit_code === 'number'
    ? data.exit_code
    : typeof data.exitCode === 'number'
      ? data.exitCode
      : 0;
  const statusText = typeof data.status === 'string' ? data.status.toLowerCase() : '';
  const timedOut = exitCode === 124 || statusText.includes('timeout') || statusText.includes('time_limit');
  const timeSec = Number.parseFloat(String(data.time ?? '0'));

  return {
    compiler,
    stdout: redactSecret(stdout, config.apiKey),
    stderr: redactSecret(stderr, config.apiKey),
    exitCode,
    timedOut,
    timeMs: Number.isFinite(timeSec) ? Math.round(timeSec * 1000) : 0,
  };
}

function buildJavaSingleFileSource(harnessDir, userCode, adapterCode) {
  const javaDir = path.join(harnessDir, 'java');
  const stripPublic = (src) =>
    src
      .replace(/^\s*package\s+[\w.]+\s*;\s*$/gm, '')
      .replace(/^\s*public\s+(?=((final|abstract)\s+)?(class|interface|enum|record)\b)/gm, '');

  const listNode = stripPublic(readFileSync(path.join(javaDir, 'ListNode.java'), 'utf8'));
  const treeNode = stripPublic(readFileSync(path.join(javaDir, 'TreeNode.java'), 'utf8'));
  const judgeRaw = readFileSync(path.join(javaDir, 'Judge.java'), 'utf8');
  const judgeNoImports = stripPublic(judgeRaw.replace(/^\s*import\s+[\w.*]+\s*;\s*$/gm, ''));

  const userImports = [];
  const userBody = stripPublic(
    userCode.replace(/^\s*import\s+[\w.*]+\s*;\s*$/gm, (line) => {
      userImports.push(line.trim());
      return '';
    })
  );

  const adapterBody = adapterCode && adapterCode.trim()
    ? stripPublic(
        adapterCode.replace(/^\s*import\s+[\w.*]+\s*;\s*$/gm, (line) => {
          userImports.push(line.trim());
          return '';
        })
      )
    : '';

  const baseImports = [
    'import java.io.*;',
    'import java.lang.reflect.*;',
    'import java.math.*;',
    'import java.nio.charset.StandardCharsets;',
    'import java.nio.file.*;',
    'import java.util.*;',
    'import java.util.function.*;',
    'import java.util.stream.*;',
    ...userImports,
  ];
  const uniqueImports = Array.from(new Set(baseImports)).join('\n');

  return `${uniqueImports}

public class Main {
    public static void main(String[] args) throws Exception {
        byte[] stdinBytes = System.in.readAllBytes();
        Path dir = Files.createTempDirectory("cs-oc-");
        Path testsPath = dir.resolve("tests.json");
        Path resultsPath = dir.resolve("results.jsonl");
        Files.write(testsPath, stdinBytes);
        try {
            Method runAll = Judge.class.getDeclaredMethod("runAll", String.class, String.class);
            runAll.setAccessible(true);
            runAll.invoke(null, testsPath.toString(), resultsPath.toString());
        } catch (InvocationTargetException ite) {
            Throwable cause = ite.getCause() != null ? ite.getCause() : ite;
            cause.printStackTrace(System.err);
            System.exit(3);
        }
        if (Files.exists(resultsPath)) {
            System.out.print(Files.readString(resultsPath, StandardCharsets.UTF_8));
        }
    }
}

${listNode}

${treeNode}

${judgeNoImports}

${userBody}

${adapterBody}
`;
}

function buildPythonSingleFileSource(harnessDir, userCode, adapterCode) {
  const pyDir = path.join(harnessDir, 'python');
  const files = {
    'judge_lib.py': readFileSync(path.join(pyDir, 'judge_lib.py'), 'utf8'),
    'judge_prelude.py': readFileSync(path.join(pyDir, 'judge_prelude.py'), 'utf8'),
    'judge_runner.py': readFileSync(path.join(pyDir, 'judge_runner.py'), 'utf8'),
    'solution.py': `from judge_prelude import *  # noqa: F401,F403\n${userCode}`,
  };
  if (adapterCode && adapterCode.trim()) {
    files['adapter.py'] = adapterCode;
  }

  return `import base64, os, sys, tempfile, subprocess

FILES = ${JSON.stringify(
    Object.fromEntries(Object.entries(files).map(([k, v]) => [k, Buffer.from(v, 'utf8').toString('base64')]))
  )}

stdin_data = sys.stdin.read()
with tempfile.TemporaryDirectory() as td:
    for name, b64 in FILES.items():
        with open(os.path.join(td, name), "wb") as fh:
            fh.write(base64.b64decode(b64))
    tests_path = os.path.join(td, "tests.json")
    results_path = os.path.join(td, "results.jsonl")
    with open(tests_path, "w", encoding="utf-8") as fh:
        fh.write(stdin_data)
    proc = subprocess.run(
        [sys.executable, os.path.join(td, "judge_runner.py"), tests_path, results_path],
        cwd=td,
        capture_output=True,
        text=True,
    )
    if proc.stderr:
        sys.stderr.write(proc.stderr)
    if os.path.exists(results_path):
        with open(results_path, "r", encoding="utf-8") as fh:
            sys.stdout.write(fh.read())
    sys.exit(proc.returncode)
`;
}

function buildNodeSingleFileSource(harnessDir, jsSource) {
  const runnerSrc = readFileSync(path.join(harnessDir, 'javascript', 'judge_runner.mjs'), 'utf8');
  const runnerB64 = Buffer.from(runnerSrc, 'utf8').toString('base64');
  const solB64 = Buffer.from(jsSource, 'utf8').toString('base64');

  return `const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const stdinData = fs.readFileSync(0, 'utf8');
const td = fs.mkdtempSync(path.join(os.tmpdir(), 'cs-oc-node-'));
try {
  const testsPath = path.join(td, 'tests.json');
  const resultsPath = path.join(td, 'results.jsonl');
  fs.writeFileSync(testsPath, stdinData, 'utf8');
  fs.writeFileSync(path.join(td, 'judge_runner.mjs'), Buffer.from(${JSON.stringify(runnerB64)}, 'base64'));
  fs.writeFileSync(path.join(td, 'solution.js'), Buffer.from(${JSON.stringify(solB64)}, 'base64'));
  const res = spawnSync(process.execPath, ['judge_runner.mjs', testsPath, resultsPath], {
    cwd: td,
    encoding: 'utf8',
  });
  if (res.stderr) process.stderr.write(res.stderr);
  if (fs.existsSync(resultsPath)) {
    process.stdout.write(fs.readFileSync(resultsPath, 'utf8'));
  }
  process.exit(res.status ?? 1);
} finally {
  fs.rmSync(td, { recursive: true, force: true });
}
`;
}

export function parseJsonlResultsText(text) {
  const map = new Map();
  if (!text) return map;
  for (const line of String(text).split(/\r?\n/)) {
    const s = line.trim();
    if (!s || !s.startsWith('{')) continue;
    try {
      const node = JSON.parse(s);
      if (node && node.id) map.set(String(node.id), node);
    } catch {
      // Ignore non-JSON stdout lines
    }
  }
  return map;
}

/**
 * Evaluates a full problem test suite remotely via OnlineCompiler.io in one API call,
 * returning the parsed JSONL results map + outcome compatible with LocalJudge.buildVerdict.
 */
export async function runProblemOnOnlineCompiler(
  { harnessDir, language, problem, tests, userCode, adapterCode, jsSourceForTs },
  opts = {}
) {
  const testsPayload = JSON.stringify({
    signature: problem.signature,
    tests: tests.map((t) => ({ id: t.id, input: t.input })),
  });

  let remoteSource = '';
  let stdinPayload = '';

  if (language === 'cpp') {
    remoteSource = generateCppHarness(problem.signature, tests, userCode, '__STDOUT__');
  } else if (language === 'c') {
    remoteSource = generateCHarness(problem.signature, tests, userCode, '__STDOUT__');
  } else if (language === 'go') {
    remoteSource = generateGoHarness(problem.signature, tests, userCode, '__STDOUT__');
  } else if (language === 'rust') {
    remoteSource = generateRustHarness(problem.signature, tests, userCode);
  } else if (language === 'csharp') {
    remoteSource = generateCSharpHarness(problem.signature, tests, userCode);
  } else if (language === 'kotlin') {
    remoteSource = generateKotlinHarness(problem.signature, tests, userCode);
  } else if (language === 'swift') {
    remoteSource = generateSwiftHarness(problem.signature, tests, userCode);
  } else if (language === 'ruby') {
    remoteSource = generateRubyHarness(userCode);
    stdinPayload = testsPayload;
  } else if (language === 'php') {
    remoteSource = generatePhpHarness(userCode);
    stdinPayload = testsPayload;
  } else if (language === 'java') {
    remoteSource = buildJavaSingleFileSource(harnessDir, userCode, adapterCode);
    stdinPayload = testsPayload;
  } else if (language === 'python') {
    remoteSource = buildPythonSingleFileSource(harnessDir, userCode, adapterCode);
    stdinPayload = testsPayload;
  } else if (language === 'javascript' || language === 'typescript') {
    remoteSource = buildNodeSingleFileSource(harnessDir, jsSourceForTs ?? userCode);
    stdinPayload = testsPayload;
  } else {
    throw new Error(`Unsupported OnlineCompiler language: ${language}`);
  }

  const exec = await executeOnOnlineCompiler(
    { language, code: remoteSource, input: stdinPayload },
    opts
  );
  const rawResults = parseJsonlResultsText(exec.stdout);
  const stderr = exec.stderr.trim();

  // Distinguish compile/syntax errors from runtime test verdicts
  const compiledLangs = new Set(['java', 'cpp', 'c', 'go', 'rust', 'csharp', 'kotlin', 'swift']);
  const looksLikeCompileError =
    !exec.timedOut &&
    exec.exitCode !== 0 &&
    rawResults.size === 0 &&
    (compiledLangs.has(language) || /SyntaxError|IndentationError|Parse error/i.test(stderr));

  return {
    rawResults,
    outcome: {
      timedOut: exec.timedOut,
      compileError: looksLikeCompileError ? (stderr || exec.stdout.trim() || `Compilation failed (exit code ${exec.exitCode}).`).slice(0, 4000) : null,
      stderr: stderr.slice(0, 4000),
    },
  };
}
