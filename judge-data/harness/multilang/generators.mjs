/**
 * Multi-language harness generators for C++17, C11, and Go.
 * Generates a self-contained runner that executes typed problem tests
 * and emits JSONL rows compatible with LocalJudge (results.jsonl).
 */

function escapeCString(s) {
  let out = '"';
  for (const ch of String(s)) {
    if (ch === '\\') out += '\\\\';
    else if (ch === '"') out += '\\"';
    else if (ch === '\n') out += '\\n';
    else if (ch === '\r') out += '\\r';
    else if (ch === '\t') out += '\\t';
    else out += ch;
  }
  return out + '"';
}

function escapeCChar(ch) {
  const s = String(ch || '\0');
  const c = s.length > 0 ? s[0] : '\0';
  if (c === '\\') return "'\\\\'";
  if (c === "'") return "'\\''";
  if (c === '\n') return "'\\n'";
  if (c === '\r') return "'\\r'";
  if (c === '\t') return "'\\t'";
  return `'${c}'`;
}

// =============================================================================
// C++17 Harness Generator
// =============================================================================

function cppType(t) {
  switch (t) {
    case 'int': return 'int';
    case 'long': return 'long long';
    case 'double': return 'double';
    case 'boolean': return 'bool';
    case 'char': return 'char';
    case 'String': return 'string';
    case 'int[]':
    case 'List<Integer>': return 'vector<int>';
    case 'long[]':
    case 'List<Long>': return 'vector<long long>';
    case 'double[]': return 'vector<double>';
    case 'boolean[]':
    case 'List<Boolean>': return 'vector<bool>';
    case 'char[]': return 'vector<char>';
    case 'String[]':
    case 'List<String>': return 'vector<string>';
    case 'int[][]':
    case 'List<List<Integer>>': return 'vector<vector<int>>';
    case 'char[][]': return 'vector<vector<char>>';
    case 'List<List<String>>': return 'vector<vector<string>>';
    case 'ListNode': return 'ListNode*';
    case 'ListNode[]': return 'vector<ListNode*>';
    case 'TreeNode': return 'TreeNode*';
    case 'List<TreeNode>': return 'vector<TreeNode*>';
    case 'void': return 'void';
    default: return null;
  }
}

function cppLiteral(val, type) {
  switch (type) {
    case 'int': return String(Math.trunc(Number(val ?? 0)));
    case 'long': return `${Math.trunc(Number(val ?? 0))}LL`;
    case 'double': {
      const n = Number(val ?? 0);
      return Number.isFinite(n) ? (Number.isInteger(n) ? `${n}.0` : String(n)) : '0.0';
    }
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return escapeCChar(val);
    case 'String': return `string(${escapeCString(val ?? '')})`;
    case 'int[]':
    case 'List<Integer>':
      return `vector<int>{${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}}`;
    case 'long[]':
    case 'List<Long>':
      return `vector<long long>{${(val || []).map((x) => `${Math.trunc(Number(x))}LL`).join(', ')}}`;
    case 'double[]':
      return `vector<double>{${(val || []).map((x) => Number(x)).join(', ')}}`;
    case 'boolean[]':
    case 'List<Boolean>':
      return `vector<bool>{${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')}}`;
    case 'char[]':
      return `vector<char>{${(val || []).map((x) => escapeCChar(x)).join(', ')}}`;
    case 'String[]':
    case 'List<String>':
      return `vector<string>{${(val || []).map((x) => `string(${escapeCString(x)})`).join(', ')}}`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `vector<vector<int>>{${(val || []).map((row) => `{${(row || []).map((x) => Math.trunc(Number(x))).join(', ')}}`).join(', ')}}`;
    case 'char[][]':
      return `vector<vector<char>>{${(val || []).map((row) => `{${(row || []).map((x) => escapeCChar(x)).join(', ')}}`).join(', ')}}`;
    case 'List<List<String>>':
      return `vector<vector<string>>{${(val || []).map((row) => `{${(row || []).map((x) => `string(${escapeCString(x)})`).join(', ')}}`).join(', ')}}`;
    case 'ListNode':
      return `buildList({${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}})`;
    case 'ListNode[]':
      return `vector<ListNode*>{${(val || []).map((arr) => `buildList({${(arr || []).map((x) => Math.trunc(Number(x))).join(', ')}})`).join(', ')}}`;
    case 'TreeNode':
      return `buildTree({${(val || []).map((x) => (x === null || x === undefined ? 'nullopt' : `optional<int>(${Math.trunc(Number(x))})`)).join(', ')}})`;
    default:
      throw new Error(`Unsupported C++ parameter type: ${type}`);
  }
}

export function generateCppHarness(signature, tests, userCode, resultsPath) {
  const kind = signature?.kind || 'function';
  if (kind !== 'function' && kind !== 'design') {
    throw new Error('Custom adapter problems currently support Java and Python.');
  }

  const sanitizedUser = String(userCode)
    .replace(/#include\s*<bits\/stdc\+\+\.h>/g, '')
    .trim();

  const casesCode = [];

  if (kind === 'function') {
    const method = signature.method;
    const params = signature.params || [];
    const returns = signature.returns || 'void';
    const output = signature.output || { mode: 'return' };
    const mode = output.mode || 'return';

    for (const p of params) {
      if (!cppType(p.type)) throw new Error(`Unsupported C++ type '${p.type}' for parameter '${p.name}'.`);
    }
    if (!cppType(returns)) throw new Error(`Unsupported C++ return type '${returns}'.`);

    tests.forEach((tc, idx) => {
      const inp = tc.input || {};
      const decls = params.map((p, i) => `        ${cppType(p.type)} arg_${i} = ${cppLiteral(inp[p.name], p.type)};`).join('\n');
      const callArgs = params.map((_, i) => `arg_${i}`).join(', ');

      let invokeAndSerialize = '';
      if (mode === 'return') {
        if (returns === 'void') {
          invokeAndSerialize = `        sol.${method}(${callArgs});\n        string outJson = "null";`;
        } else {
          invokeAndSerialize = `        auto ret = sol.${method}(${callArgs});\n        string outJson = toJson(ret);`;
        }
      } else {
        const pIdx = params.findIndex((p) => p.name === output.param);
        if (pIdx < 0) throw new Error(`Output param '${output.param}' not found.`);
        if (mode === 'param') {
          invokeAndSerialize = `        sol.${method}(${callArgs});\n        string outJson = toJson(arg_${pIdx});`;
        } else if (mode === 'prefix') {
          invokeAndSerialize = [
            `        auto k = sol.${method}(${callArgs});`,
            `        if (k < 0 || (size_t)k > arg_${pIdx}.size()) throw runtime_error("Returned length out of range");`,
            `        arg_${pIdx}.resize((size_t)k);`,
            `        string outJson = toJson(arg_${pIdx});`,
          ].join('\n');
        } else {
          throw new Error(`Unsupported C++ output mode: ${mode}`);
        }
      }

      casesCode.push(`    {
        auto t0 = chrono::steady_clock::now();
        try {
            Solution sol;
${decls}
${invokeAndSerialize}
            double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
            out << "{\\"id\\":" << jsonString(${escapeCString(tc.id)}) << ",\\"status\\":\\"OK\\",\\"output\\":" << outJson << ",\\"timeMs\\":" << fixed << setprecision(2) << ms << ",\\"stdout\\":\\"\\"}\\n";
        } catch (const exception& e) {
            double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
            out << "{\\"id\\":" << jsonString(${escapeCString(tc.id)}) << ",\\"status\\":\\"RUNTIME_ERROR\\",\\"error\\":" << jsonString(e.what()) << ",\\"timeMs\\":" << fixed << setprecision(2) << ms << ",\\"stdout\\":\\"\\"}\\n";
        } catch (...) {
            double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
            out << "{\\"id\\":" << jsonString(${escapeCString(tc.id)}) << ",\\"status\\":\\"RUNTIME_ERROR\\",\\"error\\":\\"Unknown C++ exception\\",\\"timeMs\\":" << fixed << setprecision(2) << ms << ",\\"stdout\\":\\"\\"}\\n";
        }
    }`);
    });
  } else {
    // Design class
    const clsName = signature.className;
    const ctorParams = signature.constructor?.params || [];
    const methodMap = Object.fromEntries((signature.methods || []).map((m) => [m.name, m]));

    tests.forEach((tc) => {
      const ops = tc.input?.ops || [];
      const argLists = tc.input?.args || [];
      const lines = [];
      lines.push(`            vector<string> results;`);
      for (let i = 0; i < ops.length; i++) {
        const op = ops[i];
        const a = argLists[i] || [];
        if (i === 0) {
          const ctorArgs = ctorParams.map((p, j) => cppLiteral(a[j], p.type)).join(', ');
          lines.push(`            ${clsName} inst(${ctorArgs});`);
          lines.push(`            results.push_back("null");`);
        } else {
          const spec = methodMap[op];
          if (!spec) throw new Error(`Unknown design operation '${op}'`);
          const mArgs = (spec.params || []).map((p, j) => cppLiteral(a[j], p.type)).join(', ');
          if (!spec.returns || spec.returns === 'void') {
            lines.push(`            inst.${op}(${mArgs});`);
            lines.push(`            results.push_back("null");`);
          } else {
            lines.push(`            results.push_back(toJson(inst.${op}(${mArgs})));`);
          }
        }
      }
      lines.push(`            string outJson = "[";`);
      lines.push(`            for (size_t i = 0; i < results.size(); ++i) { if (i) outJson += ","; outJson += results[i]; }`);
      lines.push(`            outJson += "]";`);

      casesCode.push(`    {
        auto t0 = chrono::steady_clock::now();
        try {
${lines.join('\n')}
            double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
            out << "{\\"id\\":" << jsonString(${escapeCString(tc.id)}) << ",\\"status\\":\\"OK\\",\\"output\\":" << outJson << ",\\"timeMs\\":" << fixed << setprecision(2) << ms << ",\\"stdout\\":\\"\\"}\\n";
        } catch (const exception& e) {
            double ms = chrono::duration<double, milli>(chrono::steady_clock::now() - t0).count();
            out << "{\\"id\\":" << jsonString(${escapeCString(tc.id)}) << ",\\"status\\":\\"RUNTIME_ERROR\\",\\"error\\":" << jsonString(e.what()) << ",\\"timeMs\\":" << fixed << setprecision(2) << ms << ",\\"stdout\\":\\"\\"}\\n";
        }
    }`);
    });
  }

  return `#include <algorithm>
#include <chrono>
#include <climits>
#include <cmath>
#include <deque>
#include <fstream>
#include <functional>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <numeric>
#include <optional>
#include <queue>
#include <set>
#include <sstream>
#include <stack>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
using namespace std;

struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};

static ListNode* buildList(const vector<int>& vals) {
    ListNode dummy(0);
    ListNode* cur = &dummy;
    for (int v : vals) {
        cur->next = new ListNode(v);
        cur = cur->next;
    }
    return dummy.next;
}

static TreeNode* buildTree(const vector<optional<int>>& vals) {
    if (vals.empty() || !vals[0].has_value()) return nullptr;
    TreeNode* root = new TreeNode(*vals[0]);
    queue<TreeNode*> q;
    q.push(root);
    size_t i = 1;
    while (!q.empty() && i < vals.size()) {
        TreeNode* node = q.front();
        q.pop();
        if (i < vals.size() && vals[i].has_value()) {
            node->left = new TreeNode(*vals[i]);
            q.push(node->left);
        }
        i++;
        if (i < vals.size() && vals[i].has_value()) {
            node->right = new TreeNode(*vals[i]);
            q.push(node->right);
        }
        i++;
    }
    return root;
}

static string jsonString(const string& s) {
    string out = "\\"";
    for (unsigned char c : s) {
        if (c == '\\\\') out += "\\\\\\\\";
        else if (c == '"') out += "\\\\\\"";
        else if (c == '\\n') out += "\\\\n";
        else if (c == '\\r') out += "\\\\r";
        else if (c == '\\t') out += "\\\\t";
        else if (c < 0x20) {
            char buf[8];
            snprintf(buf, sizeof(buf), "\\\\u%04x", c);
            out += buf;
        } else out += static_cast<char>(c);
    }
    out += "\\"";
    return out;
}

static string toJson(int v) { return to_string(v); }
static string toJson(long long v) { return to_string(v); }
static string toJson(double v) {
    if (!isfinite(v)) return "null";
    ostringstream oss;
    oss << setprecision(12) << v;
    return oss.str();
}
static string toJson(bool v) { return v ? "true" : "false"; }
static string toJson(char v) { return jsonString(string(1, v)); }
static string toJson(const string& v) { return jsonString(v); }
static string toJson(ListNode* head) {
    string out = "[";
    unordered_set<ListNode*> seen;
    int count = 0;
    while (head) {
        if (seen.count(head) || count > 100000) throw runtime_error("Cycle detected in ListNode");
        seen.insert(head);
        if (count++) out += ",";
        out += to_string(head->val);
        head = head->next;
    }
    out += "]";
    return out;
}
static string toJson(TreeNode* root) {
    if (!root) return "[]";
    vector<optional<int>> vals;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty() && vals.size() < 100000) {
        TreeNode* n = q.front();
        q.pop();
        if (n) {
            vals.push_back(n->val);
            q.push(n->left);
            q.push(n->right);
        } else {
            vals.push_back(nullopt);
        }
    }
    while (!vals.empty() && !vals.back().has_value()) vals.pop_back();
    string out = "[";
    for (size_t i = 0; i < vals.size(); ++i) {
        if (i) out += ",";
        out += vals[i].has_value() ? to_string(*vals[i]) : "null";
    }
    out += "]";
    return out;
}
template <typename T>
static string toJson(const vector<T>& v) {
    string out = "[";
    for (size_t i = 0; i < v.size(); ++i) {
        if (i) out += ",";
        out += toJson(v[i]);
    }
    out += "]";
    return out;
}
static string toJson(const vector<bool>& v) {
    string out = "[";
    for (size_t i = 0; i < v.size(); ++i) {
        if (i) out += ",";
        out += v[i] ? "true" : "false";
    }
    out += "]";
    return out;
}

// --- User Code ---
${sanitizedUser}

int main() {
${resultsPath === '__STDOUT__' ? '    ostream& out = cout;' : `    ofstream out(${escapeCString(resultsPath)});\n    if (!out.is_open()) return 2;`}
${casesCode.join('\n')}
    out.flush();
    return 0;
}
`;
}

// =============================================================================
// C11 Harness Generator
// =============================================================================

function cSupportedParam(type) {
  return [
    'int', 'long', 'double', 'boolean', 'char', 'String',
    'int[]', 'List<Integer>', 'long[]', 'List<Long>', 'double[]', 'boolean[]', 'char[]', 'String[]', 'List<String>',
    'int[][]', 'char[][]', 'ListNode', 'TreeNode',
  ].includes(type);
}

function cSupportedReturn(type) {
  return [
    'void', 'int', 'long', 'double', 'boolean', 'char', 'String',
    'int[]', 'List<Integer>', 'long[]', 'double[]', 'boolean[]', 'ListNode', 'TreeNode',
  ].includes(type);
}

function cReturnNeedsSize(type) {
  return ['int[]', 'List<Integer>', 'long[]', 'double[]', 'boolean[]'].includes(type);
}

export function generateCHarness(signature, tests, userCode, resultsPath) {
  const kind = signature?.kind || 'function';
  if (kind !== 'function') {
    throw new Error('C currently supports function-based problems. Use C++, Java, Python, JavaScript, or TypeScript for class-design/adapter problems.');
  }

  const method = signature.method;
  const params = signature.params || [];
  const returns = signature.returns || 'void';
  const output = signature.output || { mode: 'return' };
  const mode = output.mode || 'return';

  for (const p of params) {
    if (!cSupportedParam(p.type)) {
      throw new Error(`C harness does not support parameter type '${p.type}'. Try C++, Java, Python, or JavaScript for this problem.`);
    }
  }
  if (!cSupportedReturn(returns)) {
    throw new Error(`C harness does not support return type '${returns}'. Try C++, Java, Python, or JavaScript for this problem.`);
  }

  const cases = tests.map((tc, tIdx) => {
    const inp = tc.input || {};
    const setup = [];
    const callArgs = [];

    params.forEach((p, i) => {
      const v = inp[p.name];
      const varName = `a_${tIdx}_${i}`;
      switch (p.type) {
        case 'int':
          setup.push(`        int ${varName} = ${Math.trunc(Number(v ?? 0))};`);
          callArgs.push(varName);
          break;
        case 'long':
          setup.push(`        long long ${varName} = ${Math.trunc(Number(v ?? 0))}LL;`);
          callArgs.push(varName);
          break;
        case 'double':
          setup.push(`        double ${varName} = ${Number(v ?? 0)};`);
          callArgs.push(varName);
          break;
        case 'boolean':
          setup.push(`        bool ${varName} = ${v ? 'true' : 'false'};`);
          callArgs.push(varName);
          break;
        case 'char':
          setup.push(`        char ${varName} = ${escapeCChar(v)};`);
          callArgs.push(varName);
          break;
        case 'String': {
          const s = String(v ?? '');
          setup.push(`        char ${varName}[] = ${escapeCString(s)};`);
          callArgs.push(varName);
          break;
        }
        case 'int[]':
        case 'List<Integer>': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        int *${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            setup.push(`        int ${varName}[] = {${arr.map((x) => Math.trunc(Number(x))).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'long[]':
        case 'List<Long>': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        long long *${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            setup.push(`        long long ${varName}[] = {${arr.map((x) => `${Math.trunc(Number(x))}LL`).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'double[]': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        double *${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            setup.push(`        double ${varName}[] = {${arr.map((x) => Number(x)).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'boolean[]': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        bool *${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            setup.push(`        bool ${varName}[] = {${arr.map((x) => (x ? 'true' : 'false')).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'char[]': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        char *${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            setup.push(`        char ${varName}[] = {${arr.map((x) => escapeCChar(x)).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'String[]':
        case 'List<String>': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        char **${varName} = NULL; int ${varName}_n = 0;`);
          } else {
            arr.forEach((s, r) => setup.push(`        char ${varName}_s_${r}[] = ${escapeCString(s)};`));
            setup.push(`        char *${varName}[] = {${arr.map((_, r) => `${varName}_s_${r}`).join(', ')}}; int ${varName}_n = ${arr.length};`);
          }
          callArgs.push(varName, `${varName}_n`);
          break;
        }
        case 'int[][]': {
          const rows = Array.isArray(v) ? v : [];
          if (rows.length === 0) {
            setup.push(`        int **${varName} = NULL; int ${varName}_n = 0; int *${varName}_cols = NULL;`);
          } else {
            rows.forEach((row, r) => {
              const rArr = Array.isArray(row) ? row : [];
              if (rArr.length === 0) setup.push(`        int *${varName}_r_${r} = NULL;`);
              else setup.push(`        int ${varName}_r_${r}[] = {${rArr.map((x) => Math.trunc(Number(x))).join(', ')}};`);
            });
            setup.push(`        int *${varName}[] = {${rows.map((_, r) => `${varName}_r_${r}`).join(', ')}};`);
            setup.push(`        int ${varName}_cols[] = {${rows.map((r) => (Array.isArray(r) ? r.length : 0)).join(', ')}};`);
            setup.push(`        int ${varName}_n = ${rows.length};`);
          }
          callArgs.push(varName, `${varName}_n`, `${varName}_cols`);
          break;
        }
        case 'char[][]': {
          const rows = Array.isArray(v) ? v : [];
          if (rows.length === 0) {
            setup.push(`        char **${varName} = NULL; int ${varName}_n = 0; int *${varName}_cols = NULL;`);
          } else {
            rows.forEach((row, r) => {
              const rArr = Array.isArray(row) ? row : [];
              if (rArr.length === 0) setup.push(`        char *${varName}_r_${r} = NULL;`);
              else setup.push(`        char ${varName}_r_${r}[] = {${rArr.map((x) => escapeCChar(x)).join(', ')}};`);
            });
            setup.push(`        char *${varName}[] = {${rows.map((_, r) => `${varName}_r_${r}`).join(', ')}};`);
            setup.push(`        int ${varName}_cols[] = {${rows.map((r) => (Array.isArray(r) ? r.length : 0)).join(', ')}};`);
            setup.push(`        int ${varName}_n = ${rows.length};`);
          }
          callArgs.push(varName, `${varName}_n`, `${varName}_cols`);
          break;
        }
        case 'ListNode': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        struct ListNode *${varName} = NULL;`);
          } else {
            setup.push(`        int ${varName}_vals[] = {${arr.map((x) => Math.trunc(Number(x))).join(', ')}};`);
            setup.push(`        struct ListNode *${varName} = buildList(${varName}_vals, ${arr.length});`);
          }
          callArgs.push(varName);
          break;
        }
        case 'TreeNode': {
          const arr = Array.isArray(v) ? v : [];
          if (arr.length === 0) {
            setup.push(`        struct TreeNode *${varName} = NULL;`);
          } else {
            setup.push(`        int ${varName}_vals[] = {${arr.map((x) => (x === null || x === undefined ? 0 : Math.trunc(Number(x)))).join(', ')}};`);
            setup.push(`        bool ${varName}_pres[] = {${arr.map((x) => (x === null || x === undefined ? 'false' : 'true')).join(', ')}};`);
            setup.push(`        struct TreeNode *${varName} = buildTree(${varName}_vals, ${varName}_pres, ${arr.length});`);
          }
          callArgs.push(varName);
          break;
        }
      }
    });

    if (mode === 'return' && cReturnNeedsSize(returns)) {
      setup.push(`        int retSize = 0;`);
      callArgs.push('&retSize');
    }

    let invokeBlock = '';
    if (mode === 'return') {
      switch (returns) {
        case 'void':
          invokeBlock = `        ${method}(${callArgs.join(', ')});\n        fprintf(out, "null");`;
          break;
        case 'int':
          invokeBlock = `        int ret = ${method}(${callArgs.join(', ')});\n        fprintf(out, "%d", ret);`;
          break;
        case 'long':
          invokeBlock = `        long long ret = ${method}(${callArgs.join(', ')});\n        fprintf(out, "%lld", ret);`;
          break;
        case 'double':
          invokeBlock = `        double ret = ${method}(${callArgs.join(', ')});\n        fprintf(out, "%.10g", ret);`;
          break;
        case 'boolean':
          invokeBlock = `        bool ret = ${method}(${callArgs.join(', ')});\n        fprintf(out, "%s", ret ? "true" : "false");`;
          break;
        case 'char':
          invokeBlock = `        char ret = ${method}(${callArgs.join(', ')});\n        char sret[2] = {ret, '\\0'}; printJsonStr(out, sret);`;
          break;
        case 'String':
          invokeBlock = `        char *ret = ${method}(${callArgs.join(', ')});\n        if (ret) printJsonStr(out, ret); else fprintf(out, "null");`;
          break;
        case 'int[]':
        case 'List<Integer>':
          invokeBlock = `        int *ret = ${method}(${callArgs.join(', ')});\n        printJsonIntArr(out, ret, retSize);`;
          break;
        case 'long[]':
          invokeBlock = `        long long *ret = ${method}(${callArgs.join(', ')});\n        printJsonLongArr(out, ret, retSize);`;
          break;
        case 'double[]':
          invokeBlock = `        double *ret = ${method}(${callArgs.join(', ')});\n        printJsonDoubleArr(out, ret, retSize);`;
          break;
        case 'boolean[]':
          invokeBlock = `        bool *ret = ${method}(${callArgs.join(', ')});\n        printJsonBoolArr(out, ret, retSize);`;
          break;
        case 'ListNode':
          invokeBlock = `        struct ListNode *ret = ${method}(${callArgs.join(', ')});\n        printJsonList(out, ret);`;
          break;
        case 'TreeNode':
          invokeBlock = `        struct TreeNode *ret = ${method}(${callArgs.join(', ')});\n        printJsonTree(out, ret);`;
          break;
      }
    } else {
      const pIdx = params.findIndex((p) => p.name === output.param);
      const targetVar = `a_${tIdx}_${pIdx}`;
      const pType = params[pIdx]?.type;
      const printVar = (lenExpr) => {
        if (pType === 'int[]' || pType === 'List<Integer>') return `printJsonIntArr(out, ${targetVar}, ${lenExpr});`;
        if (pType === 'char[]') return `printJsonCharArr(out, ${targetVar}, ${lenExpr});`;
        if (pType === 'String') return `printJsonStr(out, ${targetVar});`;
        throw new Error(`C output mode '${mode}' unsupported for '${pType}'`);
      };
      if (mode === 'param') {
        invokeBlock = `        ${method}(${callArgs.join(', ')});\n        ${printVar(`${targetVar}_n`)}`;
      } else if (mode === 'prefix') {
        invokeBlock = `        int k = ${method}(${callArgs.join(', ')});\n        ${printVar('k')}`;
      } else {
        throw new Error(`Unsupported C output mode: ${mode}`);
      }
    }

    return `    {
        struct timespec t0, t1;
        clock_gettime(CLOCK_MONOTONIC, &t0);
${setup.join('\n')}
        fprintf(out, "{\\"id\\":");
        printJsonStr(out, ${escapeCString(tc.id)});
        fprintf(out, ",\\"status\\":\\"OK\\",\\"output\\":");
${invokeBlock}
        clock_gettime(CLOCK_MONOTONIC, &t1);
        double ms = (t1.tv_sec - t0.tv_sec) * 1000.0 + (t1.tv_nsec - t0.tv_nsec) / 1e6;
        fprintf(out, ",\\"timeMs\\":%.2f,\\"stdout\\":\\"\\"}\\n", ms);
        fflush(out);
    }`;
  });

  return `#define _POSIX_C_SOURCE 200809L
#include <limits.h>
#include <math.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

struct ListNode {
    int val;
    struct ListNode *next;
};

struct TreeNode {
    int val;
    struct TreeNode *left;
    struct TreeNode *right;
};

static struct ListNode *buildList(const int *vals, int n) {
    struct ListNode dummy = {0, NULL};
    struct ListNode *cur = &dummy;
    for (int i = 0; i < n; i++) {
        struct ListNode *node = (struct ListNode *)malloc(sizeof(struct ListNode));
        node->val = vals[i];
        node->next = NULL;
        cur->next = node;
        cur = node;
    }
    return dummy.next;
}

static struct TreeNode *buildTree(const int *vals, const bool *pres, int n) {
    if (n <= 0 || !pres[0]) return NULL;
    struct TreeNode **q = (struct TreeNode **)calloc((size_t)n + 2, sizeof(struct TreeNode *));
    struct TreeNode *root = (struct TreeNode *)calloc(1, sizeof(struct TreeNode));
    root->val = vals[0];
    int head = 0, tail = 0;
    q[tail++] = root;
    int i = 1;
    while (head < tail && i < n) {
        struct TreeNode *node = q[head++];
        if (i < n && pres[i]) {
            node->left = (struct TreeNode *)calloc(1, sizeof(struct TreeNode));
            node->left->val = vals[i];
            q[tail++] = node->left;
        }
        i++;
        if (i < n && pres[i]) {
            node->right = (struct TreeNode *)calloc(1, sizeof(struct TreeNode));
            node->right->val = vals[i];
            q[tail++] = node->right;
        }
        i++;
    }
    free(q);
    return root;
}

static void printJsonStr(FILE *out, const char *s) {
    fputc('"', out);
    for (; s && *s; s++) {
        unsigned char c = (unsigned char)*s;
        if (c == '\\\\') fputs("\\\\\\\\", out);
        else if (c == '"') fputs("\\\\\\"", out);
        else if (c == '\\n') fputs("\\\\n", out);
        else if (c == '\\r') fputs("\\\\r", out);
        else if (c == '\\t') fputs("\\\\t", out);
        else if (c < 0x20) fprintf(out, "\\\\u%04x", c);
        else fputc((int)c, out);
    }
    fputc('"', out);
}

static void printJsonIntArr(FILE *out, const int *arr, int n) {
    fputc('[', out);
    for (int i = 0; i < n; i++) {
        if (i) fputc(',', out);
        fprintf(out, "%d", arr[i]);
    }
    fputc(']', out);
}

static void printJsonLongArr(FILE *out, const long long *arr, int n) {
    fputc('[', out);
    for (int i = 0; i < n; i++) {
        if (i) fputc(',', out);
        fprintf(out, "%lld", arr[i]);
    }
    fputc(']', out);
}

static void printJsonDoubleArr(FILE *out, const double *arr, int n) {
    fputc('[', out);
    for (int i = 0; i < n; i++) {
        if (i) fputc(',', out);
        fprintf(out, "%.10g", arr[i]);
    }
    fputc(']', out);
}

static void printJsonBoolArr(FILE *out, const bool *arr, int n) {
    fputc('[', out);
    for (int i = 0; i < n; i++) {
        if (i) fputc(',', out);
        fputs(arr[i] ? "true" : "false", out);
    }
    fputc(']', out);
}

static void printJsonCharArr(FILE *out, const char *arr, int n) {
    fputc('[', out);
    for (int i = 0; i < n; i++) {
        if (i) fputc(',', out);
        char s[2] = {arr[i], '\\0'};
        printJsonStr(out, s);
    }
    fputc(']', out);
}

static void printJsonList(FILE *out, struct ListNode *head) {
    fputc('[', out);
    int count = 0;
    while (head && count < 100000) {
        if (count++) fputc(',', out);
        fprintf(out, "%d", head->val);
        head = head->next;
    }
    fputc(']', out);
}

static void printJsonTree(FILE *out, struct TreeNode *root) {
    if (!root) { fputs("[]", out); return; }
    int cap = 1024;
    struct TreeNode **q = (struct TreeNode **)calloc((size_t)cap, sizeof(struct TreeNode *));
    int *vals = (int *)calloc((size_t)cap, sizeof(int));
    bool *pres = (bool *)calloc((size_t)cap, sizeof(bool));
    int head = 0, tail = 0, len = 0;
    q[tail++] = root;
    while (head < tail && len < 100000) {
        if (tail + 2 >= cap || len + 1 >= cap) {
            cap *= 2;
            q = (struct TreeNode **)realloc(q, (size_t)cap * sizeof(struct TreeNode *));
            vals = (int *)realloc(vals, (size_t)cap * sizeof(int));
            pres = (bool *)realloc(pres, (size_t)cap * sizeof(bool));
        }
        struct TreeNode *n = q[head++];
        if (n) {
            vals[len] = n->val;
            pres[len] = true;
            len++;
            q[tail++] = n->left;
            q[tail++] = n->right;
        } else {
            pres[len] = false;
            len++;
        }
    }
    while (len > 0 && !pres[len - 1]) len--;
    fputc('[', out);
    for (int i = 0; i < len; i++) {
        if (i) fputc(',', out);
        if (pres[i]) fprintf(out, "%d", vals[i]);
        else fputs("null", out);
    }
    fputc(']', out);
    free(q);
    free(vals);
    free(pres);
}

// --- User Code ---
${userCode}

int main(void) {
${resultsPath === '__STDOUT__' ? '    FILE *out = stdout;' : `    FILE *out = fopen(${escapeCString(resultsPath)}, "w");\n    if (!out) return 2;`}
${cases.join('\n')}
${resultsPath === '__STDOUT__' ? '    fflush(out);' : '    fclose(out);'}
    return 0;
}
`;
}

// =============================================================================
// Go Harness Generator
// =============================================================================

function goType(t) {
  switch (t) {
    case 'int': return 'int';
    case 'long': return 'int64';
    case 'double': return 'float64';
    case 'boolean': return 'bool';
    case 'char': return 'byte';
    case 'String': return 'string';
    case 'int[]':
    case 'List<Integer>': return '[]int';
    case 'long[]':
    case 'List<Long>': return '[]int64';
    case 'double[]': return '[]float64';
    case 'boolean[]':
    case 'List<Boolean>': return '[]bool';
    case 'char[]': return '[]byte';
    case 'String[]':
    case 'List<String>': return '[]string';
    case 'int[][]':
    case 'List<List<Integer>>': return '[][]int';
    case 'char[][]': return '[][]byte';
    case 'List<List<String>>': return '[][]string';
    case 'ListNode': return '*ListNode';
    case 'TreeNode': return '*TreeNode';
    case 'void': return '';
    default: return null;
  }
}

function goLiteral(val, type) {
  switch (type) {
    case 'int': return String(Math.trunc(Number(val ?? 0)));
    case 'long': return `int64(${Math.trunc(Number(val ?? 0))})`;
    case 'double': return `float64(${Number(val ?? 0)})`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return `byte(${escapeCChar(val)})`;
    case 'String': return escapeCString(val ?? '');
    case 'int[]':
    case 'List<Integer>':
      return `[]int{${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}}`;
    case 'long[]':
    case 'List<Long>':
      return `[]int64{${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}}`;
    case 'double[]':
      return `[]float64{${(val || []).map((x) => Number(x)).join(', ')}}`;
    case 'boolean[]':
    case 'List<Boolean>':
      return `[]bool{${(val || []).map((x) => (x ? 'true' : 'false')).join(', ')}}`;
    case 'char[]':
      return `[]byte{${(val || []).map((x) => escapeCChar(x)).join(', ')}}`;
    case 'String[]':
    case 'List<String>':
      return `[]string{${(val || []).map((x) => escapeCString(x)).join(', ')}}`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `[][]int{${(val || []).map((r) => `{${(r || []).map((x) => Math.trunc(Number(x))).join(', ')}}`).join(', ')}}`;
    case 'char[][]':
      return `[][]byte{${(val || []).map((r) => `{${(r || []).map((x) => escapeCChar(x)).join(', ')}}`).join(', ')}}`;
    case 'List<List<String>>':
      return `[][]string{${(val || []).map((r) => `{${(r || []).map((x) => escapeCString(x)).join(', ')}}`).join(', ')}}`;
    case 'ListNode':
      return `buildList([]int{${(val || []).map((x) => Math.trunc(Number(x))).join(', ')}})`;
    case 'TreeNode':
      return `buildTree([]any{${(val || []).map((x) => (x === null || x === undefined ? 'nil' : Math.trunc(Number(x)))).join(', ')}})`;
    default:
      throw new Error(`Unsupported Go parameter type: ${type}`);
  }
}

export function generateGoHarness(signature, tests, userCode, resultsPath) {
  const kind = signature?.kind || 'function';
  if (kind !== 'function') {
    throw new Error('Go currently supports function-based problems.');
  }
  const method = signature.method;
  const params = signature.params || [];
  const returns = signature.returns || 'void';
  const output = signature.output || { mode: 'return' };
  const mode = output.mode || 'return';

  for (const p of params) {
    if (goType(p.type) === null) throw new Error(`Unsupported Go parameter type '${p.type}'`);
  }

  const strippedUser = String(userCode)
    .replace(/^\s*package\s+\w+\s*$/gm, '')
    .trim();

  const cases = tests.map((tc) => {
    const inp = tc.input || {};
    const decls = params.map((p, i) => `        a_${i} := ${goLiteral(inp[p.name], p.type)}`).join('\n');
    const args = params.map((_, i) => `a_${i}`).join(', ');
    let serializeExpr = 'nil';
    let callLine = '';
    if (mode === 'return') {
      if (returns === 'void') {
        callLine = `        ${method}(${args})`;
        serializeExpr = 'nil';
      } else {
        callLine = `        ret := ${method}(${args})`;
        if (returns === 'ListNode') serializeExpr = 'listToSlice(ret)';
        else if (returns === 'TreeNode') serializeExpr = 'treeToSlice(ret)';
        else if (returns === 'char') serializeExpr = 'string([]byte{ret})';
        else if (returns === 'char[]') serializeExpr = 'bytesToStrings(ret)';
        else serializeExpr = 'ret';
      }
    } else {
      const pIdx = params.findIndex((p) => p.name === output.param);
      if (mode === 'param') {
        callLine = `        ${method}(${args})`;
        serializeExpr = params[pIdx]?.type === 'char[]' ? `bytesToStrings(a_${pIdx})` : `a_${pIdx}`;
      } else {
        callLine = `        k := ${method}(${args})`;
        serializeExpr = `a_${pIdx}[:k]`;
      }
    }

    return `    func() {
        t0 := time.Now()
        row := map[string]any{"id": ${escapeCString(tc.id)}, "stdout": ""}
        defer func() {
            if r := recover(); r != nil {
                row["status"] = "RUNTIME_ERROR"
                row["error"] = fmt.Sprint(r)
                delete(row, "output")
            }
            row["timeMs"] = float64(time.Since(t0).Microseconds()) / 1000.0
            b, _ := json.Marshal(row)
            f.Write(b)
            f.WriteString("\\n")
        }()
${decls}
${callLine}
        row["status"] = "OK"
        row["output"] = ${serializeExpr}
    }()`;
  });

  return `package main

import (
    "encoding/json"
    "fmt"
    "os"
    "time"
)

type ListNode struct {
    Val  int
    Next *ListNode
}

type TreeNode struct {
    Val   int
    Left  *TreeNode
    Right *TreeNode
}

func buildList(vals []int) *ListNode {
    dummy := &ListNode{}
    cur := dummy
    for _, v := range vals {
        cur.Next = &ListNode{Val: v}
        cur = cur.Next
    }
    return dummy.Next
}

func listToSlice(head *ListNode) []int {
    out := make([]int, 0)
    seen := make(map[*ListNode]bool)
    for head != nil {
        if seen[head] || len(out) > 100000 {
            panic("Cycle detected in ListNode")
        }
        seen[head] = true
        out = append(out, head.Val)
        head = head.Next
    }
    return out
}

func buildTree(vals []any) *TreeNode {
    if len(vals) == 0 || vals[0] == nil {
        return nil
    }
    root := &TreeNode{Val: vals[0].(int)}
    q := []*TreeNode{root}
    i := 1
    for len(q) > 0 && i < len(vals) {
        n := q[0]
        q = q[1:]
        if i < len(vals) && vals[i] != nil {
            n.Left = &TreeNode{Val: vals[i].(int)}
            q = append(q, n.Left)
        }
        i++
        if i < len(vals) && vals[i] != nil {
            n.Right = &TreeNode{Val: vals[i].(int)}
            q = append(q, n.Right)
        }
        i++
    }
    return root
}

func treeToSlice(root *TreeNode) []any {
    if root == nil {
        return []any{}
    }
    out := make([]any, 0)
    q := []*TreeNode{root}
    for len(q) > 0 && len(out) < 100000 {
        n := q[0]
        q = q[1:]
        if n != nil {
            out = append(out, n.Val)
            q = append(q, n.Left, n.Right)
        } else {
            out = append(out, nil)
        }
    }
    for len(out) > 0 && out[len(out)-1] == nil {
        out = out[:len(out)-1]
    }
    return out
}

func bytesToStrings(b []byte) []string {
    out := make([]string, len(b))
    for i, c := range b {
        out[i] = string([]byte{c})
    }
    return out
}

// --- User Code ---
${strippedUser}

func main() {
${resultsPath === '__STDOUT__' ? '    f := os.Stdout' : `    f, err := os.Create(${escapeCString(resultsPath)})\n    if err != nil {\n        os.Exit(2)\n    }\n    defer f.Close()`}
${cases.join('\n')}
}
`;
}
