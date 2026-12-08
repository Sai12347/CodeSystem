/**
 * Parses real problem examples (`question.examples[i].input` and `.output`)
 * into structured 2D matrices, 1D arrays, strings, scalar parameters, and expected outputs
 * so dry-run animations always use the exact data and shape of the actual question.
 */

import { QuestionItem } from '../../data/questionBank';

export interface ParsedExample {
  index: number;
  label: string;
  rawInput: string;
  rawOutput: string;
  matrices: Array<{ name: string; grid: Array<Array<number | string>> }>;
  arrays: Array<{ name: string; values: number[] }>;
  stringArrays: Array<{ name: string; values: string[] }>;
  strings: Array<{ name: string; value: string }>;
  scalars: Record<string, number>;
  primaryArray: number[];
  primaryMatrix: Array<Array<number | string>> | null;
  primaryString: string | null;
  target?: number;
  outputMatrix: Array<Array<number | string>> | null;
  outputArray: number[] | null;
}

function tryJsonParse(raw: string): unknown {
  try {
    return JSON.parse(raw);
  } catch {
    // Handle single-quoted strings like ['a','b']
    try {
      return JSON.parse(raw.replace(/'/g, '"'));
    } catch {
      return undefined;
    }
  }
}

function isMatrix2D(val: unknown): val is Array<Array<number | string>> {
  return (
    Array.isArray(val) &&
    val.length > 0 &&
    Array.isArray(val[0]) &&
    val.every((row) => Array.isArray(row))
  );
}

function isNumberArray(val: unknown): val is number[] {
  return Array.isArray(val) && val.length > 0 && val.every((x) => typeof x === 'number' && !isNaN(x));
}

function isStringArray(val: unknown): val is string[] {
  return Array.isArray(val) && val.length > 0 && val.every((x) => typeof x === 'string');
}

/**
 * Splits top-level comma-separated assignments like:
 *   "nums1 = [1,2,3], m = 3, nums2 = [2,5,6], n = 3"
 * without splitting inside brackets or quotes.
 */
function splitTopLevelAssignments(input: string): Array<{ name: string; valueRaw: string }> {
  const parts: string[] = [];
  let depth = 0;
  let inQuotes: '"' | "'" | null = null;
  let current = '';

  for (let i = 0; i < input.length; i++) {
    const ch = input[i];
    if (inQuotes) {
      current += ch;
      if (ch === inQuotes && input[i - 1] !== '\\') {
        inQuotes = null;
      }
      continue;
    }
    if (ch === '"' || ch === "'") {
      inQuotes = ch;
      current += ch;
    } else if (ch === '[' || ch === '{' || ch === '(') {
      depth++;
      current += ch;
    } else if (ch === ']' || ch === '}' || ch === ')') {
      depth = Math.max(0, depth - 1);
      current += ch;
    } else if (ch === ',' && depth === 0) {
      if (current.trim()) parts.push(current.trim());
      current = '';
    } else {
      current += ch;
    }
  }
  if (current.trim()) parts.push(current.trim());

  const result: Array<{ name: string; valueRaw: string }> = [];
  parts.forEach((part, idx) => {
    const eq = part.indexOf('=');
    if (eq !== -1) {
      const name = part.slice(0, eq).trim();
      const valueRaw = part.slice(eq + 1).trim();
      result.push({ name, valueRaw });
    } else {
      result.push({ name: `arg${idx}`, valueRaw: part.trim() });
    }
  });

  return result;
}

export function parseExampleIO(rawInput: string, rawOutput: string, index: number): ParsedExample {
  const assignments = splitTopLevelAssignments(rawInput || '');
  const matrices: Array<{ name: string; grid: Array<Array<number | string>> }> = [];
  const arrays: Array<{ name: string; values: number[] }> = [];
  const stringArrays: Array<{ name: string; values: string[] }> = [];
  const strings: Array<{ name: string; value: string }> = [];
  const scalars: Record<string, number> = {};

  for (const { name, valueRaw } of assignments) {
    const parsed = tryJsonParse(valueRaw);
    if (isMatrix2D(parsed)) {
      matrices.push({ name, grid: parsed });
    } else if (isNumberArray(parsed)) {
      arrays.push({ name, values: parsed });
    } else if (isStringArray(parsed)) {
      stringArrays.push({ name, values: parsed });
    } else if (typeof parsed === 'string') {
      strings.push({ name, value: parsed });
    } else if (typeof parsed === 'number' && !isNaN(parsed)) {
      scalars[name] = parsed;
    } else {
      // Fallback: check if valueRaw is a plain number
      const asNum = Number(valueRaw);
      if (!isNaN(asNum) && valueRaw !== '') {
        scalars[name] = asNum;
      }
    }
  }

  const parsedOut = tryJsonParse((rawOutput || '').trim());
  const outputMatrix = isMatrix2D(parsedOut) ? parsedOut : null;
  const outputArray = isNumberArray(parsedOut) ? parsedOut : null;

  const target =
    scalars.target ??
    scalars.k ??
    scalars.val ??
    scalars.x ??
    scalars.rowIndex ??
    scalars.numRows;

  const primaryMatrix = matrices[0]?.grid ?? null;
  const primaryArray = arrays[0]?.values ?? [];
  const primaryString = strings[0]?.value ?? null;

  return {
    index,
    label: `Example ${index + 1}`,
    rawInput: rawInput || '',
    rawOutput: rawOutput || '',
    matrices,
    arrays,
    stringArrays,
    strings,
    scalars,
    primaryArray,
    primaryMatrix,
    primaryString,
    target,
    outputMatrix,
    outputArray,
  };
}

export function parseAllExamplesForQuestion(question: QuestionItem): ParsedExample[] {
  if (!question.examples || question.examples.length === 0) {
    return [];
  }
  return question.examples.map((ex, idx) => parseExampleIO(ex.input, ex.output, idx));
}
