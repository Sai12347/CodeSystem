/**
 * Generates self-contained C++17 and C11 judge driver source files for a problem's
 * signature and test cases, emitting JSONL results matching the Java/Python/JS harnesses.
 */

type Json = any;

function escapeCString(s: string): string {
  return JSON.stringify(String(s));
}

function escapeCChar(ch: string): string {
  const c = String(ch || '\0')[0] || '\0';
  if (c === '\\') return `'\\\\'`;
  if (c === "'") return `'\\''`;
  if (c === '\n') return `'\\n'`;
  if (c === '\r') return `'\\r'`;
  if (c === '\t') return `'\\t'`;
  return `'${c}'`;
}

// ============================================================================
// C++17 Driver Generator
// ============================================================================

const CPP_SUPPORTED_TYPES = new Set([
  'int', 'long', 'double', 'boolean', 'char', 'String', 'void',
  'int[]', 'long[]', 'double[]', 'boolean[]', 'char[]', 'String[]',
  'int[][]', 'char[][]',
  'List<Integer>', 'List<Long>', 'List<Boolean>', 'List<String>',
  'List<List<Integer>>', 'List<List<String>>',
  'ListNode', 'ListNode[]', 'TreeNode', 'List<TreeNode>',
]);

function cppType(javaType: string): string {
  switch (javaType) {
    case 'int': return 'int';
    case 'long': return 'long long';
    case 'double': return 'double';
    case 'boolean': return 'bool';
    case 'char': return 'char';
    case 'String': return 'string';
    case 'void': return 'void';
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
    default: return 'int';
  }
}

function cppLiteral(val: Json, javaType: string): string {
  switch (javaType) {
    case 'int': return `${Math.trunc(Number(val) || 0)}`;
    case 'long': return `${Math.trunc(Number(val) || 0)}LL`;
    case 'double': return `${Number(val) || 0.0}`;
    case 'boolean': return val ? 'true' : 'false';
    case 'char': return escapeCChar(String(val ?? ''));
    case 'String': return `string(${escapeCString(String(val ?? ''))})`;
    case 'int[]':
    case 'List<Integer>':
      return `vector<int>{${(Array.isArray(val) ? val : []).map((x) => Math.trunc(Number(x) || 0)).join(', ')}}`;
    case 'long[]':
    case 'List<Long>':
      return `vector<long long>{${(Array.isArray(val) ? val : []).map((x) => `${Math.trunc(Number(x) || 0)}LL`).join(', ')}}`;
    case 'double[]':
      return `vector<double>{${(Array.isArray(val) ? val : []).map((x) => Number(x) || 0.0).join(', ')}}`;
    case 'boolean[]':
    case 'List<Boolean>':
      return `vector<bool>{${(Array.isArray(val) ? val : []).map((x) => (x ? 'true' : 'false')).join(', ')}}`;
    case 'char[]':
      return `vector<char>{${(Array.isArray(val) ? val : []).map((x) => escapeCChar(String(x))).join(', ')}}`;
    case 'String[]':
    case 'List<String>':
      return `vector<string>{${(Array.isArray(val) ? val : []).map((x) => escapeCString(String(x))).join(', ')}}`;
    case 'int[][]':
    case 'List<List<Integer>>':
      return `vector<vector<int>>{${(Array.isArray(val) ? val : []).map((row) => cppLiteral(row, 'int[]')).join(', ')}}`;
    case 'char[][]':
      return `vector<vector<char>>{${(Array.isArray(val) ? val : []).map((row) => cppLiteral(row, 'char[]')).join(', ')}}`;
    case 'List<List<String>>':
      return `vector<vector<string>>{${(Array.isArray(val) ? val : []).map((row) => cppLiteral(row, 'String[]')).join(', ')}}`;
    case 'ListNode':
      return `__buildList(vector<int>{${(Array.isArray(val) ? val : []).map((x) => Math.trunc(Number(x) || 0)).join(', ')}})`;
    case 'ListNode[]':
      return `vector<ListNode*>{${(Array.isArray(val) ? val : []).map((row) => cppLiteral(row, 'ListNode')).join(', ')}}`;
    case 'TreeNode': {
      const items = (Array.isArray(val) ? val : []).map((x) =>
        x === null || x === undefined ? 'nullopt' : `optional<int>(${Math.trunc(Number(x))})`
      );
      return `__buildTree(vector<optional<int>>{${items.join(', ')}})`;
    }
    default:
      return '0';
  }
}

export function generateCppDriver(
  userCode: string,
  signature: Json,
  tests: Json[],
  resultsPath: string
): { source: string } | { error: string } {
  const kind = signature?.kind || 'function';
  if (kind !== 'function') {
    return { error: `C++ runner supports standard function problems (this problem uses '${kind}' harness; switch to Java, Python, or JavaScript).` };
  }

  const params: Array<{ name: string; type: string }> = signature.params || [];
  const returnType: string = signature.returns || 'void';
  const method: string = signature.method;
  const output = signature.output || { mode: 'return' };
  const mode: string = output.mode || 'return';

  for (const p of params) {
    if (!CPP_SUPPORTED_TYPES.has(p.type)) {
      return { error: `C++ runner does not yet support parameter type '${p.type}'.` };
    }
  }
  if (!CPP_SUPPORTED_TYPES.has(returnType)) {
    return { error: `C++ runner does not yet support return type '${returnType}'.` };
  }

  const testBlocks = tests.map((tc, idx) => {
    const inp = tc.input || {};
    const argDecls = params.map((p, i) => `        ${cppType(p.type)} a${i} = ${cppLiteral(inp[p.name], p.type)};`).join('\n');
    const argNames = params.map((_, i) => `a${i}`).join(', ');

    let callAndSerialize = '';
    if (mode === 'return') {
      if (returnType === 'void') {
        callAndSerialize = `        sol.${method}(${argNames});\n        string outJson = "null";`;
      } else {
        callAndSerialize = `        auto ret = sol.${method}(${argNames});\n        string outJson = __toJson(ret);`;
      }
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === output.param);
      callAndSerialize = `        sol.${method}(${argNames});\n        string outJson = __toJson(a${pIdx});`;
    } else if (mode === 'prefix') {
      const pIdx = params.findIndex((p) => p.name === output.param);
      callAndSerialize =
        `        int k = (int)sol.${method}(${argNames});\n` +
        `        if (k < 0 || k > (int)a${pIdx}.size()) throw runtime_error("Returned length out of range");\n` +
        `        a${pIdx}.resize(k);\n` +
        `        string outJson = __toJson(a${pIdx});`;
    }

    return `    {
        auto __t0 = chrono::steady_clock::now();
        try {
            Solution sol;
${argDecls}
${callAndSerialize}
            double __ms = chrono::duration<double, milli>(chrono::steady_clock::now() - __t0).count();
            __out << "{\\"id\\":" << __jsonStr(${escapeCString(String(tc.id))})
                  << ",\\"status\\":\\"OK\\",\\"output\\":" << outJson
                  << ",\\"timeMs\\":" << __ms << ",\\"stdout\\":\\"\\"}\\n";
        } catch (const exception& e) {
            double __ms = chrono::duration<double, milli>(chrono::steady_clock::now() - __t0).count();
            __out << "{\\"id\\":" << __jsonStr(${escapeCString(String(tc.id))})
                  << ",\\"status\\":\\"RUNTIME_ERROR\\",\\"error\\":" << __jsonStr(e.what())
                  << ",\\"timeMs\\":" << __ms << ",\\"stdout\\":\\"\\"}\\n";
        }
        __out.flush();
    } // test ${idx}`;
  });

  const source = `#include <bits/stdc++.h>
using namespace std;

struct ListNode {
    int val;
    ListNode* next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode* n) : val(x), next(n) {}
};

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode* l, TreeNode* r) : val(x), left(l), right(r) {}
};

${userCode}

static string __jsonStr(const string& s) {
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
        } else out.push_back((char)c);
    }
    out += "\\"";
    return out;
}

static ListNode* __buildList(const vector<int>& vals) {
    ListNode dummy(0);
    ListNode* cur = &dummy;
    for (int v : vals) {
        cur->next = new ListNode(v);
        cur = cur->next;
    }
    return dummy.next;
}

static TreeNode* __buildTree(const vector<optional<int>>& vals) {
    if (vals.empty() || !vals[0].has_value()) return nullptr;
    TreeNode* root = new TreeNode(*vals[0]);
    queue<TreeNode*> q;
    q.push(root);
    size_t i = 1;
    while (!q.empty() && i < vals.size()) {
        TreeNode* cur = q.front();
        q.pop();
        if (i < vals.size() && vals[i].has_value()) {
            cur->left = new TreeNode(*vals[i]);
            q.push(cur->left);
        }
        i++;
        if (i < vals.size() && vals[i].has_value()) {
            cur->right = new TreeNode(*vals[i]);
            q.push(cur->right);
        }
        i++;
    }
    return root;
}

static string __toJson(int v) { return to_string(v); }
static string __toJson(long long v) { return to_string(v); }
static string __toJson(bool v) { return v ? "true" : "false"; }
static string __toJson(char v) { return __jsonStr(string(1, v)); }
static string __toJson(const string& v) { return __jsonStr(v); }
static string __toJson(double v) {
    if (!isfinite(v)) return "null";
    ostringstream oss;
    oss << setprecision(12) << v;
    return oss.str();
}
static string __toJson(ListNode* head) {
    string out = "[";
    unordered_set<ListNode*> seen;
    bool first = true;
    while (head) {
        if (seen.count(head) || seen.size() > 100000) throw runtime_error("Cycle detected in returned ListNode");
        seen.insert(head);
        if (!first) out += ",";
        first = false;
        out += to_string(head->val);
        head = head->next;
    }
    out += "]";
    return out;
}
static string __toJson(TreeNode* root) {
    if (!root) return "[]";
    vector<optional<int>> vals;
    queue<TreeNode*> q;
    q.push(root);
    while (!q.empty() && vals.size() < 100000) {
        TreeNode* cur = q.front();
        q.pop();
        if (cur) {
            vals.push_back(cur->val);
            q.push(cur->left);
            q.push(cur->right);
        } else {
            vals.push_back(nullopt);
        }
    }
    while (!vals.empty() && !vals.back().has_value()) vals.pop_back();
    string out = "[";
    for (size_t i = 0; i < vals.size(); i++) {
        if (i > 0) out += ",";
        out += vals[i].has_value() ? to_string(*vals[i]) : "null";
    }
    out += "]";
    return out;
}
static string __toJson(const vector<bool>& v) {
    string out = "[";
    for (size_t i = 0; i < v.size(); i++) {
        if (i > 0) out += ",";
        out += v[i] ? "true" : "false";
    }
    out += "]";
    return out;
}
template <typename T>
static string __toJson(const vector<T>& v) {
    string out = "[";
    for (size_t i = 0; i < v.size(); i++) {
        if (i > 0) out += ",";
        out += __toJson(v[i]);
    }
    out += "]";
    return out;
}

int main() {
    ofstream __out(${escapeCString(resultsPath)});
${testBlocks.join('\n')}
    return 0;
}
`;

  return { source };
}

// ============================================================================
// C11 Driver Generator
// ============================================================================

const C_PARAM_TYPES = new Set(['int', 'long', 'double', 'boolean', 'char', 'String', 'int[]', 'char[]', 'double[]']);
const C_RETURN_TYPES = new Set(['int', 'long', 'double', 'boolean', 'char', 'String', 'void', 'int[]', 'List<Integer>']);

export function generateCDriver(
  userCode: string,
  signature: Json,
  tests: Json[],
  resultsPath: string
): { source: string } | { error: string } {
  const kind = signature?.kind || 'function';
  if (kind !== 'function') {
    return { error: `C runner supports standard function problems (this problem uses '${kind}' harness; switch to Java, Python, JavaScript, or C++).` };
  }

  const params: Array<{ name: string; type: string }> = signature.params || [];
  const returnType: string = signature.returns || 'void';
  const method: string = signature.method;
  const output = signature.output || { mode: 'return' };
  const mode: string = output.mode || 'return';

  for (const p of params) {
    if (!C_PARAM_TYPES.has(p.type)) {
      return { error: `C runner does not yet support parameter type '${p.type}'. Switch to C++, Java, Python, or JavaScript for this problem.` };
    }
  }
  if (!C_RETURN_TYPES.has(returnType)) {
    return { error: `C runner does not yet support return type '${returnType}'. Switch to C++, Java, Python, or JavaScript for this problem.` };
  }

  const returnsIntArray = returnType === 'int[]' || returnType === 'List<Integer>';

  const testBlocks = tests.map((tc, idx) => {
    const inp = tc.input || {};
    const decls: string[] = [];
    const callArgs: string[] = [];

    params.forEach((p, i) => {
      const v = inp[p.name];
      if (p.type === 'int') {
        decls.push(`        int a${i} = ${Math.trunc(Number(v) || 0)};`);
        callArgs.push(`a${i}`);
      } else if (p.type === 'long') {
        decls.push(`        long long a${i} = ${Math.trunc(Number(v) || 0)}LL;`);
        callArgs.push(`a${i}`);
      } else if (p.type === 'double') {
        decls.push(`        double a${i} = ${Number(v) || 0.0};`);
        callArgs.push(`a${i}`);
      } else if (p.type === 'boolean') {
        decls.push(`        bool a${i} = ${v ? 'true' : 'false'};`);
        callArgs.push(`a${i}`);
      } else if (p.type === 'char') {
        decls.push(`        char a${i} = ${escapeCChar(String(v ?? ''))};`);
        callArgs.push(`a${i}`);
      } else if (p.type === 'String') {
        decls.push(`        char a${i}_buf[] = ${escapeCString(String(v ?? ''))};`);
        callArgs.push(`a${i}_buf`);
      } else if (p.type === 'int[]') {
        const arr = Array.isArray(v) ? v : [];
        const init = arr.length > 0 ? arr.map((x) => Math.trunc(Number(x) || 0)).join(', ') : '0';
        decls.push(`        int a${i}[] = {${init}}; int a${i}_sz = ${arr.length};`);
        callArgs.push(`a${i}`, `a${i}_sz`);
      } else if (p.type === 'double[]') {
        const arr = Array.isArray(v) ? v : [];
        const init = arr.length > 0 ? arr.map((x) => Number(x) || 0.0).join(', ') : '0.0';
        decls.push(`        double a${i}[] = {${init}}; int a${i}_sz = ${arr.length};`);
        callArgs.push(`a${i}`, `a${i}_sz`);
      } else if (p.type === 'char[]') {
        const arr = Array.isArray(v) ? v : [];
        const init = arr.length > 0 ? arr.map((x) => escapeCChar(String(x))).join(', ') : "'\\0'";
        decls.push(`        char a${i}[] = {${init}}; int a${i}_sz = ${arr.length};`);
        callArgs.push(`a${i}`, `a${i}_sz`);
      }
    });

    if (mode === 'return' && returnsIntArray) {
      decls.push(`        int __retSize = 0;`);
      callArgs.push(`&__retSize`);
    }

    let invokeAndPrint = '';
    if (mode === 'return') {
      if (returnType === 'int') {
        invokeAndPrint = `        int __ret = ${method}(${callArgs.join(', ')});\n        fprintf(__out, "%d", __ret);`;
      } else if (returnType === 'long') {
        invokeAndPrint = `        long long __ret = ${method}(${callArgs.join(', ')});\n        fprintf(__out, "%lld", __ret);`;
      } else if (returnType === 'double') {
        invokeAndPrint = `        double __ret = ${method}(${callArgs.join(', ')});\n        fprintf(__out, "%.10g", __ret);`;
      } else if (returnType === 'boolean') {
        invokeAndPrint = `        bool __ret = ${method}(${callArgs.join(', ')});\n        fprintf(__out, "%s", __ret ? "true" : "false");`;
      } else if (returnType === 'char') {
        invokeAndPrint = `        char __ret = ${method}(${callArgs.join(', ')});\n        char __tmp[2] = {__ret, '\\0'}; __printJsonStr(__out, __tmp);`;
      } else if (returnType === 'String') {
        invokeAndPrint = `        char* __ret = ${method}(${callArgs.join(', ')});\n        __printJsonStr(__out, __ret ? __ret : "");`;
      } else if (returnsIntArray) {
        invokeAndPrint = `        int* __ret = ${method}(${callArgs.join(', ')});\n        __printIntArr(__out, __ret, __retSize);`;
      } else {
        invokeAndPrint = `        ${method}(${callArgs.join(', ')});\n        fprintf(__out, "null");`;
      }
    } else if (mode === 'param') {
      const pIdx = params.findIndex((p) => p.name === output.param);
      const pType = params[pIdx]?.type;
      const printStmt =
        pType === 'char[]'
          ? `__printCharArr(__out, a${pIdx}, a${pIdx}_sz);`
          : pType === 'int[]'
            ? `__printIntArr(__out, a${pIdx}, a${pIdx}_sz);`
            : `fprintf(__out, "null");`;
      invokeAndPrint = `        ${method}(${callArgs.join(', ')});\n        ${printStmt}`;
    } else if (mode === 'prefix') {
      const pIdx = params.findIndex((p) => p.name === output.param);
      invokeAndPrint = `        int __k = ${method}(${callArgs.join(', ')});\n        __printIntArr(__out, a${pIdx}, __k < 0 ? 0 : (__k > a${pIdx}_sz ? a${pIdx}_sz : __k));`;
    }

    return `    {
${decls.join('\n')}
        clock_t __t0 = clock();
        fprintf(__out, "{\\"id\\":");
        __printJsonStr(__out, ${escapeCString(String(tc.id))});
        fprintf(__out, ",\\"status\\":\\"OK\\",\\"output\\":");
${invokeAndPrint}
        double __ms = (double)(clock() - __t0) * 1000.0 / CLOCKS_PER_SEC;
        fprintf(__out, ",\\"timeMs\\":%.2f,\\"stdout\\":\\"\\"}\\n", __ms);
        fflush(__out);
    } /* test ${idx} */`;
  });

  const source = `#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>
#include <limits.h>
#include <math.h>
#include <time.h>

${userCode}

static void __printJsonStr(FILE* f, const char* s) {
    fputc('"', f);
    for (const unsigned char* p = (const unsigned char*)s; *p; p++) {
        if (*p == '\\\\') fputs("\\\\\\\\", f);
        else if (*p == '"') fputs("\\\\\\"", f);
        else if (*p == '\\n') fputs("\\\\n", f);
        else if (*p == '\\r') fputs("\\\\r", f);
        else if (*p == '\\t') fputs("\\\\t", f);
        else if (*p < 0x20) fprintf(f, "\\\\u%04x", *p);
        else fputc(*p, f);
    }
    fputc('"', f);
}

static void __printIntArr(FILE* f, const int* arr, int sz) {
    fputc('[', f);
    if (arr) {
        for (int i = 0; i < sz; i++) {
            if (i > 0) fputc(',', f);
            fprintf(f, "%d", arr[i]);
        }
    }
    fputc(']', f);
}

static void __printCharArr(FILE* f, const char* arr, int sz) {
    fputc('[', f);
    if (arr) {
        for (int i = 0; i < sz; i++) {
            if (i > 0) fputc(',', f);
            char tmp[2] = {arr[i], '\\0'};
            __printJsonStr(f, tmp);
        }
    }
    fputc(']', f);
}

int main(void) {
    FILE* __out = fopen(${escapeCString(resultsPath)}, "w");
    if (!__out) return 1;
${testBlocks.join('\n')}
    fclose(__out);
    return 0;
}
`;

  return { source };
}
