/**
 * CodeSystem judge harness (JavaScript / Node.js).
 *
 * Usage: node judge_runner.mjs <tests.json> <results.jsonl>
 *
 * Loads user code from solution.js (CommonJS or global class/function definitions)
 * and writes one JSON line per test case matching the Java/Python judge schema.
 */
import fs from 'node:fs';
import vm from 'node:vm';

const MAX_STDOUT = 4096;

class ListNode {
  constructor(val = 0, next = null) {
    this.val = val;
    this.next = next;
  }
}

class TreeNode {
  constructor(val = 0, left = null, right = null) {
    this.val = val;
    this.left = left;
    this.right = right;
  }
}

function buildList(arr) {
  if (!Array.isArray(arr) || arr.length === 0) return null;
  const dummy = new ListNode(0);
  let cur = dummy;
  for (const v of arr) {
    cur.next = new ListNode(v);
    cur = cur.next;
  }
  return dummy.next;
}

function listToArray(head) {
  const out = [];
  const seen = new Set();
  let cur = head;
  while (cur) {
    if (seen.has(cur) || out.length > 100000) {
      throw new Error('Cycle detected in returned ListNode');
    }
    seen.add(cur);
    out.push(cur.val);
    cur = cur.next;
  }
  return out;
}

function buildTree(arr) {
  if (!Array.isArray(arr) || arr.length === 0 || arr[0] === null || arr[0] === undefined) return null;
  const root = new TreeNode(arr[0]);
  const q = [root];
  let i = 1;
  while (q.length > 0 && i < arr.length) {
    const node = q.shift();
    if (i < arr.length && arr[i] !== null && arr[i] !== undefined) {
      node.left = new TreeNode(arr[i]);
      q.push(node.left);
    }
    i++;
    if (i < arr.length && arr[i] !== null && arr[i] !== undefined) {
      node.right = new TreeNode(arr[i]);
      q.push(node.right);
    }
    i++;
  }
  return root;
}

function treeToArray(root) {
  if (!root) return [];
  const out = [];
  const q = [root];
  while (q.length > 0 && out.length < 100000) {
    const node = q.shift();
    if (node) {
      out.push(node.val);
      q.push(node.left ?? null);
      q.push(node.right ?? null);
    } else {
      out.push(null);
    }
  }
  while (out.length > 0 && out[out.length - 1] === null) out.pop();
  return out;
}

function deepClone(val) {
  if (val === null || typeof val !== 'object') return val;
  if (Array.isArray(val)) return val.map(deepClone);
  const out = {};
  for (const k of Object.keys(val)) out[k] = deepClone(val[k]);
  return out;
}

function convert(val, type) {
  if (type === 'ListNode') return buildList(val);
  if (type === 'ListNode[]') return Array.isArray(val) ? val.map(buildList) : [];
  if (type === 'TreeNode') return buildTree(val);
  return deepClone(val);
}

function serialize(val, type) {
  if (type === 'void') return null;
  if (type === 'ListNode') return listToArray(val);
  if (type === 'ListNode[]') return Array.isArray(val) ? val.map(listToArray) : [];
  if (type === 'TreeNode') return treeToArray(val);
  if (type === 'List<TreeNode>') return Array.isArray(val) ? val.map(treeToArray) : [];
  if (typeof val === 'bigint') return Number(val);
  if (val === undefined) return null;
  return val;
}

function main() {
  const [testsPath, resultsPath] = process.argv.slice(2);
  const root = JSON.parse(fs.readFileSync(testsPath, 'utf8'));
  const sig = root.signature || {};
  const kind = sig.kind || 'function';

  if (kind === 'adapter') {
    throw new Error('Custom adapter problems currently support Java and Python.');
  }

  const userSource = fs.readFileSync('solution.js', 'utf8');
  let stdoutBuf = '';
  const appendOut = (args) => {
    const line = args.map((a) => (typeof a === 'string' ? a : JSON.stringify(a))).join(' ') + '\n';
    if (stdoutBuf.length < MAX_STDOUT) {
      stdoutBuf += line.slice(0, MAX_STDOUT - stdoutBuf.length);
    }
  };

  const sandboxConsole = {
    log: (...args) => appendOut(args),
    info: (...args) => appendOut(args),
    warn: (...args) => appendOut(args),
    error: (...args) => appendOut(args),
  };

  const exportsObj = {};
  const moduleObj = { exports: exportsObj };
  const context = vm.createContext({
    console: sandboxConsole,
    ListNode,
    TreeNode,
    module: moduleObj,
    exports: exportsObj,
    Math,
    Number,
    String,
    Boolean,
    Array,
    Object,
    Map,
    Set,
    BigInt,
    JSON,
    Infinity,
    NaN,
    isNaN,
    isFinite,
    parseInt,
    parseFloat,
    Int32Array,
    Float64Array,
    Uint8Array,
    Error,
    TypeError,
    RangeError,
  });

  // Expose top-level class/function declarations cleanly onto the sandbox global
  const wrapped = `${userSource}\n;if (typeof Solution !== 'undefined') { globalThis.Solution = Solution; }`;
  const targetClass = kind === 'design' && sig.className ? sig.className : null;
  const designExport = targetClass
    ? `\n;if (typeof ${targetClass} !== 'undefined') { globalThis[${JSON.stringify(targetClass)}] = ${targetClass}; }`
    : '';
  const methodExport =
    kind === 'function' && sig.method
      ? `\n;if (typeof ${sig.method} !== 'undefined') { globalThis[${JSON.stringify(sig.method)}] = ${sig.method}; }`
      : '';

  const script = new vm.Script(wrapped + designExport + methodExport, { filename: 'solution.js' });
  script.runInContext(context, { timeout: 2500 });

  const outLines = [];
  for (const tc of root.tests || []) {
    stdoutBuf = '';
    const res = { id: tc.id };
    const startNs = process.hrtime.bigint();
    try {
      const inp = tc.input || {};
      if (kind === 'function') {
        const SolutionClass = context.Solution || moduleObj.exports?.Solution;
        let fn = null;
        let thisArg = null;
        if (typeof SolutionClass === 'function') {
          thisArg = new SolutionClass();
          if (typeof thisArg[sig.method] === 'function') {
            fn = thisArg[sig.method];
          }
        }
        if (!fn && typeof context[sig.method] === 'function') {
          fn = context[sig.method];
        }
        if (!fn && typeof moduleObj.exports?.[sig.method] === 'function') {
          fn = moduleObj.exports[sig.method];
        }
        if (!fn && typeof moduleObj.exports === 'function') {
          fn = moduleObj.exports;
        }
        if (!fn) {
          throw new Error(`Method '${sig.method}' not found in class Solution or top-level scope.`);
        }
        const params = sig.params || [];
        const args = params.map((p) => convert(inp[p.name], p.type));
        const ret = fn.apply(thisArg, args);
        const output = sig.output || { mode: 'return' };
        const mode = output.mode || 'return';
        if (mode === 'return') {
          res.output = serialize(ret, sig.returns || 'void');
        } else {
          const idx = params.findIndex((p) => p.name === output.param);
          if (idx < 0) throw new Error(`Output parameter '${output.param}' not found.`);
          if (mode === 'param') {
            res.output = serialize(args[idx], params[idx].type);
          } else if (mode === 'prefix') {
            const k = Number(ret);
            const full = serialize(args[idx], params[idx].type);
            if (!Number.isFinite(k) || k < 0 || k > full.length) {
              throw new Error(`Returned length ${k} is out of range`);
            }
            res.output = full.slice(0, k);
          } else {
            throw new Error(`Unknown output mode ${mode}`);
          }
        }
      } else if (kind === 'design') {
        const clsName = sig.className;
        const Cls = context[clsName] || moduleObj.exports?.[clsName];
        if (typeof Cls !== 'function') {
          throw new Error(`class ${clsName} is not defined`);
        }
        const ctorParams = sig.constructor?.params || [];
        const methods = Object.fromEntries((sig.methods || []).map((m) => [m.name, m]));
        const ops = inp.ops || [];
        const argLists = inp.args || [];
        const out = [];
        let inst = null;
        for (let i = 0; i < ops.length; i++) {
          const op = ops[i];
          const a = argLists[i] || [];
          if (i === 0) {
            inst = new Cls(...a.map((x, j) => convert(x, ctorParams[j]?.type)));
            out.push(null);
          } else {
            const spec = methods[op];
            if (!spec) throw new Error(`Unknown operation ${op}`);
            if (typeof inst[op] !== 'function') throw new Error(`Method ${op} not found in class ${clsName}`);
            const r = inst[op](...a.map((x, j) => convert(x, spec.params?.[j]?.type)));
            out.push(serialize(r, spec.returns || 'void'));
          }
        }
        res.output = out;
      }
      res.status = 'OK';
    } catch (err) {
      res.status = 'RUNTIME_ERROR';
      res.error = err instanceof Error ? `${err.name}: ${err.message}` : String(err);
    }
    const elapsedMs = Number(process.hrtime.bigint() - startNs) / 1e6;
    res.timeMs = Math.round(elapsedMs * 100) / 100;
    res.stdout = stdoutBuf;
    outLines.push(JSON.stringify(res));
  }

  fs.writeFileSync(resultsPath, outLines.join('\n') + '\n', 'utf8');
}

try {
  main();
} catch (err) {
  process.stderr.write(err instanceof Error ? (err.stack || err.message) : String(err));
  process.exit(1);
}
