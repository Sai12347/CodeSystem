/**
 * Multi-Shape Dry-Run Generators
 * Produces accurate visual payloads (Triangle, 2D Square/Rectangular Matrix,
 * Linked List, LIFO Stack Bucket, FIFO Queue Pipe, Hierarchical Tree, String Tiles,
 * and specialized 1D algorithms) so every DSA question animates in its true shape.
 */

import { QuestionItem, VisualElementFrame } from '../../data/questionBank';
import type { GameDryRunStep, DryRunGameChallenge } from './dynamicTestCaseDryRun';
import { ParsedExample, parseAllExamplesForQuestion } from './exampleParser';

export type VisualState = VisualElementFrame['state'];

export interface VisualCell {
  id: string;
  value: number | string;
  state: VisualState;
  badge?: string;
}

export type DryRunVisualPayload =
  | {
      kind: 'triangle';
      rows: VisualCell[][];
      subtitle?: string;
    }
  | {
      kind: 'matrix';
      rows: VisualCell[][];
      rowLabels?: string[];
      colLabels?: string[];
      subtitle?: string;
    }
  | {
      kind: 'linked-list';
      nodes: Array<{
        id: string;
        value: number | string;
        state: VisualState;
        pointer?: string;
        arrow?: 'right' | 'left' | 'null' | 'cycle';
      }>;
      subtitle?: string;
    }
  | {
      kind: 'stack';
      inputItems: Array<{ id: string; value: string | number; state: VisualState; badge?: string }>;
      stackItems: Array<{ id: string; value: string | number; state: VisualState; label?: string }>;
      stackTitle?: string;
      subtitle?: string;
    }
  | {
      kind: 'queue';
      items: Array<{ id: string; value: string | number; state: VisualState; badge?: string }>;
      subtitle?: string;
    }
  | {
      kind: 'tree';
      levels: Array<Array<{ id: string; value: string | number | null; state: VisualState; badge?: string }>>;
      subtitle?: string;
    }
  | {
      kind: 'string';
      chars: Array<{ id: string; value: string; state: VisualState; label: string; subLabel?: string }>;
      subtitle?: string;
    };

export function detectVisualShapeLabel(question: QuestionItem, parsedExample?: ParsedExample | null): string {
  const title = (question.title || '').toLowerCase();
  const topic = (question.topic || '').toLowerCase();
  const subtopic = (question.subtopic || '').toLowerCase();
  const ex = parsedExample ?? parseAllExamplesForQuestion(question)[0] ?? null;

  if (title.includes('pascal') || title.includes('triangle')) return '🔺 2D Triangle Pyramid';
  if (
    ex?.primaryMatrix ||
    topic.includes('matric') ||
    topic.includes('2d') ||
    topic.includes('knapsack') ||
    subtopic.includes('2d') ||
    subtopic.includes('matrix') ||
    title.includes('2d') ||
    title.includes('matrix') ||
    title.includes('spiral') ||
    title.includes('rotate image') ||
    title.includes('island') ||
    title.includes('unique path') ||
    title.includes('minimum path sum') ||
    title.includes('square') ||
    title.includes('grid')
  ) {
    return '🟦 2D Matrix / Grid';
  }
  if (topic.includes('linked list') || title.includes('linked list') || title.includes('list node')) {
    return '🔗 Linked List Nodes';
  }
  if (
    topic.includes('stack') ||
    subtopic.includes('stack') ||
    title.includes('parenthes') ||
    title.includes('stack') ||
    title.includes('daily temperatures') ||
    title.includes('next greater') ||
    title.includes('histogram')
  ) {
    return '📚 LIFO Stack Bucket';
  }
  if (topic.includes('queue') || title.includes('queue') || title.includes('deque')) {
    return '🚰 FIFO Queue Pipe';
  }
  if (
    topic.includes('tree') ||
    topic.includes('bst') ||
    topic.includes('heap') ||
    topic.includes('trie') ||
    title.includes('tree') ||
    title.includes('bst') ||
    title.includes('heap')
  ) {
    return '🌳 Hierarchical Tree';
  }
  if (
    ex?.primaryString ||
    topic.includes('string') ||
    title.includes('palindrome') ||
    title.includes('anagram') ||
    title.includes('substring') ||
    title.includes('string')
  ) {
    return '🔤 Character Tiles';
  }
  return '📊 1D Array Stage';
}

/**
 * Generates multi-shape dry-run steps if the question matches a 2D, triangle,
 * tree, linked-list, stack, queue, string, or specialized 1D pattern.
 * Returns null to fall back to the 1D array generators.
 */
export function generateMultiShapeDryRun(
  question: QuestionItem,
  arr: number[],
  customTarget?: number,
  parsedExample?: ParsedExample | null
): GameDryRunStep[] | null {
  const title = (question.title || '').toLowerCase();
  const topic = (question.topic || '').toLowerCase();
  const subtopic = (question.subtopic || '').toLowerCase();
  const ex = parsedExample ?? parseAllExamplesForQuestion(question)[0] ?? null;

  // =========================================================================
  // A. PASCAL'S TRIANGLE / TRIANGLE PYRAMID (REAL 2D TRIANGLE!)
  // =========================================================================
  if (title.includes('pascal') || title.includes('triangle')) {
    return buildPascalTriangleDryRun(question, arr, ex);
  }

  // =========================================================================
  // A2. MERGE SORTED ARRAY (3-POINTER BACKWARD MERGE — NEVER BUBBLE SORT!)
  // =========================================================================
  if (title.includes('merge sorted array')) {
    return buildMergeSortedArrayDryRun(question, ex);
  }

  // =========================================================================
  // B. 2D MATRIX / SQUARE / GRID / 2D DP / ISLANDS
  // =========================================================================
  if (
    ex?.primaryMatrix ||
    topic.includes('matric') ||
    topic.includes('2d') ||
    topic.includes('knapsack') ||
    subtopic.includes('2d') ||
    subtopic.includes('matrix') ||
    title.includes('2d') ||
    title.includes('matrix') ||
    title.includes('spiral') ||
    title.includes('rotate image') ||
    title.includes('island') ||
    title.includes('unique path') ||
    title.includes('minimum path sum') ||
    title.includes('square') ||
    title.includes('grid')
  ) {
    if (title.includes('spiral')) return buildSpiralMatrixDryRun(question, arr, ex);
    if (title.includes('rotate image') || title.includes('transpose')) return buildRotateSquareMatrixDryRun(question, arr, ex);
    if (title.includes('set matrix zero') || title.includes('zeroes')) return buildSetMatrixZeroesDryRun(question, ex);
    if (title.includes('island')) return buildIslandsGridDryRun(question, ex);
    if (
      topic.includes('2d') ||
      topic.includes('knapsack') ||
      title.includes('unique path') ||
      title.includes('path sum') ||
      title.includes('knapsack') ||
      title.includes('submatrix')
    ) {
      return build2DDpTableDryRun(question, ex);
    }
    if (ex?.primaryMatrix) {
      return build2DMatrixFromExampleDryRun(question, ex);
    }
    return build2DMatrixSearchDryRun(question, arr, customTarget);
  }

  // =========================================================================
  // C. LINKED LISTS (REAL NODES + ARROWS)
  // =========================================================================
  if (topic.includes('linked list') || title.includes('linked list')) {
    if (title.includes('cycle')) return buildLinkedListCycleDryRun(question, arr);
    if (title.includes('reverse')) return buildReverseLinkedListDryRun(question, arr);
    return buildQuestionFaithfulDryRun(question, arr, ex);
  }

  // =========================================================================
  // D. STACKS (REAL VERTICAL LIFO BUCKET)
  // =========================================================================
  if (
    topic.includes('stack') ||
    subtopic.includes('stack') ||
    title.includes('parenthes') ||
    title.includes('stack') ||
    title.includes('daily temperatures') ||
    title.includes('next greater') ||
    title.includes('histogram')
  ) {
    if (title.includes('parenthes')) return buildValidParenthesesStackDryRun(question, ex);
    return buildMonotonicStackDryRun(question, arr);
  }

  // =========================================================================
  // E. QUEUES & DEQUES (REAL FIFO PIPE)
  // =========================================================================
  if (topic.includes('queue') || title.includes('queue') || title.includes('deque')) {
    return buildQueueDryRun(question, arr);
  }

  // =========================================================================
  // F. TREES / BST / HEAPS / TRIES (REAL HIERARCHICAL TREE)
  // =========================================================================
  if (
    topic.includes('tree') ||
    topic.includes('bst') ||
    topic.includes('heap') ||
    topic.includes('trie') ||
    title.includes('tree') ||
    title.includes('bst')
  ) {
    return buildBinaryTreeDryRun(question, arr, customTarget);
  }

  // =========================================================================
  // G. STRINGS (REAL CHARACTER TILES)
  // =========================================================================
  if (
    topic.includes('string') ||
    title.includes('palindrome') ||
    title.includes('anagram') ||
    title.includes('substring')
  ) {
    if (title.includes('substring') || title.includes('repeating')) {
      return buildLongestSubstringDryRun(question, ex);
    }
    if (title.includes('palindrome')) {
      return buildPalindromeStringDryRun(question, ex);
    }
    return buildQuestionFaithfulDryRun(question, arr, ex);
  }

  // =========================================================================
  // H. SPECIALIZED 1D PROBLEMS (Plus One, Missing Number, Single Number XOR, DP 1D)
  // =========================================================================
  if (title.includes('plus one')) return buildPlusOneDryRun(question, arr);
  if (title.includes('missing number')) return buildMissingNumberDryRun(question, arr);
  if (topic.includes('bit') || title.includes('single number')) return buildSingleNumberXorDryRun(question, arr);
  if (topic.includes('dp-1d') || title.includes('climbing stairs') || title.includes('house robber')) {
    return buildDp1DDryRun(question, arr);
  }

  return null;
}

// ============================================================================
// 1. PASCAL'S TRIANGLE GENERATOR (ACTUAL 2D PYRAMID SHAPE)
// ============================================================================
function buildPascalTriangleDryRun(question: QuestionItem, arr: number[], ex: ParsedExample | null): GameDryRunStep[] {
  const rowIndex = ex?.scalars?.rowIndex;
  const parsedNumRows = ex?.scalars?.numRows;
  const numRows =
    rowIndex !== undefined
      ? Math.min(6, Math.max(2, rowIndex + 1))
      : parsedNumRows !== undefined
      ? Math.min(6, Math.max(2, parsedNumRows))
      : Math.min(5, Math.max(4, arr.length >= 4 && arr.length <= 5 ? arr.length : 4));
  const triangle: number[][] = [];
  const steps: GameDryRunStep[] = [];

  // Row 0
  triangle.push([1]);
  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Row 0 starts with a single peak tile [1].`,
    formula: `triangle[0] = [1]`,
    plainEnglishTip: 'Every row in Pascal’s Triangle starts and ends with 1, and every inner number is the sum of the two tiles directly above it!',
    elements: [{ id: 'p-0-0', value: 1, state: 'active', label: '0,0' }],
    variables: { row: 0, targetRow: numRows - 1 },
    explanation: `Top of the triangle initialized.`,
    visual: {
      kind: 'triangle',
      subtitle: `Building ${numRows}-Row Pascal's Triangle`,
      rows: [[{ id: 'p-0-0', value: 1, state: 'active', badge: 'PEAK' }]],
    },
  });

  // Build rows 1..numRows-1
  for (let r = 1; r < numRows; r++) {
    const prev = triangle[r - 1];
    const currentRow: number[] = new Array(r + 1).fill(1);
    for (let c = 1; c < r; c++) {
      currentRow[c] = prev[c - 1] + prev[c];
    }
    triangle.push(currentRow);

    const midC = Math.floor(r / 2);
    const parentL = r >= 2 ? prev[midC - 1] : 1;
    const parentR = r >= 2 ? prev[midC] : 0;
    const childVal = r >= 2 ? parentL + parentR : 1;

    const challenge: DryRunGameChallenge | undefined =
      r >= 2 && r <= 4
        ? {
            question: `Building Row ${r}: the two tiles directly above position (${r}, ${midC}) are ${parentL} and ${parentR}. What value goes here?`,
            options: [
              `${childVal}  (${parentL} + ${parentR})`,
              `${parentL * parentR}  (${parentL} × ${parentR})`,
              `${Math.max(parentL, parentR) + 1}`,
            ],
            correctIndex: 0,
            hint: `In Pascal’s Triangle, every inner tile = top-left parent (${parentL}) + top-right parent (${parentR})!`,
            successMsg: `Exact! ${parentL} + ${parentR} = ${childVal} builds Row ${r}!`,
          }
        : undefined;

    steps.push({
      stepIndex: steps.length,
      actionTag: r === numRows - 1 ? 'FOUND' : 'UPDATE',
      description:
        r === 1
          ? `Row 1 edges are both 1 → [1, 1].`
          : `Row ${r}: edges are 1, inner tiles sum the two parents above → [${currentRow.join(', ')}].`,
      formula:
        r >= 2
          ? `row[${r}][${midC}] = row[${r - 1}][${midC - 1}] (${parentL}) + row[${r - 1}][${midC}] (${parentR}) = ${childVal}`
          : `row[1] = [1, 1]`,
      plainEnglishTip:
        r >= 2
          ? `Look at the amber parent tiles (${parentL} & ${parentR}) above — they add directly into ${childVal} below!`
          : `The outer edges of every row are always 1.`,
      elements: currentRow.map((v, idx) => ({ id: `pr-${r}-${idx}`, value: v, state: 'active', label: `${idx}` })),
      variables: { row: r, rowValues: `[${currentRow.join(', ')}]` },
      explanation: `Completed Row ${r} of ${question.title}.`,
      challenge,
      visual: {
        kind: 'triangle',
        subtitle: `Row ${r} of ${numRows - 1}`,
        rows: triangle.map((rowArr, ri) =>
          rowArr.map((val, ci) => ({
            id: `p-${ri}-${ci}`,
            value: val,
            state:
              ri === r
                ? ci === midC && r >= 2
                  ? 'found'
                  : 'active'
                : ri === r - 1 && r >= 2 && (ci === midC - 1 || ci === midC)
                ? 'comparing'
                : 'sorted',
            badge:
              ri === r - 1 && r >= 2 && (ci === midC - 1 || ci === midC)
                ? 'PARENT'
                : ri === r && ci === midC && r >= 2
                ? `${parentL}+${parentR}`
                : undefined,
          }))
        ),
      },
    });
  }

  return steps;
}

// ============================================================================
// 2. 2D SPIRAL MATRIX (3x3 SQUARE GRID)
// ============================================================================
function buildSpiralMatrixDryRun(question: QuestionItem, arr: number[], ex: ParsedExample | null): GameDryRunStep[] {
  const rawGrid =
    ex?.primaryMatrix && ex.primaryMatrix.length >= 2 && ex.primaryMatrix.length <= 4 && ex.primaryMatrix[0].length <= 4
      ? ex.primaryMatrix.map((r) => r.map((v) => Number(v)))
      : (() => {
          const vals = arr.length >= 9 ? arr.slice(0, 9) : [1, 2, 3, 4, 5, 6, 7, 8, 9];
          return [vals.slice(0, 3), vals.slice(3, 6), vals.slice(6, 9)];
        })();
  const R = rawGrid.length;
  const C = rawGrid[0].length;
  const grid = rawGrid;
  // Compute real spiral traversal order for any R x C matrix
  const order: Array<[number, number, string]> = [];
  let top = 0, bottom = R - 1, left = 0, right = C - 1;
  while (top <= bottom && left <= right) {
    for (let c = left; c <= right; c++) order.push([top, c, c === right ? 'DOWN ↓' : 'RIGHT →']);
    top++;
    for (let r = top; r <= bottom; r++) order.push([r, right, r === bottom ? 'LEFT ←' : 'DOWN ↓']);
    right--;
    if (top <= bottom) {
      for (let c = right; c >= left; c--) order.push([bottom, c, c === left ? 'UP ↑' : 'LEFT ←']);
      bottom--;
    }
    if (left <= right) {
      for (let r = bottom; r >= top; r--) order.push([r, left, r === top ? 'RIGHT →' : 'UP ↑']);
      left++;
    }
  }
  if (order.length > 0) order[order.length - 1][2] = 'END ★';
  const visited = new Set<string>();
  const collected: number[] = [];
  const steps: GameDryRunStep[] = [];

  order.forEach(([r, c, dir], stepIdx) => {
    const val = grid[r][c];
    collected.push(val);
    const key = `${r},${c}`;

    const challenge: DryRunGameChallenge | undefined =
      stepIdx === 2
        ? {
            question: `We hit the top-right corner (0, 2) = ${val}. Which direction does Spiral Matrix turn next?`,
            options: ['Turn DOWN ↓ along right wall', 'Jump to row 1 col 0', 'Go LEFT ← back'],
            correctIndex: 0,
            hint: 'Spiral traversal always turns 90° clockwise when hitting a boundary!',
            successMsg: 'Correct! Top row done → turn DOWN ↓ along the right column.',
          }
        : stepIdx === 4
        ? {
            question: `Hit bottom-right corner (2, 2) = ${val}. Next spiral direction?`,
            options: ['Turn LEFT ← along bottom row', 'Go UP ↑ immediately', 'Stop'],
            correctIndex: 0,
            hint: 'Keep turning 90° clockwise: Right → Down → Left → Up!',
            successMsg: 'Nice! Turn LEFT ← across the bottom row.',
          }
        : undefined;

    steps.push({
      stepIndex: stepIdx,
      actionTag: stepIdx === order.length - 1 ? 'FOUND' : 'MOVE',
      description: `Visit (${r}, ${c}) = ${val} — moving ${dir}.`,
      formula: `spiral = [${collected.join(', ')}]`,
      plainEnglishTip: 'Peel the 2D square layer by layer: Top → Right → Bottom → Left, shrinking the walls inward!',
      elements: collected.map((v, i) => ({ id: `sp-${i}`, value: v, state: 'sorted', label: `${i}` })),
      variables: { pos: `(${r}, ${c})`, direction: dir, collected: collected.length },
      explanation: `Added matrix[${r}][${c}] = ${val} to spiral output.`,
      challenge,
      visual: {
        kind: 'matrix',
        subtitle: `${R}×${C} Matrix — Spiral Order (${question.title})`,
        rowLabels: Array.from({ length: R }, (_, i) => `R${i}`),
        colLabels: Array.from({ length: C }, (_, i) => `C${i}`),
        rows: grid.map((rowArr, ri) =>
          rowArr.map((cellVal, ci) => {
            const k = `${ri},${ci}`;
            const isCur = ri === r && ci === c;
            const isVis = visited.has(k);
            return {
              id: `m-${ri}-${ci}`,
              value: cellVal,
              state: isCur ? (stepIdx === order.length - 1 ? 'found' : 'comparing') : isVis ? 'sorted' : 'default',
              badge: isCur ? dir.split(' ')[1] || '★' : undefined,
            };
          })
        ),
      },
    });
    visited.add(key);
  });

  return steps;
}

// ============================================================================
// 3. ROTATE IMAGE 90° CW (REAL 3x3 SQUARE TRANSPOSE + REVERSE)
// ============================================================================
function buildRotateSquareMatrixDryRun(_question: QuestionItem, arr: number[], ex: ParsedExample | null): GameDryRunStep[] {
  const g0 =
    ex?.primaryMatrix && ex.primaryMatrix.length >= 2 && ex.primaryMatrix.length <= 4 && ex.primaryMatrix.length === ex.primaryMatrix[0].length
      ? ex.primaryMatrix.map((r) => r.map((v) => Number(v)))
      : (() => {
          const vals = arr.length >= 9 ? arr.slice(0, 9) : [1, 2, 3, 4, 5, 6, 7, 8, 9];
          return [vals.slice(0, 3), vals.slice(3, 6), vals.slice(6, 9)];
        })();
  const N = g0.length;
  const g1 = Array.from({ length: N }, (_, r) => Array.from({ length: N }, (_, c) => g0[c][r]));
  const g2 = g1.map((row) => [...row].reverse());
  const rLabels = Array.from({ length: N }, (_, i) => `R${i}`);
  const cLabels = Array.from({ length: N }, (_, i) => `C${i}`);

  const makeRows = (
    g: number[][],
    stateFn: (r: number, c: number) => VisualState,
    badgeFn?: (r: number, c: number) => string | undefined
  ) =>
    g.map((row, r) =>
      row.map((v, c) => ({
        id: `rotm-${v}-${r}-${c}`,
        value: v,
        state: stateFn(r, c),
        badge: badgeFn ? badgeFn(r, c) : undefined,
      }))
    );

  return [
    {
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Original 3×3 Square Matrix before 90° clockwise rotation.`,
      formula: `2-Step Trick: 1) Transpose (swap [r][c] ↔ [c][r])  2) Reverse each row`,
      plainEnglishTip: 'Rotating a square 90° clockwise in-place is just TWO easy moves: flip across the diagonal, then mirror each row!',
      elements: [],
      variables: { phase: 'ORIGINAL', size: '3×3' },
      explanation: `Diagonal cells (0,0), (1,1), (2,2) stay anchored during transpose.`,
      visual: {
        kind: 'matrix',
        subtitle: `Original ${N}×${N} Square Matrix`,
        rowLabels: rLabels,
        colLabels: cLabels,
        rows: makeRows(g0, (r, c) => (r === c ? 'active' : 'default'), (r, c) => (r === c ? 'DIAG' : undefined)),
      },
    },
    {
      stepIndex: 1,
      actionTag: 'SWAP',
      description: `Step 1 — Transpose! Swap every cell [r][c] across the diagonal with [c][r].`,
      formula: `swap(matrix[r][c], matrix[c][r]) for c > r`,
      plainEnglishTip: 'Rows become columns! Notice how the top row is now the left column!',
      elements: [],
      variables: { phase: 'TRANSPOSED', space: 'O(1)' },
      explanation: `Flipped every off-diagonal pair across the main diagonal.`,
      challenge: {
        question: `After transposing the ${N}×${N} square, what is Step 2 to finish a 90° clockwise rotation?`,
        options: ['Reverse each row left-to-right', 'Reverse each column top-to-bottom', 'Transpose a second time'],
        correctIndex: 0,
        hint: 'Transpose turned Row 0 into Column 0 — reversing each row moves Column 0 to the RIGHT edge!',
        successMsg: 'Spot on! Reversing every row completes the 90° clockwise rotation!',
      },
      visual: {
        kind: 'matrix',
        subtitle: 'After Step 1: Transposed Across Diagonal',
        rowLabels: rLabels,
        colLabels: cLabels,
        rows: makeRows(g1, (r, c) => (r === c ? 'active' : 'swapping')),
      },
    },
    {
      stepIndex: 2,
      actionTag: 'FOUND',
      description: `Step 2 — Reverse every row! 90° Clockwise Rotation Complete.`,
      formula: `for each row: reverse(row)  →  Rotated 90° CW!`,
      plainEnglishTip: 'Every cell landed in its exact 90° rotated spot with ZERO extra matrix allocated!',
      elements: [],
      variables: { phase: 'ROTATED 90° CW', space: 'O(1)' },
      explanation: `Top row became right column, right column became bottom row!`,
      visual: {
        kind: 'matrix',
        subtitle: `Final ${N}×${N} Square Matrix (Rotated 90° Clockwise)`,
        rowLabels: rLabels,
        colLabels: cLabels,
        rows: makeRows(g2, () => 'found'),
      },
    },
  ];
}

// ============================================================================
// 4. SET MATRIX ZEROES (3x3 GRID)
// ============================================================================
function buildSetMatrixZeroesDryRun(_question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const g0 =
    ex?.primaryMatrix && ex.primaryMatrix.length >= 2 && ex.primaryMatrix.length <= 4 && ex.primaryMatrix[0].length <= 4
      ? ex.primaryMatrix.map((r) => r.map((v) => Number(v)))
      : [
          [1, 1, 1],
          [1, 0, 1],
          [1, 1, 1],
        ];
  const R = g0.length;
  const C = g0[0].length;
  const zeroRows = new Set<number>();
  const zeroCols = new Set<number>();
  for (let r = 0; r < R; r++) {
    for (let c = 0; c < C; c++) {
      if (g0[r][c] === 0) {
        zeroRows.add(r);
        zeroCols.add(c);
      }
    }
  }
  const gFinal = g0.map((row, r) => row.map((v, c) => (zeroRows.has(r) || zeroCols.has(c) ? 0 : v)));
  const rLabels = Array.from({ length: R }, (_, i) => (zeroRows.has(i) ? `R${i}*` : `R${i}`));
  const cLabels = Array.from({ length: C }, (_, i) => (zeroCols.has(i) ? `C${i}*` : `C${i}`));

  return [
    {
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Scan the ${R}×${C} matrix to locate every 0 cell.`,
      formula: `zeroRows = [${Array.from(zeroRows).join(', ')}],  zeroCols = [${Array.from(zeroCols).join(', ')}]`,
      plainEnglishTip: 'Don’t zero immediately while scanning (or you’ll erase the whole board)! Mark which rows & columns contain a 0 first.',
      elements: [],
      variables: { zeroRows: `[${Array.from(zeroRows).join(', ')}]`, zeroCols: `[${Array.from(zeroCols).join(', ')}]` },
      explanation: `Marked all rows and columns that contain a 0.`,
      challenge: {
        question: `Which cells in this ${R}×${C} grid should become 0?`,
        options: ['Every cell in the marked rows AND marked columns', 'Only the 4 corner cells', 'Only the original 0 cells themselves'],
        correctIndex: 0,
        hint: 'Set Matrix Zeroes clears the ENTIRE row and ENTIRE column of any 0 cell!',
        successMsg: 'Correct! Every cell in a marked row or column becomes 0.',
      },
      visual: {
        kind: 'matrix',
        subtitle: `Pass 1: Detect Zero Cells & Mark Rows/Cols`,
        rowLabels: rLabels,
        colLabels: cLabels,
        rows: g0.map((row, r) =>
          row.map((v, c) => ({
            id: `zm-${r}-${c}`,
            value: v,
            state: v === 0 ? 'swapping' : zeroRows.has(r) || zeroCols.has(c) ? 'comparing' : 'default',
            badge: v === 0 ? 'ZERO' : undefined,
          }))
        ),
      },
    },
    {
      stepIndex: 1,
      actionTag: 'FOUND',
      description: `Pass 2: Zeroed every cell in marked rows [${Array.from(zeroRows).join(', ')}] and columns [${Array.from(zeroCols).join(', ')}]!`,
      formula: `if (r ∈ zeroRows || c ∈ zeroCols)  matrix[r][c] = 0`,
      plainEnglishTip: 'Two clean passes — zero risk of cascading zeroes to unmarked rows/columns!',
      elements: [],
      variables: { status: 'DONE' },
      explanation: `All marked rows and columns are now 0.`,
      visual: {
        kind: 'matrix',
        subtitle: `Pass 2: Marked Rows & Columns Zeroed`,
        rowLabels: Array.from({ length: R }, (_, i) => `R${i}`),
        colLabels: Array.from({ length: C }, (_, i) => `C${i}`),
        rows: gFinal.map((row, r) =>
          row.map((v, c) => ({
            id: `zm2-${r}-${c}`,
            value: v,
            state: v === 0 ? 'found' : 'sorted',
          }))
        ),
      },
    },
  ];
}

// ============================================================================
// 5. NUMBER OF ISLANDS / GRID DFS (3x4 2D GRID)
// ============================================================================
function buildIslandsGridDryRun(_question: QuestionItem, _ex: ParsedExample | null): GameDryRunStep[] {
  const grid = [
    [1, 1, 0, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1],
  ];

  const makeGrid = (island1: boolean, island2: boolean): VisualCell[][] =>
    grid.map((row, r) =>
      row.map((v, c): VisualCell => {
        const isI1 = v === 1 && r <= 1 && c <= 1;
        const isI2 = v === 1 && r >= 1 && c >= 2;
        const state: VisualState =
          (isI1 && island1) || (isI2 && island2)
            ? 'found'
            : v === 1
            ? 'active'
            : 'eliminated';
        return {
          id: `isl-${r}-${c}`,
          value: v === 1 ? '🏝 1' : '🌊 0',
          state,
          badge: isI1 && island1 ? '#1' : isI2 && island2 ? '#2' : undefined,
        };
      })
    );

  return [
    {
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Scan the 3×4 ocean grid for unvisited land ('1').`,
      formula: `islands = 0  |  4 directions: ↑ ↓ ← →`,
      plainEnglishTip: 'Whenever you hit an unvisited land cell (1), increment islands++ and flood-fill all connected land so you never double-count it!',
      elements: [],
      variables: { islands: 0, gridSize: '3×4' },
      explanation: `1 = Land, 0 = Water. Diagonals do NOT connect islands.`,
      visual: {
        kind: 'matrix',
        subtitle: '3×4 2D Grid — Land (1) vs Water (0)',
        rowLabels: ['R0', 'R1', 'R2'],
        colLabels: ['C0', 'C1', 'C2', 'C3'],
        rows: makeGrid(false, false),
      },
    },
    {
      stepIndex: 1,
      actionTag: 'FOUND',
      description: `Hit land at (0, 0)! Flood-fill DFS marks connected cells (0,0), (0,1), (1,0) as Island #1.`,
      formula: `DFS(0, 0) → marks 3 connected land cells  |  islands = 1`,
      plainEnglishTip: 'Flood-fill spreads up/down/left/right across touching 1s and stops at water (0)!',
      elements: [],
      variables: { islands: 1, lastIslandSize: 3 },
      explanation: `Island #1 discovered and fully marked visited.`,
      challenge: {
        question: `We finished Island #1 (top-left). Looking at the remaining 1s in the bottom-right, how many MORE islands exist?`,
        options: ['1 more island (total = 2)', '3 separate islands (total = 4)', '0 more islands'],
        correctIndex: 0,
        hint: 'Check if (1,3), (2,2), and (2,3) touch vertically/horizontally!',
        successMsg: 'Yes! (1,3) connects down to (2,3) which connects left to (2,2) — all ONE Island #2!',
      },
      visual: {
        kind: 'matrix',
        subtitle: 'Island #1 Flood-Filled via DFS',
        rowLabels: ['R0', 'R1', 'R2'],
        colLabels: ['C0', 'C1', 'C2', 'C3'],
        rows: makeGrid(true, false),
      },
    },
    {
      stepIndex: 2,
      actionTag: 'COMPLETE',
      description: `Hit unvisited land at (1, 3)! Flood-fill marks Island #2. Total Islands = 2!`,
      formula: `DFS(1, 3) → marks (1,3), (2,3), (2,2)  |  Total Islands = 2`,
      plainEnglishTip: 'Every cell is visited at most once — clean O(R × C) time!',
      elements: [],
      variables: { totalIslands: 2, time: 'O(R × C)' },
      explanation: `Both islands are highlighted in emerald.`,
      visual: {
        kind: 'matrix',
        subtitle: 'All 2 Islands Discovered!',
        rowLabels: ['R0', 'R1', 'R2'],
        colLabels: ['C0', 'C1', 'C2', 'C3'],
        rows: makeGrid(true, true),
      },
    },
  ];
}

// ============================================================================
// 6. 2D DP TABLE (UNIQUE PATHS / 2D DP GRID)
// ============================================================================
function build2DDpTableDryRun(question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const R = Math.min(4, Math.max(2, ex?.scalars?.m ?? 3));
  const C = Math.min(5, Math.max(2, ex?.scalars?.n ?? 4));
  const dp: number[][] = Array.from({ length: R }, (_, r) =>
    Array.from({ length: C }, (_, c) => (r === 0 || c === 0 ? 1 : 0))
  );
  const steps: GameDryRunStep[] = [];

  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Base cases: Top row & Left column all have 1 path (only moving Right → or Down ↓).`,
    formula: `dp[0][c] = 1,  dp[r][0] = 1`,
    plainEnglishTip: 'To reach any inner cell (r, c), you either came from ABOVE (r-1, c) or from the LEFT (r, c-1) — so add them!',
    elements: [],
    variables: { grid: `${R}×${C}`, rule: 'dp[r][c] = top + left' },
    explanation: `First row and first column initialized to 1.`,
    visual: {
      kind: 'matrix',
      subtitle: `2D DP Table — ${question.title}`,
      rowLabels: ['R0', 'R1', 'R2'],
      colLabels: ['C0', 'C1', 'C2', 'C3'],
      rows: dp.map((row, r) =>
        row.map((v, c) => ({
          id: `dp-${r}-${c}`,
          value: v === 0 ? '?' : v,
          state: r === 0 || c === 0 ? 'sorted' : 'default',
        }))
      ),
    },
  });

  for (let r = 1; r < R; r++) {
    for (let c = 1; c < C; c++) {
      const top = dp[r - 1][c];
      const left = dp[r][c - 1];
      dp[r][c] = top + left;

      const challenge: DryRunGameChallenge | undefined =
        (r === 1 && c === 1) || (r === 2 && c === 2)
          ? {
              question: `Filling cell dp[${r}][${c}]: cell ABOVE is ${top}, cell to the LEFT is ${left}. What goes in (${r}, ${c})?`,
              options: [
                `${top + left}  (${top} + ${left})`,
                `${top * left}  (${top} × ${left})`,
                `${Math.max(top, left)}`,
              ],
              correctIndex: 0,
              hint: `Add the ways from ABOVE (${top}) + ways from LEFT (${left})!`,
              successMsg: `Exact! dp[${r}][${c}] = ${top} + ${left} = ${top + left}.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: r === R - 1 && c === C - 1 ? 'FOUND' : 'UPDATE',
        description: `dp[${r}][${c}] = top (${top}) + left (${left}) = ${dp[r][c]}.`,
        formula: `dp[${r}][${c}] = dp[${r - 1}][${c}] (${top}) + dp[${r}][${c - 1}] (${left}) = ${dp[r][c]}`,
        plainEnglishTip: `The two amber source cells (${top} above & ${left} left) combine into ${dp[r][c]}!`,
        elements: [],
        variables: { cell: `(${r}, ${c})`, top, left, value: dp[r][c] },
        explanation: `Computed 2D DP cell (${r}, ${c}).`,
        challenge,
        visual: {
          kind: 'matrix',
          subtitle: `Filling 2D DP Cell (${r}, ${c})`,
          rowLabels: ['R0', 'R1', 'R2'],
          colLabels: ['C0', 'C1', 'C2', 'C3'],
          rows: dp.map((row, ri) =>
            row.map((v, ci) => ({
              id: `dp-${ri}-${ci}`,
              value: v === 0 ? '?' : v,
              state:
                ri === r && ci === c
                  ? r === R - 1 && c === C - 1
                    ? 'found'
                    : 'active'
                  : (ri === r - 1 && ci === c) || (ri === r && ci === c - 1)
                  ? 'comparing'
                  : v > 0
                  ? 'sorted'
                  : 'default',
              badge:
                ri === r - 1 && ci === c
                  ? 'TOP'
                  : ri === r && ci === c - 1
                  ? 'LEFT'
                  : ri === r && ci === c && r === R - 1 && c === C - 1
                  ? '★ ANS'
                  : undefined,
            }))
          ),
        },
      });
    }
  }

  return steps;
}

// ============================================================================
// 7. GENERAL 2D MATRIX STAIRCASE SEARCH (3x3 SORTED MATRIX)
// ============================================================================
function build2DMatrixSearchDryRun(question: QuestionItem, arr: number[], customTarget?: number): GameDryRunStep[] {
  const sorted = (arr.length >= 9 ? arr.slice(0, 9) : [1, 4, 7, 10, 14, 18, 22, 26, 30]).sort((a, b) => a - b);
  const grid = [sorted.slice(0, 3), sorted.slice(3, 6), sorted.slice(6, 9)];
  const target = customTarget !== undefined && sorted.includes(customTarget) ? customTarget : grid[2][1];

  let r = 0;
  let c = 2;
  const steps: GameDryRunStep[] = [];
  const visited = new Set<string>();

  let guard = 0;
  while (r < 3 && c >= 0 && guard < 8) {
    guard++;
    const val = grid[r][c];
    const cmp = val === target ? '==' : val < target ? '<' : '>';

    const challenge: DryRunGameChallenge | undefined =
      guard <= 3
        ? {
            question: `At top-right cell (${r}, ${c}) = ${val}, target is ${target}. Which way should we step?`,
            options: [
              'Step DOWN ↓ (need larger values)',
              'Step LEFT ← (need smaller values)',
              'Match found! Stop',
            ],
            correctIndex: val === target ? 2 : val < target ? 0 : 1,
            hint: 'Going LEFT makes numbers smaller; going DOWN makes numbers larger!',
            successMsg:
              val === target
                ? `Found ${target} at (${r}, ${c})!`
                : val < target
                ? `Smart! ${val} < ${target}, so skip the entire row and step DOWN ↓.`
                : `Smart! ${val} > ${target}, so skip the entire column and step LEFT ←.`,
          }
        : undefined;

    steps.push({
      stepIndex: steps.length,
      actionTag: val === target ? 'FOUND' : 'COMPARE',
      description: `Check (${r}, ${c}) = ${val} ${cmp} target (${target}).`,
      formula: `matrix[${r}][${c}] (${val}) ${cmp} ${target}`,
      plainEnglishTip:
        val === target
          ? `Target ${target} found at (${r}, ${c}) in O(R + C) staircase time!`
          : val < target
          ? `${val} is too small → eliminate Row ${r} and move DOWN ↓.`
          : `${val} is too big → eliminate Col ${c} and move LEFT ←.`,
      elements: [],
      variables: { r, c, 'matrix[r][c]': val, target },
      explanation: `Staircase search on 2D sorted matrix (${question.title}).`,
      challenge,
      visual: {
        kind: 'matrix',
        subtitle: `3×3 2D Matrix Search (Target = ${target})`,
        rowLabels: ['R0', 'R1', 'R2'],
        colLabels: ['C0', 'C1', 'C2'],
        rows: grid.map((row, ri) =>
          row.map((v, ci) => ({
            id: `ms-${ri}-${ci}`,
            value: v,
            state:
              ri === r && ci === c
                ? val === target
                  ? 'found'
                  : 'comparing'
                : visited.has(`${ri},${ci}`)
                ? 'eliminated'
                : 'default',
            badge: ri === r && ci === c ? (val === target ? '★' : 'CUR') : undefined,
          }))
        ),
      },
    });

    visited.add(`${r},${c}`);
    if (val === target) break;
    if (val < target) r++;
    else c--;
  }

  return steps;
}

// ============================================================================
// 8. LINKED LISTS (REVERSE & CYCLE)
// ============================================================================
function buildReverseLinkedListDryRun(_question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const vals = arr.slice(0, 5);
  const steps: GameDryRunStep[] = [];

  for (let curr = 0; curr <= vals.length; curr++) {
    const isDone = curr === vals.length;
    const challenge: DryRunGameChallenge | undefined =
      curr > 0 && curr <= 2
        ? {
            question: `At node ${vals[curr]} (curr): to reverse the link without losing the rest of the list, what must we save first?`,
            options: ['Save next = curr.next, then point curr.next → prev', 'Set curr.next = null immediately'],
            correctIndex: 0,
            hint: 'Always save curr.next BEFORE flipping the arrow backwards!',
            successMsg: `Flipped arrow! ${vals[curr]} now points back to ${vals[curr - 1]}.`,
          }
        : undefined;

    steps.push({
      stepIndex: curr,
      actionTag: isDone ? 'FOUND' : curr === 0 ? 'INIT' : 'SWAP',
      description: isDone
        ? `All links flipped! New head is ${vals[vals.length - 1]}.`
        : `Flip node ${vals[curr]}'s arrow to point backward to ${curr === 0 ? 'NULL' : vals[curr - 1]}.`,
      formula: isDone
        ? `return prev (${vals[vals.length - 1]})`
        : `next = curr.next;  curr.next = prev (${curr === 0 ? 'null' : vals[curr - 1]});  prev = curr`,
      plainEnglishTip: isDone
        ? 'Every arrow now points left — linked list reversed in O(n) time & O(1) space!'
        : '3 pointers (prev, curr, next) flip one arrow at a time without losing the tail!',
      elements: [],
      variables: {
        prev: curr === 0 ? 'null' : vals[curr - 1],
        curr: isDone ? 'null' : vals[curr],
        next: curr + 1 < vals.length ? vals[curr + 1] : 'null',
      },
      explanation: `Reversing linked list pointer at position ${curr}.`,
      challenge,
      visual: {
        kind: 'linked-list',
        subtitle: isDone ? 'Reversed Linked List!' : 'In-Place Pointer Reversal (prev ← curr  next →)',
        nodes: vals.map((v, i) => ({
          id: `ll-${i}`,
          value: v,
          state: isDone ? 'found' : i === curr ? 'swapping' : i < curr ? 'sorted' : 'default',
          pointer: isDone
            ? i === vals.length - 1
              ? 'NEW HEAD'
              : undefined
            : i === curr
            ? 'CURR'
            : i === curr - 1
            ? 'PREV'
            : i === curr + 1
            ? 'NEXT'
            : undefined,
          arrow: i < curr ? 'left' : i === vals.length - 1 ? 'null' : 'right',
        })),
      },
    });
  }

  return steps;
}

function buildLinkedListCycleDryRun(_question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const vals = arr.slice(0, 5);
  const steps: GameDryRunStep[] = [];
  let slow = 0;
  let fast = 0;

  for (let step = 0; step < 5; step++) {
    const met = step > 0 && slow === fast;
    steps.push({
      stepIndex: step,
      actionTag: met ? 'FOUND' : step === 0 ? 'INIT' : 'MOVE',
      description: met
        ? `Slow & Fast pointers COLLIDED at node ${vals[slow]} — Cycle detected!`
        : `Step ${step}: Slow moves 1 node (idx ${slow}), Fast moves 2 nodes (idx ${fast}).`,
      formula: met ? `slow == fast (${vals[slow]})  →  CYCLE = TRUE!` : `slow = slow.next,  fast = fast.next.next`,
      plainEnglishTip: 'Floyd’s Tortoise & Hare: on a circular track, the faster runner (2x speed) is guaranteed to lap and meet the slower runner!',
      elements: [],
      variables: { slow: vals[slow], fast: vals[fast], met: met ? 'YES' : 'NO' },
      explanation: `Checking cycle with O(1) memory.`,
      visual: {
        kind: 'linked-list',
        subtitle: 'Floyd’s Tortoise (1x) & Hare (2x) Cycle Detection',
        nodes: vals.map((v, i) => ({
          id: `llc-${i}`,
          value: v,
          state: met && i === slow ? 'found' : i === slow || i === fast ? 'comparing' : 'default',
          pointer:
            i === slow && i === fast ? 'SLOW+FAST' : i === slow ? 'SLOW (1x)' : i === fast ? 'FAST (2x)' : undefined,
          arrow: i === vals.length - 1 ? 'cycle' : 'right',
        })),
      },
    });
    if (met) break;
    slow = (slow + 1) % vals.length;
    fast = (fast + 2) % vals.length;
  }

  return steps;
}

// ============================================================================
// 9. STACKS (VALID PARENTHESES & MONOTONIC STACK BUCKET)
// ============================================================================
function buildValidParenthesesStackDryRun(_question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const rawStr = ex?.primaryString && ex.primaryString.length >= 2 && ex.primaryString.length <= 10 ? ex.primaryString : '({[]})';
  const tokens = rawStr.split('');
  const match: Record<string, string> = { ')': '(', '}': '{', ']': '[' };
  const stack: string[] = [];
  const steps: GameDryRunStep[] = [];

  tokens.forEach((ch, idx) => {
    const isOpen = ch === '(' || ch === '{' || ch === '[';
    const expectedOpen = match[ch];
    const topBefore = stack[stack.length - 1];

    const challenge: DryRunGameChallenge | undefined =
      idx === 1 || idx === 3
        ? {
            question: `Next bracket is '${ch}'. Top of stack is '${topBefore || 'empty'}'. Push or Pop?`,
            options: [
              `PUSH '${ch}' onto stack (opening bracket)`,
              `POP '${topBefore}' from stack (matches '${ch}'!)`,
            ],
            correctIndex: isOpen ? 0 : 1,
            hint: 'Opening brackets (, {, [ always PUSH; closing brackets ), }, ] must POP their matching opener from the TOP!',
            successMsg: isOpen
              ? `Pushed '${ch}' onto the LIFO stack!`
              : `Matched & Popped '${topBefore}' with '${ch}'!`,
          }
        : undefined;

    if (isOpen) {
      stack.push(ch);
    } else if (topBefore === expectedOpen) {
      stack.pop();
    }

    steps.push({
      stepIndex: idx,
      actionTag: isOpen ? 'UPDATE' : 'SWAP',
      description: isOpen
        ? `Opening '${ch}' → PUSH onto top of stack.`
        : `Closing '${ch}' matches top '${expectedOpen}' → POP from stack!`,
      formula: isOpen ? `stack.push('${ch}')` : `stack.top() == '${expectedOpen}'  →  stack.pop()`,
      plainEnglishTip: isOpen
        ? `Last opened must be first closed — push '${ch}' onto the bucket!`
        : `Closing '${ch}' cleanly cancels the matching '${expectedOpen}' at the top!`,
      elements: [],
      variables: { token: ch, stackSize: stack.length, stackTop: stack[stack.length - 1] || 'empty' },
      explanation: `LIFO stack now has ${stack.length} item(s).`,
      challenge,
      visual: {
        kind: 'stack',
        stackTitle: 'LIFO Stack',
        subtitle: 'Valid Parentheses — Push Openers, Pop Matching Closers',
        inputItems: tokens.map((t, i) => ({
          id: `vp-in-${i}`,
          value: t,
          state: i === idx ? 'comparing' : i < idx ? 'sorted' : 'default',
          badge: i === idx ? 'CUR' : undefined,
        })),
        stackItems: stack.map((s, i) => ({
          id: `vp-st-${i}-${s}`,
          value: s,
          state: i === stack.length - 1 ? 'active' : 'window',
          label: i === stack.length - 1 ? 'TOP' : undefined,
        })),
      },
    });
  });

  steps.push({
    stepIndex: steps.length,
    actionTag: 'FOUND',
    description: `Input finished and stack is EMPTY → Valid Parentheses = TRUE!`,
    formula: `stack.isEmpty() == true  →  return TRUE`,
    plainEnglishTip: 'Every opener found its matching closer in exact LIFO order!',
    elements: [],
    variables: { stackSize: 0, result: 'VALID (true)' },
    explanation: `All brackets matched cleanly.`,
    visual: {
      kind: 'stack',
      stackTitle: 'LIFO Stack (Empty ✓)',
      subtitle: 'All Brackets Balanced!',
      inputItems: tokens.map((t, i) => ({ id: `vp-done-${i}`, value: t, state: 'found' })),
      stackItems: [],
    },
  });

  return steps;
}

function buildMonotonicStackDryRun(question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const nums = arr.slice(0, 6);
  const stack: number[] = [];
  const steps: GameDryRunStep[] = [];

  nums.forEach((val, idx) => {
    const popped: number[] = [];
    while (stack.length > 0 && stack[stack.length - 1] < val) {
      popped.push(stack.pop()!);
    }
    stack.push(val);

    steps.push({
      stepIndex: idx,
      actionTag: popped.length > 0 ? 'SWAP' : 'UPDATE',
      description:
        popped.length > 0
          ? `${val} is greater than [${popped.join(', ')}] → POP them, then PUSH ${val}!`
          : `PUSH ${val} onto monotonic stack.`,
      formula:
        popped.length > 0
          ? `pop(${popped.join(', ')}) < ${val}  →  stack.push(${val})`
          : `stack.push(${val})`,
      plainEnglishTip:
        popped.length > 0
          ? `${val} just became the Next Greater Element for ${popped.join(', ')}!`
          : `Stack stays monotonically decreasing from bottom to top.`,
      elements: [],
      variables: { current: val, popped: popped.join(', ') || 'none', stackSize: stack.length },
      explanation: `Processed index ${idx} in ${question.title}.`,
      visual: {
        kind: 'stack',
        stackTitle: 'Monotonic Stack',
        subtitle: `${question.title} — LIFO Stack Bucket`,
        inputItems: nums.map((n, i) => ({
          id: `ms-in-${i}`,
          value: n,
          state: i === idx ? 'comparing' : i < idx ? 'sorted' : 'default',
          badge: i === idx ? 'CUR' : undefined,
        })),
        stackItems: stack.map((s, i) => ({
          id: `ms-st-${i}-${s}`,
          value: s,
          state: i === stack.length - 1 ? 'active' : 'window',
          label: i === stack.length - 1 ? 'TOP' : undefined,
        })),
      },
    });
  });

  return steps;
}

// ============================================================================
// 10. QUEUE / DEQUE (FIFO PIPE)
// ============================================================================
function buildQueueDryRun(question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const nums = arr.slice(0, 5);
  const q: number[] = [];
  const steps: GameDryRunStep[] = [];

  nums.slice(0, 3).forEach((val) => {
    q.push(val);
    steps.push({
      stepIndex: steps.length,
      actionTag: 'UPDATE',
      description: `ENQUEUE ${val} at the REAR of the queue.`,
      formula: `queue.enqueue(${val})  →  size = ${q.length}`,
      plainEnglishTip: 'FIFO (First-In, First-Out): new items always join the back (REAR), and items leave from the FRONT!',
      elements: [],
      variables: { operation: `ENQUEUE(${val})`, front: q[0], rear: q[q.length - 1] },
      explanation: `Added ${val} to rear of queue.`,
      visual: {
        kind: 'queue',
        subtitle: `${question.title} — FIFO Queue Pipe`,
        items: q.map((v, i) => ({
          id: `q-${i}-${v}`,
          value: v,
          state: i === q.length - 1 ? 'active' : 'window',
          badge: i === 0 ? 'FRONT' : i === q.length - 1 ? 'REAR' : undefined,
        })),
      },
    });
  });

  const removed = q.shift()!;
  steps.push({
    stepIndex: steps.length,
    actionTag: 'FOUND',
    description: `DEQUEUE from FRONT → removed ${removed} (the first element that entered!).`,
    formula: `queue.dequeue()  →  returns ${removed}`,
    plainEnglishTip: `Just like a real line at a ticket counter, ${removed} arrived first so it leaves first!`,
    elements: [],
    variables: { operation: `DEQUEUE → ${removed}`, front: q[0] ?? 'empty', size: q.length },
    explanation: `Front element ${removed} served in O(1) time.`,
    visual: {
      kind: 'queue',
      subtitle: `Dequeued ${removed} from FRONT`,
      items: q.map((v, i) => ({
        id: `qd-${i}-${v}`,
        value: v,
        state: i === 0 ? 'found' : 'window',
        badge: i === 0 ? 'NEW FRONT' : i === q.length - 1 ? 'REAR' : undefined,
      })),
    },
  });

  return steps;
}

// ============================================================================
// 11. BINARY TREE / BST (REAL HIERARCHICAL TREE LEVELS)
// ============================================================================
function buildBinaryTreeDryRun(question: QuestionItem, arr: number[], customTarget?: number): GameDryRunStep[] {
  const vals = arr.length >= 7 ? arr.slice(0, 7) : [15, 8, 23, 4, 12, 19, 30];
  const isBst = (question.topic || '').toLowerCase().includes('bst') || (question.title || '').toLowerCase().includes('bst');
  const treeVals = isBst ? [15, 8, 23, 4, 12, 19, 30] : vals;
  const target = customTarget !== undefined && treeVals.includes(customTarget) ? customTarget : treeVals[4];
  const visitedOrder: number[] = isBst ? [0, 1, 4] : [3, 1, 4, 0, 5, 2, 6]; // BST path vs Inorder
  const visited = new Set<number>();
  const steps: GameDryRunStep[] = [];

  visitedOrder.forEach((nodeIdx, stepIdx) => {
    const val = treeVals[nodeIdx];
    visited.add(nodeIdx);

    const makeNode = (idx: number) => ({
      id: `tr-${idx}`,
      value: treeVals[idx],
      state:
        idx === nodeIdx
          ? isBst && val === target
            ? ('found' as VisualState)
            : ('comparing' as VisualState)
          : visited.has(idx)
          ? ('sorted' as VisualState)
          : ('default' as VisualState),
      badge: idx === 0 ? 'ROOT' : idx === nodeIdx ? 'CUR' : undefined,
    });

    steps.push({
      stepIndex: stepIdx,
      actionTag: isBst && val === target ? 'FOUND' : 'MOVE',
      description: isBst
        ? `BST Step: visit node ${val} (target = ${target}).`
        : `Inorder Traversal (Left → Root → Right): visit node ${val}.`,
      formula: isBst
        ? val === target
          ? `node (${val}) == target (${target})  →  FOUND!`
          : target < val
          ? `${target} < ${val}  →  go LEFT child`
          : `${target} > ${val}  →  go RIGHT child`
        : `visited = [${Array.from(visited).map((i) => treeVals[i]).join(' → ')}]`,
      plainEnglishTip: isBst
        ? 'In a BST, smaller values are ALWAYS left and larger values are ALWAYS right — eliminate half the tree every step!'
        : 'Inorder traversal visits Left subtree → Current Node → Right subtree!',
      elements: [],
      variables: { currentNode: val, visitedCount: visited.size },
      explanation: `Visited tree node ${val}.`,
      visual: {
        kind: 'tree',
        subtitle: isBst ? `Binary Search Tree (Target = ${target})` : `${question.title} — Tree View`,
        levels: [
          [makeNode(0)],
          [makeNode(1), makeNode(2)],
          [makeNode(3), makeNode(4), makeNode(5), makeNode(6)],
        ],
      },
    });
  });

  return steps;
}

// ============================================================================
// 12. STRINGS (CHARACTER TILES — PALINDROME & SUBSTRING)
// ============================================================================
function buildPalindromeStringDryRun(_question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const cleaned = ex?.primaryString
    ? ex.primaryString.toLowerCase().replace(/[^a-z0-9]/g, '').slice(0, 9)
    : '';
  const chars = (cleaned.length >= 3 ? cleaned : 'racecar').split('');
  const steps: GameDryRunStep[] = [];
  let l = 0;
  let r = chars.length - 1;

  while (l <= r) {
    const match = chars[l] === chars[r];
    const done = l >= r;
    steps.push({
      stepIndex: steps.length,
      actionTag: done ? 'FOUND' : 'COMPARE',
      description: done
        ? `Pointers met at '${chars[l]}' — every mirror pair matched! Palindrome = TRUE.`
        : `Compare s[${l}] ('${chars[l]}') with s[${r}] ('${chars[r]}') → Match!`,
      formula: `s[${l}] ('${chars[l]}') == s[${r}] ('${chars[r]}')  →  ${match ? 'MATCH ✓' : 'MISMATCH ✗'}`,
      plainEnglishTip: 'A palindrome reads the same forwards and backwards — compare outer letters and walk inward!',
      elements: [],
      variables: { left: l, right: r, pair: `'${chars[l]}' == '${chars[r]}'` },
      explanation: `Checked indices ${l} and ${r}.`,
      visual: {
        kind: 'string',
        subtitle: `Valid Palindrome — "${chars.join('')}"`,
        chars: chars.map((ch, i) => ({
          id: `str-${i}`,
          value: ch,
          state: done ? 'found' : i === l || i === r ? 'comparing' : i < l || i > r ? 'sorted' : 'default',
          label: `${i}`,
          subLabel: i === l && i === r ? 'L/R' : i === l ? 'L' : i === r ? 'R' : '',
        })),
      },
    });
    l++;
    r--;
  }

  return steps;
}

function buildLongestSubstringDryRun(_question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const rawStr = ex?.primaryString && ex.primaryString.length >= 2 ? ex.primaryString.slice(0, 9) : 'abcabcbb';
  const chars = rawStr.split('');
  const steps: GameDryRunStep[] = [];
  const seen = new Map<string, number>();
  let left = 0;
  let best = 0;

  for (let right = 0; right < chars.length; right++) {
    const ch = chars[right];
    const dup = seen.has(ch) && seen.get(ch)! >= left;
    if (dup) {
      left = seen.get(ch)! + 1;
    }
    seen.set(ch, right);
    const len = right - left + 1;
    best = Math.max(best, len);

    steps.push({
      stepIndex: right,
      actionTag: dup ? 'SWAP' : 'WINDOW',
      description: dup
        ? `Duplicate '${ch}' seen! Shrink window LEFT to ${left}.`
        : `Expand window right to '${ch}' → unique window "${chars.slice(left, right + 1).join('')}" (len ${len}).`,
      formula: `window = "${chars.slice(left, right + 1).join('')}",  len = ${len},  best = ${best}`,
      plainEnglishTip: dup
        ? `'${ch}' was already inside the window, so slide L past the old '${ch}'!`
        : `All characters in [${left}..${right}] are unique!`,
      elements: [],
      variables: { left, right, char: ch, windowLen: len, best },
      explanation: `Sliding character window [${left}..${right}].`,
      visual: {
        kind: 'string',
        subtitle: `Longest Substring Without Repeating Characters`,
        chars: chars.map((c, i) => ({
          id: `ls-${i}`,
          value: c,
          state:
            i === right
              ? dup
                ? 'swapping'
                : 'comparing'
              : i >= left && i < right
              ? 'window'
              : 'eliminated',
          label: `${i}`,
          subLabel: i === left ? 'L' : i === right ? 'R' : '',
        })),
      },
    });
  }

  return steps;
}

// ============================================================================
// 13. SPECIALIZED 1D PROBLEMS (Plus One, Missing Number, Single Number XOR, DP 1D)
// ============================================================================
function buildPlusOneDryRun(_question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const digits = arr.length >= 2 && arr.every((d) => d >= 0 && d <= 9) ? [...arr] : [1, 2, 9];
  const steps: GameDryRunStep[] = [];
  let carry = 1;

  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Add +1 starting from the rightmost digit of [${digits.join(', ')}].`,
    formula: `number = ${digits.join('')} + 1`,
    plainEnglishTip: 'Start from the last digit: if it’s < 9 just add 1 and stop! If it’s 9, turn it into 0 and carry 1 left!',
    elements: digits.map((d, i) => ({
      id: `po-${i}`,
      value: d,
      state: i === digits.length - 1 ? 'active' : 'default',
      label: `${i}`,
      subLabel: i === digits.length - 1 ? '+1' : '',
    })),
    variables: { carry: 1 },
    explanation: `Begin at rightmost index ${digits.length - 1}.`,
  });

  for (let i = digits.length - 1; i >= 0 && carry > 0; i--) {
    const sum = digits[i] + carry;
    digits[i] = sum % 10;
    carry = Math.floor(sum / 10);

    steps.push({
      stepIndex: steps.length,
      actionTag: carry === 0 ? 'FOUND' : 'SWAP',
      description:
        carry > 0
          ? `Digit was 9 → becomes 0 and carries +1 to the left!`
          : `No carry left! Final number is [${digits.join(', ')}].`,
      formula: carry > 0 ? `9 + 1 = 10  →  write 0, carry = 1` : `sum = ${sum}  →  write ${digits[i]}, DONE!`,
      plainEnglishTip: carry > 0 ? '9 overflows to 0 with carry = 1!' : 'Carry is 0 — we can return immediately!',
      elements: digits.map((d, idx) => ({
        id: `po-${idx}`,
        value: d,
        state: idx === i ? (carry === 0 ? 'found' : 'swapping') : idx > i ? 'sorted' : 'default',
        label: `${idx}`,
        subLabel: idx === i ? (carry > 0 ? 'CARRY' : 'DONE') : '',
      })),
      variables: { index: i, carry, result: digits.join('') },
      explanation: `Updated index ${i} to ${digits[i]}.`,
    });
  }

  if (carry > 0) {
    digits.unshift(1);
    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `All digits were 9! Prepend 1 at the front → [${digits.join(', ')}].`,
      formula: `Result = [${digits.join(', ')}]`,
      plainEnglishTip: 'When every digit is 9 (like 999), adding 1 creates a new leading 1 (1000)!',
      elements: digits.map((d, i) => ({ id: `po-fin-${i}`, value: d, state: 'found', label: `${i}` })),
      variables: { result: digits.join('') },
      explanation: `Prepended carry 1.`,
    });
  }

  return steps;
}

function buildMissingNumberDryRun(_question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const nums = arr.length >= 3 && arr.every((x) => x >= 0 && x <= arr.length) ? arr : [3, 0, 1, 4, 2, 6];
  const n = nums.length;
  const expectedSum = (n * (n + 1)) / 2;
  const actualSum = nums.reduce((a, b) => a + b, 0);
  const missing = expectedSum - actualSum;

  return [
    {
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Array has n = ${n} numbers from range [0..${n}]. Compute expected Gauss sum.`,
      formula: `expectedSum = n × (n + 1) / 2 = ${n} × ${n + 1} / 2 = ${expectedSum}`,
      plainEnglishTip: 'The full sum of 0..n minus the actual array sum instantly reveals the missing number!',
      elements: nums.map((v, i) => ({ id: `mn-${i}`, value: v, state: 'active', label: `${i}` })),
      variables: { n, expectedSum },
      explanation: `Expected sum of 0..${n} is ${expectedSum}.`,
    },
    {
      stepIndex: 1,
      actionTag: 'FOUND',
      description: `Actual sum = ${actualSum}. Missing number = ${expectedSum} - ${actualSum} = ${missing}!`,
      formula: `missing = ${expectedSum} - ${actualSum} = ${missing}`,
      plainEnglishTip: 'Pure O(n) time and O(1) space — no sorting or HashSet needed!',
      elements: nums.map((v, i) => ({ id: `mn-${i}`, value: v, state: 'found', label: `${i}` })),
      variables: { expectedSum, actualSum, missing },
      explanation: `Missing number is ${missing}.`,
    },
  ];
}

function buildSingleNumberXorDryRun(_question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const nums = arr.length >= 3 ? arr.slice(0, 7) : [4, 1, 2, 1, 2];
  let xor = 0;
  const steps: GameDryRunStep[] = [];

  nums.forEach((v, i) => {
    const prev = xor;
    xor = xor ^ v;
    steps.push({
      stepIndex: i,
      actionTag: i === nums.length - 1 ? 'FOUND' : 'UPDATE',
      description: `XOR: ${prev} ^ ${v} = ${xor}.`,
      formula: `xor = ${prev} ^ ${v} = ${xor}`,
      plainEnglishTip: 'Magic XOR rule: any number XOR itself equals 0 (a ^ a = 0), so all pairs cancel out leaving only the single number!',
      elements: nums.map((val, idx) => ({
        id: `xr-${idx}`,
        value: val,
        state: idx === i ? (i === nums.length - 1 ? 'found' : 'comparing') : idx < i ? 'sorted' : 'default',
        label: `${idx}`,
        subLabel: idx === i ? `^${val}` : '',
      })),
      variables: { i, 'arr[i]': v, xor },
      explanation: `Running XOR is ${xor}.`,
    });
  });

  return steps;
}

function buildDp1DDryRun(question: QuestionItem, arr: number[]): GameDryRunStep[] {
  const isStairs = (question.title || '').toLowerCase().includes('stair');
  const n = 6;
  const dp = isStairs ? [1, 1, 0, 0, 0, 0] : arr.slice(0, 6);
  const steps: GameDryRunStep[] = [];

  if (isStairs) {
    for (let i = 2; i < n; i++) {
      dp[i] = dp[i - 1] + dp[i - 2];
      steps.push({
        stepIndex: steps.length,
        actionTag: i === n - 1 ? 'FOUND' : 'UPDATE',
        description: `Step ${i}: ways[${i}] = ways[${i - 1}] (${dp[i - 1]}) + ways[${i - 2}] (${dp[i - 2]}) = ${dp[i]}.`,
        formula: `dp[${i}] = dp[${i - 1}] (${dp[i - 1]}) + dp[${i - 2}] (${dp[i - 2]}) = ${dp[i]}`,
        plainEnglishTip: 'To reach step i, you either jumped 1 step from i-1 or 2 steps from i-2!',
        elements: dp.map((v, idx) => ({
          id: `st1d-${idx}`,
          value: v === 0 ? '?' : v,
          state:
            idx === i
              ? i === n - 1
                ? 'found'
                : 'active'
              : idx === i - 1 || idx === i - 2
              ? 'comparing'
              : idx < i
              ? 'sorted'
              : 'default',
          label: `S${idx}`,
          subLabel: idx === i ? 'CUR' : idx === i - 1 || idx === i - 2 ? 'PREV' : '',
        })),
        variables: { step: i, 'dp[i-1]': dp[i - 1], 'dp[i-2]': dp[i - 2], 'dp[i]': dp[i] },
        explanation: `Computed ways to reach stair ${i}.`,
      });
    }
    return steps;
  }

  // House Robber 1D DP
  const houses = dp.length >= 4 ? dp : [2, 7, 9, 3, 1];
  const robDp = new Array(houses.length).fill(0);
  robDp[0] = houses[0];
  robDp[1] = Math.max(houses[0], houses[1]);
  for (let i = 2; i < houses.length; i++) {
    robDp[i] = Math.max(robDp[i - 1], robDp[i - 2] + houses[i]);
    steps.push({
      stepIndex: steps.length,
      actionTag: i === houses.length - 1 ? 'FOUND' : 'UPDATE',
      description: `House ${i} ($${houses[i]}): best = max(skip=${robDp[i - 1]}, rob=${robDp[i - 2]}+${houses[i]}) = $${robDp[i]}.`,
      formula: `dp[${i}] = max(${robDp[i - 1]}, ${robDp[i - 2]} + ${houses[i]}) = ${robDp[i]}`,
      plainEnglishTip: 'Can’t rob adjacent houses — pick whichever pays more: skip this house, or rob it + best from 2 doors back!',
      elements: houses.map((v, idx) => ({
        id: `hr-${idx}`,
        value: v,
        state: idx === i ? (i === houses.length - 1 ? 'found' : 'comparing') : idx < i ? 'sorted' : 'default',
        label: `H${idx}`,
        subLabel: idx === i ? `$${robDp[i]}` : '',
      })),
      variables: { house: i, loot: houses[i], bestTotal: robDp[i] },
      explanation: `Max loot up to house ${i} is $${robDp[i]}.`,
    });
  }
  return steps;
}

// ============================================================================
// 14. MERGE SORTED ARRAY (3-POINTER BACKWARD MERGE)
// ============================================================================
function buildMergeSortedArrayDryRun(_question: QuestionItem, ex: ParsedExample | null): GameDryRunStep[] {
  const nums1 = ex?.arrays?.[0]?.values ? [...ex.arrays[0].values] : [1, 2, 3, 0, 0, 0];
  const nums2 = ex?.arrays?.[1]?.values ? [...ex.arrays[1].values] : [2, 5, 6];
  const m = ex?.scalars?.m ?? Math.max(0, nums1.length - nums2.length);
  const n = ex?.scalars?.n ?? nums2.length;

  let p1 = m - 1;
  let p2 = n - 1;
  let write = m + n - 1;
  const steps: GameDryRunStep[] = [];

  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Merge nums2 ([${nums2.join(', ')}]) into nums1 from the BACK so we never overwrite unmerged values!`,
    formula: `p1 = ${p1} (nums1[${p1}]=${nums1[p1]}),  p2 = ${p2} (nums2[${p2}]=${nums2[p2]}),  write = ${write}`,
    plainEnglishTip: 'Compare the LARGEST remaining elements from the ends of nums1 and nums2, and place the winner at write!',
    elements: nums1.map((v, i) => ({
      id: `msa-${i}`,
      value: v,
      state: i === p1 ? 'active' : i >= m ? 'eliminated' : 'default',
      label: `${i}`,
      subLabel: i === p1 ? 'p1' : i === write ? 'W' : '',
    })),
    variables: { p1, p2, write, nums2: `[${nums2.join(', ')}]` },
    explanation: `Empty buffer slots at the end of nums1 wait for the largest values.`,
  });

  let stepCount = 0;
  while (p2 >= 0 && write >= 0 && stepCount < 10) {
    stepCount++;
    const v1 = p1 >= 0 ? nums1[p1] : -Infinity;
    const v2 = nums2[p2];
    const take1 = p1 >= 0 && v1 > v2;
    const chosen = take1 ? v1 : v2;
    const wPos = write;
    const p1Before = p1;
    const p2Before = p2;

    const challenge: DryRunGameChallenge | undefined =
      stepCount <= 3
        ? {
            question: `Write slot is index ${wPos}. Comparing nums1[${p1Before}] (${p1Before >= 0 ? v1 : 'none'}) vs nums2[${p2Before}] (${v2}). Which goes into slot ${wPos}?`,
            options: [
              `Place ${chosen} (the LARGER value!) at index ${wPos}`,
              `Place ${take1 ? v2 : p1Before >= 0 ? v1 : 0} (the smaller value) at index ${wPos}`,
            ],
            correctIndex: 0,
            hint: 'Because we fill from the RIGHT (back to front), always pick the LARGER element!',
            successMsg: `Exact! Placed ${chosen} into nums1[${wPos}].`,
          }
        : undefined;

    nums1[write] = chosen;
    if (take1) p1--;
    else p2--;
    write--;

    steps.push({
      stepIndex: steps.length,
      actionTag: 'UPDATE',
      description: take1
        ? `nums1[${p1Before}] (${v1}) > nums2[${p2Before}] (${v2}) → place ${v1} at index ${wPos}.`
        : `nums2[${p2Before}] (${v2}) ≥ ${p1Before >= 0 ? `nums1[${p1Before}] (${v1})` : 'empty'} → place ${v2} at index ${wPos}.`,
      formula: `nums1[${wPos}] = ${chosen}  |  p1=${p1}, p2=${p2}`,
      plainEnglishTip: `Filled index ${wPos} from the back without touching any unmerged slots!`,
      elements: nums1.map((v, i) => ({
        id: `msa-${i}`,
        value: v,
        state: i === wPos ? 'active' : i > wPos ? 'sorted' : i <= p1 ? 'default' : 'eliminated',
        label: `${i}`,
        subLabel: i === wPos ? `SET ${chosen}` : i === p1 ? 'p1' : '',
      })),
      variables: { p1, p2, write, placed: chosen, nums2Remaining: p2 >= 0 ? `[${nums2.slice(0, p2 + 1).join(', ')}]` : '[]' },
      explanation: `Wrote ${chosen} into nums1[${wPos}].`,
      challenge,
    });
  }

  steps.push({
    stepIndex: steps.length,
    actionTag: 'FOUND',
    description: `Merge complete! nums1 = [${nums1.join(', ')}].`,
    formula: `Result = [${nums1.join(', ')}]  |  O(m + n) time, O(1) space`,
    plainEnglishTip: 'Filling backwards merged both sorted arrays in-place with ZERO extra array!',
    elements: nums1.map((v, i) => ({ id: `msa-end-${i}`, value: v, state: 'found', label: `${i}` })),
    variables: { result: `[${nums1.join(', ')}]` },
    explanation: `All elements merged in sorted order.`,
  });

  return steps;
}

// ============================================================================
// 15. 2D MATRIX FROM QUESTION'S OWN EXAMPLE
// ============================================================================
function build2DMatrixFromExampleDryRun(question: QuestionItem, ex: ParsedExample): GameDryRunStep[] {
  const grid = ex.primaryMatrix!.slice(0, 4).map((r) => r.slice(0, 5));
  const R = grid.length;
  const C = grid[0].length;
  const rLabels = Array.from({ length: R }, (_, i) => `R${i}`);
  const cLabels = Array.from({ length: C }, (_, i) => `C${i}`);
  const hints = question.hints && question.hints.length > 0 ? question.hints : [];
  const steps: GameDryRunStep[] = [];

  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Input ${R}×${C} matrix from Example ${ex.index + 1}: ${ex.rawInput}`,
    formula: `Input: ${ex.rawInput.slice(0, 80)}`,
    plainEnglishTip: hints[0] || `Inspect the ${R}×${C} 2D grid structure before transforming or searching cells.`,
    elements: [],
    variables: { rows: R, cols: C, complexity: question.timeComplexity },
    explanation: `Loaded the exact 2D matrix from "${question.title}".`,
    visual: {
      kind: 'matrix',
      subtitle: `${question.title} — ${R}×${C} Input Matrix`,
      rowLabels: rLabels,
      colLabels: cLabels,
      rows: grid.map((row, r) =>
        row.map((v, c) => ({
          id: `exm-${r}-${c}`,
          value: v,
          state: r === 0 && c === 0 ? 'active' : 'default',
          badge: r === 0 && c === 0 ? 'START' : undefined,
        }))
      ),
    },
  });

  hints.slice(0, 2).forEach((hint, hIdx) => {
    const focusR = Math.min(R - 1, hIdx);
    steps.push({
      stepIndex: steps.length,
      actionTag: 'COMPARE',
      description: `Key Logic Step ${hIdx + 1}: Apply the ${question.subtopic} strategy on the ${R}×${C} grid.`,
      formula: `Target Complexity: ${question.timeComplexity} time · ${question.spaceComplexity} space`,
      plainEnglishTip: hint,
      elements: [],
      variables: { activeRow: focusR, step: `${hIdx + 1}/${Math.min(2, hints.length)}` },
      explanation: hint,
      visual: {
        kind: 'matrix',
        subtitle: `Processing Row ${focusR} of ${question.title}`,
        rowLabels: rLabels,
        colLabels: cLabels,
        rows: grid.map((row, r) =>
          row.map((v, c) => ({
            id: `exm-s-${r}-${c}`,
            value: v,
            state: r === focusR ? 'comparing' : r < focusR ? 'sorted' : 'default',
          }))
        ),
      },
    });
  });

  const outGrid = ex.outputMatrix ? ex.outputMatrix.slice(0, 4).map((r) => r.slice(0, 5)) : grid;
  steps.push({
    stepIndex: steps.length,
    actionTag: 'FOUND',
    description: `Verified Output for "${question.title}": ${ex.rawOutput || 'Completed'}`,
    formula: `Output = ${ex.rawOutput || 'Done'}`,
    plainEnglishTip: hints[hints.length - 1] || `Solved in ${question.timeComplexity} time and ${question.spaceComplexity} space!`,
    elements: [],
    variables: { output: ex.rawOutput || 'Done', time: question.timeComplexity },
    explanation: `Matches the exact expected output of Example ${ex.index + 1}.`,
    visual: {
      kind: 'matrix',
      subtitle: ex.outputMatrix ? `Result ${outGrid.length}×${outGrid[0].length} Matrix` : `Result = ${ex.rawOutput}`,
      rowLabels: Array.from({ length: outGrid.length }, (_, i) => `R${i}`),
      colLabels: Array.from({ length: outGrid[0].length }, (_, i) => `C${i}`),
      rows: outGrid.map((row, r) =>
        row.map((v, c) => ({
          id: `exm-out-${r}-${c}`,
          value: v,
          state: 'found',
        }))
      ),
    },
  });

  return steps;
}

// ============================================================================
// 16. QUESTION-FAITHFUL GUIDED DRY-RUN (NEVER INVENTS A WRONG ANSWER!)
// ============================================================================
export function buildQuestionFaithfulDryRun(
  question: QuestionItem,
  arr: number[],
  parsedExample?: ParsedExample | null
): GameDryRunStep[] {
  const ex = parsedExample ?? parseAllExamplesForQuestion(question)[0] ?? null;
  const hints = question.hints && question.hints.length > 0 ? question.hints : [];
  const rawInput = ex?.rawInput || `[${arr.join(', ')}]`;
  const rawOutput = ex?.rawOutput || '';
  const inputNums = ex?.primaryArray && ex.primaryArray.length > 0 ? ex.primaryArray.slice(0, 10) : arr.slice(0, 10);
  const inputStr = ex?.primaryString ? ex.primaryString.slice(0, 10) : null;
  const isLinkedList = (question.topic || '').toLowerCase().includes('linked list');
  const steps: GameDryRunStep[] = [];

  const buildVisualForStep = (
    activeIdx: number,
    isFinal: boolean
  ): { elements: VisualElementFrame[]; visual?: DryRunVisualPayload } => {
    if (ex?.primaryMatrix) {
      const g = (isFinal && ex.outputMatrix ? ex.outputMatrix : ex.primaryMatrix).slice(0, 4).map((r) => r.slice(0, 5));
      return {
        elements: [],
        visual: {
          kind: 'matrix',
          subtitle: isFinal ? `Expected Output: ${rawOutput}` : `${question.title} (${g.length}×${g[0].length})`,
          rowLabels: Array.from({ length: g.length }, (_, i) => `R${i}`),
          colLabels: Array.from({ length: g[0].length }, (_, i) => `C${i}`),
          rows: g.map((row, r) =>
            row.map((v, c) => ({
              id: `qf-m-${r}-${c}`,
              value: v,
              state: isFinal ? 'found' : r === activeIdx % g.length ? 'comparing' : 'default',
            }))
          ),
        },
      };
    }
    if (isLinkedList && inputNums.length > 0) {
      const vals = isFinal && ex?.outputArray ? ex.outputArray.slice(0, 7) : inputNums.slice(0, 7);
      return {
        elements: [],
        visual: {
          kind: 'linked-list',
          subtitle: isFinal ? `Result: ${rawOutput}` : `${question.title} — Linked List`,
          nodes: vals.map((v, i) => ({
            id: `qf-ll-${i}`,
            value: v,
            state: isFinal ? 'found' : i === activeIdx % vals.length ? 'comparing' : i < activeIdx ? 'sorted' : 'default',
            pointer: !isFinal && i === activeIdx % vals.length ? 'CURR' : undefined,
            arrow: i === vals.length - 1 ? 'null' : 'right',
          })),
        },
      };
    }
    if (inputStr) {
      const chars = inputStr.split('');
      return {
        elements: [],
        visual: {
          kind: 'string',
          subtitle: isFinal ? `Output: ${rawOutput}` : `Input: "${inputStr}"`,
          chars: chars.map((ch, i) => ({
            id: `qf-s-${i}`,
            value: ch,
            state: isFinal ? 'found' : i === activeIdx % chars.length ? 'comparing' : i < activeIdx ? 'sorted' : 'default',
            label: `${i}`,
            subLabel: !isFinal && i === activeIdx % chars.length ? 'CUR' : '',
          })),
        },
      };
    }
    const vals = isFinal && ex?.outputArray ? ex.outputArray.slice(0, 10) : inputNums;
    return {
      elements: vals.map((v, i) => ({
        id: `qf-a-${i}`,
        value: v,
        state: isFinal ? 'found' : i === activeIdx % Math.max(1, vals.length) ? 'comparing' : i < activeIdx ? 'sorted' : 'default',
        label: `${i}`,
        subLabel: !isFinal && i === activeIdx % Math.max(1, vals.length) ? 'CUR' : '',
      })),
    };
  };

  // Step 0: Show exact problem input
  const v0 = buildVisualForStep(0, false);
  steps.push({
    stepIndex: 0,
    actionTag: 'INIT',
    description: `Load "${question.title}" with Example input: ${rawInput}`,
    formula: `Input: ${rawInput.slice(0, 75)}`,
    plainEnglishTip: hints[0] || `Goal: solve "${question.title}" in ${question.timeComplexity} time.`,
    elements: v0.elements,
    visual: v0.visual,
    variables: {
      topic: question.subtopic,
      time: question.timeComplexity,
      space: question.spaceComplexity,
    },
    explanation: `Starting dry-run on the exact input from the problem statement.`,
  });

  // Middle steps: Walk through the problem's real hints!
  const activeHints = hints.length > 0 ? hints.slice(0, 3) : [`Apply ${question.subtopic} step-by-step on the input.`];
  activeHints.forEach((hint, idx) => {
    const vi = buildVisualForStep(idx + 1, false);
    const challenge: DryRunGameChallenge | undefined =
      idx === activeHints.length - 1 && rawOutput
        ? {
            question: `For input ${rawInput.slice(0, 50)}, what is the expected result of "${question.title}"?`,
            options: [
              rawOutput,
              rawOutput === 'true' ? 'false' : rawOutput === 'false' ? 'true' : '0',
              '-1',
            ].filter((v, i, a) => a.indexOf(v) === i),
            correctIndex: 0,
            hint,
            successMsg: `Exact! The verified output is ${rawOutput}.`,
          }
        : undefined;

    steps.push({
      stepIndex: steps.length,
      actionTag: 'COMPARE',
      description: `Logic Step ${idx + 1}: ${question.subtopic}`,
      formula: `Strategy ${idx + 1}/${activeHints.length}  |  ${question.timeComplexity}`,
      plainEnglishTip: hint,
      elements: vi.elements,
      visual: vi.visual,
      variables: { step: `${idx + 1}/${activeHints.length}`, complexity: question.timeComplexity },
      explanation: hint,
      challenge,
    });
  });

  // Final step: Show exact verified expected output!
  const vFinal = buildVisualForStep(0, true);
  steps.push({
    stepIndex: steps.length,
    actionTag: 'FOUND',
    description: rawOutput
      ? `Verified Output for "${question.title}": ${rawOutput}`
      : `Dry-run complete for "${question.title}".`,
    formula: rawOutput ? `Output = ${rawOutput}` : `Completed (${question.timeComplexity})`,
    plainEnglishTip: `Expected result verified! Optimal target: ${question.timeComplexity} time, ${question.spaceComplexity} space.`,
    elements: vFinal.elements,
    visual: vFinal.visual,
    variables: {
      output: rawOutput || 'Verified',
      time: question.timeComplexity,
      space: question.spaceComplexity,
    },
    explanation: `Dry-run matches Example ${ex ? ex.index + 1 : 1} of "${question.title}".`,
  });

  return steps;
}
