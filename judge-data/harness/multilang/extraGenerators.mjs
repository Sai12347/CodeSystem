/**
 * Self-contained single-file test harness generators for 6 booming market languages:
 *   - Rust (rust-1.93)
 *   - C# (.NET 10 / dotnet-csharp-10)
 *   - Kotlin (kotlin-2.4)
 *   - Swift (swift-6.4)
 *   - Ruby (ruby-4.0)
 *   - PHP (php-8.5)
 *
 * Each generator emits one JSON line per test case to stdout matching LocalJudge's
 * results.jsonl schema: {"id":"...","status":"OK","output":...,"timeMs":0.1,"stdout":""}
 */

function escStr(s) {
  return JSON.stringify(String(s ?? ''));
}

function escChar(c) {
  const ch = String(c ?? 'a').charAt(0) || 'a';
  if (ch === '\\') return "'\\\\'";
  if (ch === "'") return "'\\''";
  if (ch === '\n') return "'\\n'";
  if (ch === '\r') return "'\\r'";
  if (ch === '\t') return "'\\t'";
  return `'${ch}'`;
}

function toSnakeCase(name) {
  return String(name || '')
    .replace(/([a-z0-9])([A-Z])/g, '$1_$2')
    .toLowerCase();
}

function toPascalCase(name) {
  const s = String(name || '');
  return s ? s.charAt(0).toUpperCase() + s.slice(1) : s;
}

// =============================================================================
// Ruby Harness (reads tests.json from stdin — supports all JSON-compatible types)
// =============================================================================

export function generateRubyHarness(userCode) {
  return `require 'json'
require 'stringio'

${userCode}

raw = STDIN.read
root = JSON.parse(raw)
sig = root['signature'] || {}
kind = sig['kind'] || 'function'
tests = root['tests'] || []

def cs_call(sig, inp)
  method_name = sig['method']
  snake_name = method_name.gsub(/([a-z0-9])([A-Z])/, '\\1_\\2').downcase
  params = sig['params'] || []
  args = params.map { |p| Marshal.load(Marshal.dump(inp[p['name']])) }

  target = defined?(Solution) ? Solution.new : self
  fn = if target.respond_to?(method_name)
         method_name
       elsif target.respond_to?(snake_name)
         snake_name
       else
         raise NameError, "Method \#{method_name} (or \#{snake_name}) not found"
       end

  ret = target.public_send(fn, *args)
  out_spec = sig['output'] || { 'mode' => 'return' }
  mode = out_spec['mode'] || 'return'
  if mode == 'return'
    ret
  elsif mode == 'param'
    idx = params.index { |p| p['name'] == out_spec['param'] }
    args[idx]
  elsif mode == 'prefix'
    idx = params.index { |p| p['name'] == out_spec['param'] }
    arr = args[idx]
    arr.is_a?(Array) ? arr[0, ret.to_i] : arr
  else
    ret
  end
end

tests.each do |tc|
  res = { 'id' => tc['id'] }
  orig_stdout = $stdout
  cap = StringIO.new
  $stdout = cap
  t0 = Process.clock_gettime(Process::CLOCK_MONOTONIC)
  begin
    if kind != 'function'
      raise "Ruby harness currently supports function-style problems"
    end
    res['output'] = cs_call(sig, tc['input'] || {})
    res['status'] = 'OK'
  rescue Exception => e
    res.delete('output')
    res['status'] = 'RUNTIME_ERROR'
    res['error'] = "\#{e.class}: \#{e.message}"
  ensure
    $stdout = orig_stdout
  end
  res['timeMs'] = ((Process.clock_gettime(Process::CLOCK_MONOTONIC) - t0) * 1000.0).round(2)
  res['stdout'] = cap.string[0, 4096]
  STDOUT.puts(JSON.generate(res))
  STDOUT.flush
end
`;
}

// =============================================================================
// PHP Harness (reads tests.json from stdin — supports all JSON-compatible types)
// =============================================================================

export function generatePhpHarness(userCode) {
  const cleanedUser = String(userCode || '')
    .replace(/^\s*<\?php\b/i, '')
    .replace(/\?>\s*$/, '');

  return `<?php
error_reporting(E_ALL & ~E_DEPRECATED);

${cleanedUser}

$raw = stream_get_contents(STDIN);
$root = json_decode($raw, true);
$sig = $root['signature'] ?? [];
$kind = $sig['kind'] ?? 'function';
$tests = $root['tests'] ?? [];

foreach ($tests as $tc) {
    $res = ['id' => $tc['id']];
    ob_start();
    $t0 = hrtime(true);
    try {
        if ($kind !== 'function') {
            throw new RuntimeException('PHP harness currently supports function-style problems.');
        }
        $method = $sig['method'];
        $params = $sig['params'] ?? [];
        $inp = $tc['input'] ?? [];
        $args = [];
        foreach ($params as $p) {
            $args[] = $inp[$p['name']] ?? null;
        }
        if (class_exists('Solution')) {
            $sol = new Solution();
            if (!method_exists($sol, $method)) {
                throw new RuntimeException("Method {$method} not found on class Solution.");
            }
            $ret = $sol->$method(...$args);
        } elseif (function_exists($method)) {
            $ret = $method(...$args);
        } else {
            throw new RuntimeException("class Solution or function {$method} not found.");
        }
        $outSpec = $sig['output'] ?? ['mode' => 'return'];
        $mode = $outSpec['mode'] ?? 'return';
        if ($mode === 'param' || $mode === 'prefix') {
            $pIdx = 0;
            foreach ($params as $idx => $p) {
                if ($p['name'] === ($outSpec['param'] ?? '')) {
                    $pIdx = $idx;
                    break;
                }
            }
            $val = $args[$pIdx];
            $res['output'] = ($mode === 'prefix' && is_array($val)) ? array_slice($val, 0, intval($ret)) : $val;
        } else {
            $res['output'] = $ret;
        }
        $res['status'] = 'OK';
    } catch (Throwable $e) {
        unset($res['output']);
        $res['status'] = 'RUNTIME_ERROR';
        $res['error'] = get_class($e) . ': ' . $e->getMessage();
    }
    $captured = ob_get_clean();
    $elapsed = round((hrtime(true) - $t0) / 1e6, 2);
    $res['timeMs'] = $elapsed;
    $res['stdout'] = substr($captured === false ? '' : $captured, 0, 4096);
    echo json_encode($res, JSON_UNESCAPED_SLASHES) . "\\n";
    flush();
}
`;
}

// =============================================================================
// Rust Harness (pure std, zero external crates)
// =============================================================================

function rustLiteral(val, type) {
  switch (type) {
    case 'int': return `${Math.trunc(Number(val ?? 0))}i32`;
    case 'long': return `${Math.trunc(Number(val ?? 0))}i64`;
    case 'double': return `${Number(val ?? 0)}f64`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return escChar(val);
    case 'String': return `String::from(${escStr(val)})`;
    case 'int[]':
    case 'List<Integer>':
      return `vec![${(val || []).map((x) => `${Math.trunc(Number(x))}i32`).join(', ')}]`;
    case 'long[]':
    case 'List<Long>':
      return `vec![${(val || []).map((x) => `${Math.trunc(Number(x))}i64`).join(', ')}]`;
    case 'double[]':
      return `vec![${(val || []).map((x) => `${Number(x)}f64`).join(', ')}]`;
    case 'boolean[]':
    case 'List<Boolean>':
      return `vec![${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')}]`;
    case 'char[]':
      return `vec![${(val || []).map((x) => escChar(x)).join(', ')}]`;
    case 'String[]':
    case 'List<String>':
      return `vec![${(val || []).map((x) => `String::from(${escStr(x)})`).join(', ')}]`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `vec![${(val || []).map((r) => `vec![${(r || []).map((x) => `${Math.trunc(Number(x))}i32`).join(', ')}]`).join(', ')}]`;
    case 'char[][]':
      return `vec![${(val || []).map((r) => `vec![${(r || []).map((x) => escChar(x)).join(', ')}]`).join(', ')}]`;
    case 'List<List<String>>':
      return `vec![${(val || []).map((r) => `vec![${(r || []).map((x) => `String::from(${escStr(x)})`).join(', ')}]`).join(', ')}]`;
    default:
      throw new Error(`Unsupported Rust parameter type: ${type}`);
  }
}

function rustJsonExpr(expr, type) {
  switch (type) {
    case 'void': return 'String::from("null")';
    case 'int':
    case 'long':
    case 'double':
    case 'boolean': return `format!("{}", ${expr})`;
    case 'char': return `cs_json_str(&${expr}.to_string())`;
    case 'String': return `cs_json_str(&${expr})`;
    case 'int[]':
    case 'List<Integer>':
    case 'long[]':
    case 'List<Long>':
    case 'double[]':
    case 'boolean[]':
    case 'List<Boolean>':
      return `format!("[{}]", ${expr}.iter().map(|v| format!("{}", v)).collect::<Vec<_>>().join(","))`;
    case 'char[]':
      return `format!("[{}]", ${expr}.iter().map(|c| cs_json_str(&c.to_string())).collect::<Vec<_>>().join(","))`;
    case 'String[]':
    case 'List<String>':
      return `format!("[{}]", ${expr}.iter().map(|s| cs_json_str(s)).collect::<Vec<_>>().join(","))`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `format!("[{}]", ${expr}.iter().map(|row| format!("[{}]", row.iter().map(|v| format!("{}", v)).collect::<Vec<_>>().join(","))).collect::<Vec<_>>().join(","))`;
    case 'char[][]':
      return `format!("[{}]", ${expr}.iter().map(|row| format!("[{}]", row.iter().map(|c| cs_json_str(&c.to_string())).collect::<Vec<_>>().join(","))).collect::<Vec<_>>().join(","))`;
    case 'List<List<String>>':
      return `format!("[{}]", ${expr}.iter().map(|row| format!("[{}]", row.iter().map(|s| cs_json_str(s)).collect::<Vec<_>>().join(","))).collect::<Vec<_>>().join(","))`;
    default:
      throw new Error(`Unsupported Rust return type: ${type}`);
  }
}

export function generateRustHarness(signature, tests, userCode) {
  if (!signature || signature.kind !== 'function') {
    throw new Error('Rust harness currently supports function-style problems.');
  }
  const params = signature.params || [];
  const rawMethod = signature.method;
  const snakeMethod = toSnakeCase(rawMethod);
  // Match whichever naming style the user wrote in their impl Solution block
  const method = new RegExp(`\\bfn\\s+${rawMethod}\\b`).test(userCode) ? rawMethod : snakeMethod;
  const returns = signature.returns || 'void';
  const outSpec = signature.output || { mode: 'return' };
  const mode = outSpec.mode || 'return';

  const hasStructDef = /\bstruct\s+Solution\b/.test(userCode);

  const cases = tests.map((tc, idx) => {
    const decls = [];
    const callArgs = [];
    for (let i = 0; i < params.length; i++) {
      const p = params[i];
      const v = `a_${idx}_${i}`;
      const isMut = (mode === 'param' || mode === 'prefix') && outSpec.param === p.name;
      decls.push(`        let ${isMut ? 'mut ' : ''}${v} = ${rustLiteral(tc.input?.[p.name], p.type)};`);
      callArgs.push(isMut ? `&mut ${v}` : v);
    }

    let invoke;
    let outExpr;
    if (mode === 'return') {
      if (returns === 'void') {
        invoke = `        Solution::${method}(${callArgs.join(', ')});`;
        outExpr = 'String::from("null")';
      } else {
        invoke = `        let res = Solution::${method}(${callArgs.join(', ')});`;
        outExpr = rustJsonExpr('res', returns);
      }
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      const v = `a_${idx}_${pIdx}`;
      invoke = `        Solution::${method}(${callArgs.join(', ')});`;
      outExpr = rustJsonExpr(v, params[pIdx].type);
    } else {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      const v = `a_${idx}_${pIdx}`;
      invoke = `        let k = Solution::${method}(${callArgs.join(', ')}) as usize;\n        let slice_res = ${v}[..k.min(${v}.len())].to_vec();`;
      outExpr = rustJsonExpr('slice_res', params[pIdx].type);
    }

    return `    {
        let t0 = Instant::now();
${decls.join('\n')}
${invoke}
        let ms = t0.elapsed().as_secs_f64() * 1000.0;
        let out_json = ${outExpr};
        println!("{{\\"id\\":${escStr(tc.id).replace(/"/g, '\\"')},\\"status\\":\\"OK\\",\\"output\\":{},\\"timeMs\\":{:.2},\\"stdout\\":\\"\\"}}", out_json, ms);
    }`;
  });

  return `#![allow(unused_imports, dead_code, unused_variables, non_snake_case)]
use std::collections::{HashMap, HashSet, BTreeMap, BTreeSet, VecDeque, BinaryHeap};
use std::cmp::{min, max, Reverse, Ordering};
use std::time::Instant;

${hasStructDef ? '' : 'pub struct Solution;'}

fn cs_json_str(s: &str) -> String {
    let mut out = String::with_capacity(s.len() + 2);
    out.push('"');
    for ch in s.chars() {
        match ch {
            '"' => out.push_str("\\\\\\""),
            '\\\\' => out.push_str("\\\\\\\\"),
            '\\n' => out.push_str("\\\\n"),
            '\\r' => out.push_str("\\\\r"),
            '\\t' => out.push_str("\\\\t"),
            c => out.push(c),
        }
    }
    out.push('"');
    out
}

${userCode}

fn main() {
${cases.join('\n')}
}
`;
}

// =============================================================================
// C# (.NET 10) Harness
// =============================================================================

function csharpLiteral(val, type) {
  switch (type) {
    case 'int': return String(Math.trunc(Number(val ?? 0)));
    case 'long': return `${Math.trunc(Number(val ?? 0))}L`;
    case 'double': return `${Number(val ?? 0)}d`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return escChar(val);
    case 'String': return escStr(val);
    case 'int[]': return `new int[] { ${(val || []).map((x) => Math.trunc(Number(x))).join(', ')} }`;
    case 'List<Integer>': return `new List<int> { ${(val || []).map((x) => Math.trunc(Number(x))).join(', ')} }`;
    case 'long[]': return `new long[] { ${(val || []).map((x) => `${Math.trunc(Number(x))}L`).join(', ')} }`;
    case 'List<Long>': return `new List<long> { ${(val || []).map((x) => `${Math.trunc(Number(x))}L`).join(', ')} }`;
    case 'double[]': return `new double[] { ${(val || []).map((x) => `${Number(x)}d`).join(', ')} }`;
    case 'boolean[]': return `new bool[] { ${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')} }`;
    case 'List<Boolean>': return `new List<bool> { ${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')} }`;
    case 'char[]': return `new char[] { ${(val || []).map((x) => escChar(x)).join(', ')} }`;
    case 'String[]': return `new string[] { ${(val || []).map((x) => escStr(x)).join(', ')} }`;
    case 'List<String>': return `new List<string> { ${(val || []).map((x) => escStr(x)).join(', ')} }`;
    case 'int[][]':
      return `new int[][] { ${(val || []).map((r) => `new int[] { ${(r || []).map((x) => Math.trunc(Number(x))).join(', ')} }`).join(', ')} }`;
    case 'List<List<Integer>>':
      return `new List<IList<int>> { ${(val || []).map((r) => `new List<int> { ${(r || []).map((x) => Math.trunc(Number(x))).join(', ')} }`).join(', ')} }`;
    case 'char[][]':
      return `new char[][] { ${(val || []).map((r) => `new char[] { ${(r || []).map((x) => escChar(x)).join(', ')} }`).join(', ')} }`;
    case 'List<List<String>>':
      return `new List<IList<string>> { ${(val || []).map((r) => `new List<string> { ${(r || []).map((x) => escStr(x)).join(', ')} }`).join(', ')} }`;
    default:
      throw new Error(`Unsupported C# parameter type: ${type}`);
  }
}

export function generateCSharpHarness(signature, tests, userCode) {
  if (!signature || signature.kind !== 'function') {
    throw new Error('C# harness currently supports function-style problems.');
  }
  const params = signature.params || [];
  const rawMethod = signature.method;
  const pascalMethod = toPascalCase(rawMethod);
  const method = new RegExp(`\\b${rawMethod}\\s*\\(`).test(userCode) ? rawMethod : pascalMethod;
  const returns = signature.returns || 'void';
  const outSpec = signature.output || { mode: 'return' };
  const mode = outSpec.mode || 'return';

  const strippedUser = String(userCode || '').replace(/^\s*using\s+[\w.]+\s*;\s*$/gm, '');

  const cases = tests.map((tc, idx) => {
    const decls = params.map((p, i) => `            var a_${idx}_${i} = ${csharpLiteral(tc.input?.[p.name], p.type)};`);
    const callArgs = params.map((_, i) => `a_${idx}_${i}`).join(', ');
    let body;
    if (mode === 'return') {
      if (returns === 'void') {
        body = `            sol.${method}(${callArgs});\n            object? resObj = null;`;
      } else {
        body = `            object? resObj = sol.${method}(${callArgs});`;
      }
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `            sol.${method}(${callArgs});\n            object? resObj = a_${idx}_${pIdx};`;
    } else {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `            int k = sol.${method}(${callArgs});\n            object? resObj = a_${idx}_${pIdx}.Take(Math.Max(0, k)).ToArray();`;
    }

    return `        {
            var sw = Stopwatch.StartNew();
            try {
${decls.join('\n')}
                var sol = new Solution();
${body}
                sw.Stop();
                Console.WriteLine(JsonSerializer.Serialize(new Dictionary<string, object?> {
                    ["id"] = ${escStr(tc.id)},
                    ["status"] = "OK",
                    ["output"] = resObj,
                    ["timeMs"] = Math.Round(sw.Elapsed.TotalMilliseconds, 2),
                    ["stdout"] = ""
                }));
            } catch (Exception ex) {
                sw.Stop();
                Console.WriteLine(JsonSerializer.Serialize(new Dictionary<string, object?> {
                    ["id"] = ${escStr(tc.id)},
                    ["status"] = "RUNTIME_ERROR",
                    ["error"] = ex.GetType().Name + ": " + ex.Message,
                    ["timeMs"] = Math.Round(sw.Elapsed.TotalMilliseconds, 2),
                    ["stdout"] = ""
                }));
            }
        }`;
  });

  return `using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Linq;
using System.Text;
using System.Text.Json;

public class Program {
    public static void Main(string[] args) {
${cases.join('\n')}
    }
}

${strippedUser}
`;
}

// =============================================================================
// Kotlin Harness (pure Kotlin stdlib)
// =============================================================================

function kotlinLiteral(val, type) {
  switch (type) {
    case 'int': return String(Math.trunc(Number(val ?? 0)));
    case 'long': return `${Math.trunc(Number(val ?? 0))}L`;
    case 'double': return `${Number(val ?? 0)}.toDouble()`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return escChar(val);
    case 'String': return escStr(val);
    case 'int[]': return `intArrayOf(${(val || []).map((x) => Math.trunc(Number(x))).join(', ')})`;
    case 'List<Integer>': return `mutableListOf(${(val || []).map((x) => Math.trunc(Number(x))).join(', ')})`;
    case 'long[]': return `longArrayOf(${(val || []).map((x) => `${Math.trunc(Number(x))}L`).join(', ')})`;
    case 'List<Long>': return `mutableListOf(${(val || []).map((x) => `${Math.trunc(Number(x))}L`).join(', ')})`;
    case 'double[]': return `doubleArrayOf(${(val || []).map((x) => `${Number(x)}.toDouble()`).join(', ')})`;
    case 'boolean[]': return `booleanArrayOf(${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')})`;
    case 'List<Boolean>': return `mutableListOf(${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')})`;
    case 'char[]': return `charArrayOf(${(val || []).map((x) => escChar(x)).join(', ')})`;
    case 'String[]': return `arrayOf<String>(${(val || []).map((x) => escStr(x)).join(', ')})`;
    case 'List<String>': return `mutableListOf<String>(${(val || []).map((x) => escStr(x)).join(', ')})`;
    case 'int[][]':
      return `arrayOf(${(val || []).map((r) => `intArrayOf(${(r || []).map((x) => Math.trunc(Number(x))).join(', ')})`).join(', ')})`;
    case 'List<List<Integer>>':
      return `mutableListOf(${(val || []).map((r) => `mutableListOf(${(r || []).map((x) => Math.trunc(Number(x))).join(', ')})`).join(', ')})`;
    case 'char[][]':
      return `arrayOf(${(val || []).map((r) => `charArrayOf(${(r || []).map((x) => escChar(x)).join(', ')})`).join(', ')})`;
    case 'List<List<String>>':
      return `mutableListOf(${(val || []).map((r) => `mutableListOf(${(r || []).map((x) => escStr(x)).join(', ')})`).join(', ')})`;
    default:
      throw new Error(`Unsupported Kotlin parameter type: ${type}`);
  }
}

export function generateKotlinHarness(signature, tests, userCode) {
  if (!signature || signature.kind !== 'function') {
    throw new Error('Kotlin harness currently supports function-style problems.');
  }
  const params = signature.params || [];
  const method = signature.method;
  const returns = signature.returns || 'void';
  const outSpec = signature.output || { mode: 'return' };
  const mode = outSpec.mode || 'return';

  const cases = tests.map((tc, idx) => {
    const decls = params.map((p, i) => `        val a_${idx}_${i} = ${kotlinLiteral(tc.input?.[p.name], p.type)}`);
    const callArgs = params.map((_, i) => `a_${idx}_${i}`).join(', ');
    let body;
    if (mode === 'return') {
      body = returns === 'void'
        ? `        sol.${method}(${callArgs})\n        val resObj: Any? = null`
        : `        val resObj: Any? = sol.${method}(${callArgs})`;
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `        sol.${method}(${callArgs})\n        val resObj: Any? = a_${idx}_${pIdx}`;
    } else {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `        val k = sol.${method}(${callArgs})\n        val resObj: Any? = a_${idx}_${pIdx}.slice(0 until k.coerceIn(0, a_${idx}_${pIdx}.size))`;
    }

    return `    run {
        val t0 = System.nanoTime()
        try {
${decls.join('\n')}
            val sol = Solution()
${body}
            val ms = (System.nanoTime() - t0) / 1_000_000.0
            println("{\\"id\\":${escStr(tc.id).replace(/"/g, '\\"')},\\"status\\":\\"OK\\",\\"output\\":\${csToJson(resObj)},\\"timeMs\\":\${String.format(java.util.Locale.US, "%.2f", ms)},\\"stdout\\":\\"\\"}")
        } catch (e: Throwable) {
            val ms = (System.nanoTime() - t0) / 1_000_000.0
            println("{\\"id\\":${escStr(tc.id).replace(/"/g, '\\"')},\\"status\\":\\"RUNTIME_ERROR\\",\\"error\\":\${csJsonStr(e.javaClass.simpleName + ": " + (e.message ?: ""))},\\"timeMs\\":\${String.format(java.util.Locale.US, "%.2f", ms)},\\"stdout\\":\\"\\"}")
        }
    }`;
  });

  return `import java.util.*

fun csJsonStr(s: String): String {
    val sb = StringBuilder("\\"")
    for (ch in s) {
        when (ch) {
            '"' -> sb.append("\\\\\\"")
            '\\\\' -> sb.append("\\\\\\\\")
            '\\n' -> sb.append("\\\\n")
            '\\r' -> sb.append("\\\\r")
            '\\t' -> sb.append("\\\\t")
            else -> sb.append(ch)
        }
    }
    sb.append('"')
    return sb.toString()
}

fun csToJson(v: Any?): String = when (v) {
    null, Unit -> "null"
    is Boolean, is Int, is Long, is Double, is Float -> v.toString()
    is Char -> csJsonStr(v.toString())
    is String -> csJsonStr(v)
    is IntArray -> v.joinToString(",", "[", "]") { it.toString() }
    is LongArray -> v.joinToString(",", "[", "]") { it.toString() }
    is DoubleArray -> v.joinToString(",", "[", "]") { it.toString() }
    is BooleanArray -> v.joinToString(",", "[", "]") { it.toString() }
    is CharArray -> v.joinToString(",", "[", "]") { csJsonStr(it.toString()) }
    is Array<*> -> v.joinToString(",", "[", "]") { csToJson(it) }
    is Iterable<*> -> v.joinToString(",", "[", "]") { csToJson(it) }
    else -> csJsonStr(v.toString())
}

${userCode}

fun main() {
${cases.join('\n')}
}
`;
}

// =============================================================================
// Swift Harness (Foundation)
// =============================================================================

function swiftLiteral(val, type) {
  switch (type) {
    case 'int':
    case 'long': return String(Math.trunc(Number(val ?? 0)));
    case 'double': return `Double(${Number(val ?? 0)})`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return `Character(${escStr(String(val ?? 'a').charAt(0) || 'a')})`;
    case 'String': return escStr(val);
    case 'int[]':
    case 'List<Integer>':
    case 'long[]':
    case 'List<Long>':
      return `[${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}] as [Int]`;
    case 'double[]':
      return `[${(val || []).map((x) => Number(x)).join(', ')}] as [Double]`;
    case 'boolean[]':
    case 'List<Boolean>':
      return `[${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')}] as [Bool]`;
    case 'char[]':
      return `[${(val || []).map((x) => `Character(${escStr(String(x ?? 'a').charAt(0) || 'a')})`).join(', ')}] as [Character]`;
    case 'String[]':
    case 'List<String>':
      return `[${(val || []).map((x) => escStr(x)).join(', ')}] as [String]`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `[${(val || []).map((r) => `[${(r || []).map((x) => Math.trunc(Number(x))).join(', ')}]`).join(', ')}] as [[Int]]`;
    case 'char[][]':
      return `[${(val || []).map((r) => `[${(r || []).map((x) => `Character(${escStr(String(x ?? 'a').charAt(0) || 'a')})`).join(', ')}]`).join(', ')}] as [[Character]]`;
    case 'List<List<String>>':
      return `[${(val || []).map((r) => `[${(r || []).map((x) => escStr(x)).join(', ')}]`).join(', ')}] as [[String]]`;
    default:
      throw new Error(`Unsupported Swift parameter type: ${type}`);
  }
}

export function generateSwiftHarness(signature, tests, userCode) {
  if (!signature || signature.kind !== 'function') {
    throw new Error('Swift harness currently supports function-style problems.');
  }
  const params = signature.params || [];
  const method = signature.method;
  const returns = signature.returns || 'void';
  const outSpec = signature.output || { mode: 'return' };
  const mode = outSpec.mode || 'return';

  const cases = tests.map((tc, idx) => {
    const decls = [];
    const callArgs = [];
    for (let i = 0; i < params.length; i++) {
      const p = params[i];
      const v = `a_${idx}_${i}`;
      const isInout = (mode === 'param' || mode === 'prefix') && outSpec.param === p.name;
      decls.push(`    ${isInout ? 'var' : 'let'} ${v} = ${swiftLiteral(tc.input?.[p.name], p.type)}`);
      callArgs.push(isInout ? `&${v}` : v);
    }

    let body;
    if (mode === 'return') {
      body = returns === 'void'
        ? `    sol.${method}(${callArgs.join(', ')})\n    let resObj: Any = NSNull()`
        : `    let resObj: Any = sol.${method}(${callArgs.join(', ')})`;
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `    sol.${method}(${callArgs.join(', ')})\n    let resObj: Any = a_${idx}_${pIdx}`;
    } else {
      const pIdx = params.findIndex((p) => p.name === outSpec.param);
      body = `    let k = sol.${method}(${callArgs.join(', ')})\n    let resObj: Any = Array(a_${idx}_${pIdx}.prefix(max(0, k)))`;
    }

    return `do {
    let t0 = Date()
${decls.join('\n')}
    let sol = Solution()
${body}
    let ms = Date().timeIntervalSince(t0) * 1000.0
    print("{\\"id\\":${escStr(tc.id).replace(/"/g, '\\"')},\\"status\\":\\"OK\\",\\"output\\":\\(csToJson(resObj)),\\"timeMs\\":\\(String(format: "%.2f", ms)),\\"stdout\\":\\"\\"}")
}`;
  });

  return `import Foundation

func csJsonStr(_ s: String) -> String {
    var out = "\\""
    for ch in s {
        switch ch {
        case "\\"": out += "\\\\\\""
        case "\\\\": out += "\\\\\\\\"
        case "\\n": out += "\\\\n"
        case "\\r": out += "\\\\r"
        case "\\t": out += "\\\\t"
        default: out.append(ch)
        }
    }
    out += "\\""
    return out
}

func csToJson(_ v: Any) -> String {
    if v is NSNull { return "null" }
    if let b = v as? Bool { return b ? "true" : "false" }
    if let i = v as? Int { return String(i) }
    if let d = v as? Double { return String(d) }
    if let c = v as? Character { return csJsonStr(String(c)) }
    if let s = v as? String { return csJsonStr(s) }
    if let arr = v as? [Int] { return "[" + arr.map { String($0) }.joined(separator: ",") + "]" }
    if let arr = v as? [Double] { return "[" + arr.map { String($0) }.joined(separator: ",") + "]" }
    if let arr = v as? [Bool] { return "[" + arr.map { $0 ? "true" : "false" }.joined(separator: ",") + "]" }
    if let arr = v as? [Character] { return "[" + arr.map { csJsonStr(String($0)) }.joined(separator: ",") + "]" }
    if let arr = v as? [String] { return "[" + arr.map { csJsonStr($0) }.joined(separator: ",") + "]" }
    if let arr = v as? [[Int]] { return "[" + arr.map { csToJson($0) }.joined(separator: ",") + "]" }
    if let arr = v as? [[Character]] { return "[" + arr.map { csToJson($0) }.joined(separator: ",") + "]" }
    if let arr = v as? [[String]] { return "[" + arr.map { csToJson($0) }.joined(separator: ",") + "]" }
    return csJsonStr(String(describing: v))
}

${userCode}

${cases.join('\n')}
`;
}
