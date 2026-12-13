export type ProgrammingLanguage =
  | 'java'
  | 'python'
  | 'cpp'
  | 'c'
  | 'javascript'
  | 'typescript'
  | 'go'
  | 'rust'
  | 'csharp'
  | 'kotlin'
  | 'swift'
  | 'ruby'
  | 'php';

export interface LanguageOption {
  id: ProgrammingLanguage;
  label: string;
  shortLabel: string;
  fileName: string;
}

export const PROGRAMMING_LANGUAGES: readonly LanguageOption[] = [
  { id: 'java', label: 'Java 21', shortLabel: 'Java', fileName: 'Solution.java' },
  { id: 'python', label: 'Python 3', shortLabel: 'Python', fileName: 'solution.py' },
  { id: 'cpp', label: 'C++ 17', shortLabel: 'C++', fileName: 'solution.cpp' },
  { id: 'c', label: 'C 11', shortLabel: 'C', fileName: 'solution.c' },
  { id: 'javascript', label: 'JavaScript', shortLabel: 'JS', fileName: 'solution.js' },
  { id: 'typescript', label: 'TypeScript', shortLabel: 'TS', fileName: 'solution.ts' },
  { id: 'go', label: 'Go', shortLabel: 'Go', fileName: 'solution.go' },
  { id: 'rust', label: 'Rust', shortLabel: 'Rust', fileName: 'solution.rs' },
  { id: 'csharp', label: 'C# (.NET)', shortLabel: 'C#', fileName: 'Solution.cs' },
  { id: 'kotlin', label: 'Kotlin', shortLabel: 'Kotlin', fileName: 'Solution.kt' },
  { id: 'swift', label: 'Swift', shortLabel: 'Swift', fileName: 'solution.swift' },
  { id: 'ruby', label: 'Ruby', shortLabel: 'Ruby', fileName: 'solution.rb' },
  { id: 'php', label: 'PHP', shortLabel: 'PHP', fileName: 'solution.php' },
] as const;

const LANGUAGE_IDS = new Set<string>(PROGRAMMING_LANGUAGES.map((l) => l.id));

export function isProgrammingLanguage(value: unknown): value is ProgrammingLanguage {
  return typeof value === 'string' && LANGUAGE_IDS.has(value);
}

interface ParsedParam {
  type: string;
  name: string;
}

interface ParsedMethod {
  returnType: string;
  name: string;
  params: ParsedParam[];
}

interface ParsedJavaStarter {
  kind: 'solution' | 'design';
  className: string;
  methods: ParsedMethod[];
  ctorParams: ParsedParam[];
}

function splitTopLevelParams(paramList: string): ParsedParam[] {
  const trimmed = paramList.trim();
  if (!trimmed) return [];
  const parts: string[] = [];
  let depth = 0;
  let cur = '';
  for (const ch of trimmed) {
    if (ch === '<') depth++;
    else if (ch === '>') depth = Math.max(0, depth - 1);
    if (ch === ',' && depth === 0) {
      parts.push(cur.trim());
      cur = '';
    } else {
      cur += ch;
    }
  }
  if (cur.trim()) parts.push(cur.trim());

  return parts.map((p, idx) => {
    const cleaned = p.replace(/\bfinal\s+/g, '').trim();
    const match = cleaned.match(/^(.*?)[\s]+([A-Za-z_]\w*)$/);
    if (!match) return { type: 'int', name: `arg${idx}` };
    return { type: match[1].replace(/\s+/g, ''), name: match[2] };
  });
}

function parseJavaStarter(javaCode: string): ParsedJavaStarter | null {
  const src = javaCode || '';
  const classMatch = src.match(/\bclass\s+([A-Za-z_]\w*)/);
  const className = classMatch ? classMatch[1] : 'Solution';

  const methodRegex = /public\s+([A-Za-z0-9_<>\[\],\s]+?)\s+([A-Za-z_]\w*)\s*\(([^)]*)\)\s*\{/g;
  const methods: ParsedMethod[] = [];
  let m: RegExpExecArray | null;
  while ((m = methodRegex.exec(src)) !== null) {
    const returnType = m[1].replace(/\s+/g, '');
    const name = m[2];
    if (name === className || returnType === 'class') continue;
    methods.push({
      returnType,
      name,
      params: splitTopLevelParams(m[3]),
    });
  }

  if (className === 'Solution') {
    return methods.length > 0
      ? { kind: 'solution', className: 'Solution', methods: [methods[0]], ctorParams: [] }
      : null;
  }

  const ctorRegex = new RegExp(`public\\s+${className}\\s*\\(([^)]*)\\)\\s*\\{`);
  const ctorMatch = src.match(ctorRegex);
  return {
    kind: 'design',
    className,
    methods,
    ctorParams: ctorMatch ? splitTopLevelParams(ctorMatch[1]) : [],
  };
}

function javaTypeToCpp(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int': return { type: 'int', defaultVal: '0' };
    case 'long': return { type: 'long long', defaultVal: '0LL' };
    case 'double': return { type: 'double', defaultVal: '0.0' };
    case 'boolean': return { type: 'bool', defaultVal: 'false' };
    case 'char': return { type: 'char', defaultVal: "'a'" };
    case 'String': return { type: 'string', defaultVal: '""' };
    case 'int[]':
    case 'List<Integer>': return { type: 'vector<int>', defaultVal: '{}' };
    case 'long[]':
    case 'List<Long>': return { type: 'vector<long long>', defaultVal: '{}' };
    case 'double[]': return { type: 'vector<double>', defaultVal: '{}' };
    case 'boolean[]':
    case 'List<Boolean>': return { type: 'vector<bool>', defaultVal: '{}' };
    case 'char[]': return { type: 'vector<char>', defaultVal: '{}' };
    case 'String[]':
    case 'List<String>': return { type: 'vector<string>', defaultVal: '{}' };
    case 'int[][]':
    case 'List<List<Integer>>': return { type: 'vector<vector<int>>', defaultVal: '{}' };
    case 'char[][]': return { type: 'vector<vector<char>>', defaultVal: '{}' };
    case 'List<List<String>>': return { type: 'vector<vector<string>>', defaultVal: '{}' };
    case 'ListNode': return { type: 'ListNode*', defaultVal: 'nullptr' };
    case 'ListNode[]': return { type: 'vector<ListNode*>', defaultVal: '{}' };
    case 'TreeNode': return { type: 'TreeNode*', defaultVal: 'nullptr' };
    case 'List<TreeNode>': return { type: 'vector<TreeNode*>', defaultVal: '{}' };
    case 'void': return { type: 'void', defaultVal: '' };
    default: return { type: 'auto', defaultVal: '{}' };
  }
}

function javaTypeToTs(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int':
    case 'long':
    case 'double': return { type: 'number', defaultVal: '0' };
    case 'boolean': return { type: 'boolean', defaultVal: 'false' };
    case 'char':
    case 'String': return { type: 'string', defaultVal: '""' };
    case 'int[]':
    case 'long[]':
    case 'double[]':
    case 'List<Integer>':
    case 'List<Long>': return { type: 'number[]', defaultVal: '[]' };
    case 'boolean[]':
    case 'List<Boolean>': return { type: 'boolean[]', defaultVal: '[]' };
    case 'char[]':
    case 'String[]':
    case 'List<String>': return { type: 'string[]', defaultVal: '[]' };
    case 'int[][]':
    case 'List<List<Integer>>': return { type: 'number[][]', defaultVal: '[]' };
    case 'char[][]':
    case 'List<List<String>>': return { type: 'string[][]', defaultVal: '[]' };
    case 'ListNode': return { type: 'ListNode | null', defaultVal: 'null' };
    case 'ListNode[]': return { type: '(ListNode | null)[]', defaultVal: '[]' };
    case 'TreeNode': return { type: 'TreeNode | null', defaultVal: 'null' };
    case 'List<TreeNode>': return { type: '(TreeNode | null)[]', defaultVal: '[]' };
    case 'void': return { type: 'void', defaultVal: '' };
    default: return { type: 'any', defaultVal: 'null' };
  }
}

function javaTypeToGo(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int': return { type: 'int', defaultVal: '0' };
    case 'long': return { type: 'int64', defaultVal: '0' };
    case 'double': return { type: 'float64', defaultVal: '0' };
    case 'boolean': return { type: 'bool', defaultVal: 'false' };
    case 'char': return { type: 'byte', defaultVal: '0' };
    case 'String': return { type: 'string', defaultVal: '""' };
    case 'int[]':
    case 'List<Integer>': return { type: '[]int', defaultVal: 'nil' };
    case 'long[]':
    case 'List<Long>': return { type: '[]int64', defaultVal: 'nil' };
    case 'double[]': return { type: '[]float64', defaultVal: 'nil' };
    case 'boolean[]':
    case 'List<Boolean>': return { type: '[]bool', defaultVal: 'nil' };
    case 'char[]': return { type: '[]byte', defaultVal: 'nil' };
    case 'String[]':
    case 'List<String>': return { type: '[]string', defaultVal: 'nil' };
    case 'int[][]':
    case 'List<List<Integer>>': return { type: '[][]int', defaultVal: 'nil' };
    case 'char[][]': return { type: '[][]byte', defaultVal: 'nil' };
    case 'List<List<String>>': return { type: '[][]string', defaultVal: 'nil' };
    case 'ListNode': return { type: '*ListNode', defaultVal: 'nil' };
    case 'TreeNode': return { type: '*TreeNode', defaultVal: 'nil' };
    case 'void': return { type: '', defaultVal: '' };
    default: return { type: 'any', defaultVal: 'nil' };
  }
}

function javaParamToC(p: ParsedParam): string {
  switch (p.type) {
    case 'int': return `int ${p.name}`;
    case 'long': return `long long ${p.name}`;
    case 'double': return `double ${p.name}`;
    case 'boolean': return `bool ${p.name}`;
    case 'char': return `char ${p.name}`;
    case 'String': return `char* ${p.name}`;
    case 'int[]':
    case 'List<Integer>': return `int* ${p.name}, int ${p.name}Size`;
    case 'long[]':
    case 'List<Long>': return `long long* ${p.name}, int ${p.name}Size`;
    case 'double[]': return `double* ${p.name}, int ${p.name}Size`;
    case 'boolean[]': return `bool* ${p.name}, int ${p.name}Size`;
    case 'char[]': return `char* ${p.name}, int ${p.name}Size`;
    case 'String[]':
    case 'List<String>': return `char** ${p.name}, int ${p.name}Size`;
    case 'int[][]': return `int** ${p.name}, int ${p.name}Size, int* ${p.name}ColSize`;
    case 'char[][]': return `char** ${p.name}, int ${p.name}Size, int* ${p.name}ColSize`;
    case 'ListNode': return `struct ListNode* ${p.name}`;
    case 'TreeNode': return `struct TreeNode* ${p.name}`;
    default: return `void* ${p.name}`;
  }
}

function javaReturnToC(t: string): { type: string; needsSize: boolean; defaultBody: string } {
  switch (t) {
    case 'void': return { type: 'void', needsSize: false, defaultBody: '    // Write your solution here' };
    case 'int': return { type: 'int', needsSize: false, defaultBody: '    // Write your solution here\n    return 0;' };
    case 'long': return { type: 'long long', needsSize: false, defaultBody: '    // Write your solution here\n    return 0LL;' };
    case 'double': return { type: 'double', needsSize: false, defaultBody: '    // Write your solution here\n    return 0.0;' };
    case 'boolean': return { type: 'bool', needsSize: false, defaultBody: '    // Write your solution here\n    return false;' };
    case 'char': return { type: 'char', needsSize: false, defaultBody: "    // Write your solution here\n    return 'a';" };
    case 'String': return { type: 'char*', needsSize: false, defaultBody: '    // Write your solution here\n    return "";' };
    case 'int[]':
    case 'List<Integer>': return { type: 'int*', needsSize: true, defaultBody: '    *returnSize = 0;\n    return NULL;' };
    case 'long[]': return { type: 'long long*', needsSize: true, defaultBody: '    *returnSize = 0;\n    return NULL;' };
    case 'double[]': return { type: 'double*', needsSize: true, defaultBody: '    *returnSize = 0;\n    return NULL;' };
    case 'boolean[]': return { type: 'bool*', needsSize: true, defaultBody: '    *returnSize = 0;\n    return NULL;' };
    case 'ListNode': return { type: 'struct ListNode*', needsSize: false, defaultBody: '    return NULL;' };
    case 'TreeNode': return { type: 'struct TreeNode*', needsSize: false, defaultBody: '    return NULL;' };
    default: return { type: 'int', needsSize: false, defaultBody: '    return 0;' };
  }
}

function generateJsStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind === 'design') {
    const ctorArgs = parsed.ctorParams.map((p) => p.name).join(', ');
    const methods = parsed.methods
      .map((m) => {
        const args = m.params.map((p) => p.name).join(', ');
        const ret = m.returnType === 'void' ? '' : '\n    return null;';
        return `  ${m.name}(${args}) {\n    // Write your solution here${ret}\n  }`;
      })
      .join('\n\n');
    return `class ${parsed.className} {\n  constructor(${ctorArgs}) {\n    // Initialize data structure\n  }\n\n${methods}\n}`;
  }

  const m = parsed.methods[0];
  const args = m.params.map((p) => p.name).join(', ');
  const ret = m.returnType === 'void' ? '' : `\n    return ${javaTypeToTs(m.returnType).defaultVal};`;
  return `class Solution {\n  ${m.name}(${args}) {\n    // Write your solution here${ret}\n  }\n}`;
}

function generateTsStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind === 'design') {
    const ctorArgs = parsed.ctorParams.map((p) => `${p.name}: ${javaTypeToTs(p.type).type}`).join(', ');
    const methods = parsed.methods
      .map((m) => {
        const args = m.params.map((p) => `${p.name}: ${javaTypeToTs(p.type).type}`).join(', ');
        const rt = javaTypeToTs(m.returnType);
        const ret = m.returnType === 'void' ? '' : `\n    return ${rt.defaultVal};`;
        return `  ${m.name}(${args}): ${rt.type} {\n    // Write your solution here${ret}\n  }`;
      })
      .join('\n\n');
    return `class ${parsed.className} {\n  constructor(${ctorArgs}) {\n    // Initialize data structure\n  }\n\n${methods}\n}`;
  }

  const m = parsed.methods[0];
  const args = m.params.map((p) => `${p.name}: ${javaTypeToTs(p.type).type}`).join(', ');
  const rt = javaTypeToTs(m.returnType);
  const ret = m.returnType === 'void' ? '' : `\n    return ${rt.defaultVal};`;
  return `class Solution {\n  ${m.name}(${args}): ${rt.type} {\n    // Write your solution here${ret}\n  }\n}`;
}

function generateCppStarter(parsed: ParsedJavaStarter): string {
  const formatParam = (p: ParsedParam) => {
    const ct = javaTypeToCpp(p.type).type;
    if (ct.startsWith('vector<') || ct === 'string') return `${ct}& ${p.name}`;
    return `${ct} ${p.name}`;
  };

  if (parsed.kind === 'design') {
    const ctorArgs = parsed.ctorParams.map(formatParam).join(', ');
    const methods = parsed.methods
      .map((m) => {
        const args = m.params.map(formatParam).join(', ');
        const rt = javaTypeToCpp(m.returnType);
        const ret = m.returnType === 'void' ? '' : `\n        return ${rt.defaultVal};`;
        return `    ${rt.type} ${m.name}(${args}) {\n        // Write your solution here${ret}\n    }`;
      })
      .join('\n\n');
    return `class ${parsed.className} {\npublic:\n    ${parsed.className}(${ctorArgs}) {\n        // Initialize data structure\n    }\n\n${methods}\n};`;
  }

  const m = parsed.methods[0];
  const args = m.params.map(formatParam).join(', ');
  const rt = javaTypeToCpp(m.returnType);
  const ret = m.returnType === 'void' ? '' : `\n        return ${rt.defaultVal};`;
  return `class Solution {\npublic:\n    ${rt.type} ${m.name}(${args}) {\n        // Write your solution here${ret}\n    }\n};`;
}

function generateCStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in C++, Java, Python, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const rt = javaReturnToC(m.returnType);
  const paramStrs = m.params.map(javaParamToC);
  if (rt.needsSize) paramStrs.push('int* returnSize');
  return `${rt.type} ${m.name}(${paramStrs.join(', ') || 'void'}) {\n${rt.defaultBody}\n}`;
}

function generateGoStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `${p.name} ${javaTypeToGo(p.type).type}`).join(', ');
  const rt = javaTypeToGo(m.returnType);
  const retDecl = rt.type ? ` ${rt.type}` : '';
  const retStmt = rt.type ? `\n    return ${rt.defaultVal}` : '';
  return `func ${m.name}(${args})${retDecl} {\n    // Write your solution here${retStmt}\n}`;
}

function toSnakeCase(name: string): string {
  return name.replace(/([a-z0-9])([A-Z])/g, '$1_$2').toLowerCase();
}

function toPascalCase(name: string): string {
  return name ? name.charAt(0).toUpperCase() + name.slice(1) : name;
}

function javaTypeToRust(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int': return { type: 'i32', defaultVal: '0' };
    case 'long': return { type: 'i64', defaultVal: '0' };
    case 'double': return { type: 'f64', defaultVal: '0.0' };
    case 'boolean': return { type: 'bool', defaultVal: 'false' };
    case 'char': return { type: 'char', defaultVal: "'a'" };
    case 'String': return { type: 'String', defaultVal: 'String::new()' };
    case 'int[]':
    case 'List<Integer>': return { type: 'Vec<i32>', defaultVal: 'vec![]' };
    case 'long[]':
    case 'List<Long>': return { type: 'Vec<i64>', defaultVal: 'vec![]' };
    case 'double[]': return { type: 'Vec<f64>', defaultVal: 'vec![]' };
    case 'boolean[]':
    case 'List<Boolean>': return { type: 'Vec<bool>', defaultVal: 'vec![]' };
    case 'char[]': return { type: 'Vec<char>', defaultVal: 'vec![]' };
    case 'String[]':
    case 'List<String>': return { type: 'Vec<String>', defaultVal: 'vec![]' };
    case 'int[][]':
    case 'List<List<Integer>>': return { type: 'Vec<Vec<i32>>', defaultVal: 'vec![]' };
    case 'char[][]': return { type: 'Vec<Vec<char>>', defaultVal: 'vec![]' };
    case 'List<List<String>>': return { type: 'Vec<Vec<String>>', defaultVal: 'vec![]' };
    case 'void': return { type: '', defaultVal: '' };
    default: return { type: 'Vec<i32>', defaultVal: 'vec![]' };
  }
}

function javaTypeToCSharp(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int': return { type: 'int', defaultVal: '0' };
    case 'long': return { type: 'long', defaultVal: '0L' };
    case 'double': return { type: 'double', defaultVal: '0.0' };
    case 'boolean': return { type: 'bool', defaultVal: 'false' };
    case 'char': return { type: 'char', defaultVal: "'a'" };
    case 'String': return { type: 'string', defaultVal: '""' };
    case 'int[]': return { type: 'int[]', defaultVal: 'Array.Empty<int>()' };
    case 'List<Integer>': return { type: 'IList<int>', defaultVal: 'new List<int>()' };
    case 'long[]': return { type: 'long[]', defaultVal: 'Array.Empty<long>()' };
    case 'List<Long>': return { type: 'IList<long>', defaultVal: 'new List<long>()' };
    case 'double[]': return { type: 'double[]', defaultVal: 'Array.Empty<double>()' };
    case 'boolean[]': return { type: 'bool[]', defaultVal: 'Array.Empty<bool>()' };
    case 'List<Boolean>': return { type: 'IList<bool>', defaultVal: 'new List<bool>()' };
    case 'char[]': return { type: 'char[]', defaultVal: 'Array.Empty<char>()' };
    case 'String[]': return { type: 'string[]', defaultVal: 'Array.Empty<string>()' };
    case 'List<String>': return { type: 'IList<string>', defaultVal: 'new List<string>()' };
    case 'int[][]': return { type: 'int[][]', defaultVal: 'Array.Empty<int[]>()' };
    case 'List<List<Integer>>': return { type: 'IList<IList<int>>', defaultVal: 'new List<IList<int>>()' };
    case 'char[][]': return { type: 'char[][]', defaultVal: 'Array.Empty<char[]>()' };
    case 'List<List<String>>': return { type: 'IList<IList<string>>', defaultVal: 'new List<IList<string>>()' };
    case 'void': return { type: 'void', defaultVal: '' };
    default: return { type: 'object', defaultVal: 'null!' };
  }
}

function javaTypeToKotlin(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int': return { type: 'Int', defaultVal: '0' };
    case 'long': return { type: 'Long', defaultVal: '0L' };
    case 'double': return { type: 'Double', defaultVal: '0.0' };
    case 'boolean': return { type: 'Boolean', defaultVal: 'false' };
    case 'char': return { type: 'Char', defaultVal: "'a'" };
    case 'String': return { type: 'String', defaultVal: '""' };
    case 'int[]': return { type: 'IntArray', defaultVal: 'intArrayOf()' };
    case 'List<Integer>': return { type: 'List<Int>', defaultVal: 'emptyList()' };
    case 'long[]': return { type: 'LongArray', defaultVal: 'longArrayOf()' };
    case 'List<Long>': return { type: 'List<Long>', defaultVal: 'emptyList()' };
    case 'double[]': return { type: 'DoubleArray', defaultVal: 'doubleArrayOf()' };
    case 'boolean[]': return { type: 'BooleanArray', defaultVal: 'booleanArrayOf()' };
    case 'List<Boolean>': return { type: 'List<Boolean>', defaultVal: 'emptyList()' };
    case 'char[]': return { type: 'CharArray', defaultVal: 'charArrayOf()' };
    case 'String[]': return { type: 'Array<String>', defaultVal: 'emptyArray()' };
    case 'List<String>': return { type: 'List<String>', defaultVal: 'emptyList()' };
    case 'int[][]': return { type: 'Array<IntArray>', defaultVal: 'emptyArray()' };
    case 'List<List<Integer>>': return { type: 'List<List<Int>>', defaultVal: 'emptyList()' };
    case 'char[][]': return { type: 'Array<CharArray>', defaultVal: 'emptyArray()' };
    case 'List<List<String>>': return { type: 'List<List<String>>', defaultVal: 'emptyList()' };
    case 'void': return { type: 'Unit', defaultVal: '' };
    default: return { type: 'Any?', defaultVal: 'null' };
  }
}

function javaTypeToSwift(t: string): { type: string; defaultVal: string } {
  switch (t) {
    case 'int':
    case 'long': return { type: 'Int', defaultVal: '0' };
    case 'double': return { type: 'Double', defaultVal: '0.0' };
    case 'boolean': return { type: 'Bool', defaultVal: 'false' };
    case 'char': return { type: 'Character', defaultVal: '"a"' };
    case 'String': return { type: 'String', defaultVal: '""' };
    case 'int[]':
    case 'List<Integer>':
    case 'long[]':
    case 'List<Long>': return { type: '[Int]', defaultVal: '[]' };
    case 'double[]': return { type: '[Double]', defaultVal: '[]' };
    case 'boolean[]':
    case 'List<Boolean>': return { type: '[Bool]', defaultVal: '[]' };
    case 'char[]': return { type: '[Character]', defaultVal: '[]' };
    case 'String[]':
    case 'List<String>': return { type: '[String]', defaultVal: '[]' };
    case 'int[][]':
    case 'List<List<Integer>>': return { type: '[[Int]]', defaultVal: '[]' };
    case 'char[][]': return { type: '[[Character]]', defaultVal: '[]' };
    case 'List<List<String>>': return { type: '[[String]]', defaultVal: '[]' };
    case 'void': return { type: 'Void', defaultVal: '' };
    default: return { type: 'Any', defaultVal: '0' };
  }
}

function generateRustStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `${toSnakeCase(p.name)}: ${javaTypeToRust(p.type).type}`).join(', ');
  const rt = javaTypeToRust(m.returnType);
  const retDecl = rt.type ? ` -> ${rt.type}` : '';
  const retStmt = rt.type ? `\n        ${rt.defaultVal}` : '';
  return `impl Solution {\n    pub fn ${toSnakeCase(m.name)}(${args})${retDecl} {\n        // Write your solution here${retStmt}\n    }\n}`;
}

function generateCSharpStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `${javaTypeToCSharp(p.type).type} ${p.name}`).join(', ');
  const rt = javaTypeToCSharp(m.returnType);
  const retStmt = rt.type === 'void' ? '' : `\n        return ${rt.defaultVal};`;
  return `public class Solution {\n    public ${rt.type} ${toPascalCase(m.name)}(${args}) {\n        // Write your solution here${retStmt}\n    }\n}`;
}

function generateKotlinStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `${p.name}: ${javaTypeToKotlin(p.type).type}`).join(', ');
  const rt = javaTypeToKotlin(m.returnType);
  const retDecl = rt.type === 'Unit' ? '' : `: ${rt.type}`;
  const retStmt = rt.type === 'Unit' ? '' : `\n        return ${rt.defaultVal}`;
  return `class Solution {\n    fun ${m.name}(${args})${retDecl} {\n        // Write your solution here${retStmt}\n    }\n}`;
}

function generateSwiftStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `_ ${p.name}: ${javaTypeToSwift(p.type).type}`).join(', ');
  const rt = javaTypeToSwift(m.returnType);
  const retDecl = rt.type === 'Void' ? '' : ` -> ${rt.type}`;
  const retStmt = rt.type === 'Void' ? '' : `\n        return ${rt.defaultVal}`;
  return `class Solution {\n    func ${m.name}(${args})${retDecl} {\n        // Write your solution here${retStmt}\n    }\n}`;
}

function generateRubyStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `# Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => toSnakeCase(p.name)).join(', ');
  return `class Solution\n  def ${toSnakeCase(m.name)}(${args})\n    # Write your solution here\n    nil\n  end\nend`;
}

function generatePhpStarter(parsed: ParsedJavaStarter): string {
  if (parsed.kind !== 'solution') {
    return `<?php\n// Class-design problems are best solved in Java, Python, C++, JavaScript, or TypeScript.\n`;
  }
  const m = parsed.methods[0];
  const args = m.params.map((p) => `$${p.name}`).join(', ');
  return `<?php\nclass Solution {\n    function ${m.name}(${args}) {\n        // Write your solution here\n        return null;\n    }\n}`;
}

export function getStarterCodeForLanguage(
  starterCode: { java: string; python: string; [key: string]: string | undefined } | undefined,
  language: ProgrammingLanguage
): string {
  if (!starterCode) return '';
  const explicit = starterCode[language];
  if (typeof explicit === 'string' && explicit.trim().length > 0) {
    return explicit;
  }

  const parsed = parseJavaStarter(starterCode.java || '');
  if (!parsed) {
    return `// Write your ${language.toUpperCase()} solution here\n`;
  }

  switch (language) {
    case 'javascript': return generateJsStarter(parsed);
    case 'typescript': return generateTsStarter(parsed);
    case 'cpp': return generateCppStarter(parsed);
    case 'c': return generateCStarter(parsed);
    case 'go': return generateGoStarter(parsed);
    case 'rust': return generateRustStarter(parsed);
    case 'csharp': return generateCSharpStarter(parsed);
    case 'kotlin': return generateKotlinStarter(parsed);
    case 'swift': return generateSwiftStarter(parsed);
    case 'ruby': return generateRubyStarter(parsed);
    case 'php': return generatePhpStarter(parsed);
    case 'python': return starterCode.python || '';
    default: return starterCode.java || '';
  }
}
