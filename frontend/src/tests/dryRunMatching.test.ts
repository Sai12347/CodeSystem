import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import path from 'node:path';
import {
  generateDynamicDryRun,
  getAvailableTestCasesForQuestion,
} from '../engine/core/dynamicTestCaseDryRun';
import { QuestionItem } from '../data/questionBank';

const makeQ = (title: string, subtopic = 'Traversal', topic = 'Arrays'): QuestionItem =>
  ({
    id: 'test_q',
    slug: 'test-q',
    number: 1,
    title,
    topic,
    subtopic,
    difficulty: 'Easy',
    companyTag: 'Google',
    description: '',
    examples: [],
    constraints: [],
    hints: [],
    starterCode: { java: '', python: '' },
    timeComplexity: 'O(n)',
    spaceComplexity: 'O(1)',
    sampleArray: [],
    animationSteps: [],
  }) as unknown as QuestionItem;

describe('Dynamic Dry-Run Question Matching', () => {
  it('matches Find Maximum and Minimum Element in Array by tracking BOTH min and max', () => {
    const steps = generateDynamicDryRun(
      makeQ('Find Maximum and Minimum Element in Array'),
      [12, 4, 19, 1, 23, 8]
    );
    const last = steps[steps.length - 1];
    expect(last.variables.min).toBe(1);
    expect(last.variables.max).toBe(23);
    const foundLabels = last.elements.filter((e) => e.state === 'found').map((e) => e.subLabel);
    expect(foundLabels).toContain('★ MIN');
    expect(foundLabels).toContain('★ MAX');
  });

  it('matches Reverse an Array In-Place by reversing the tiles', () => {
    const steps = generateDynamicDryRun(makeQ('Reverse an Array In-Place'), [1, 2, 3, 4, 5]);
    const last = steps[steps.length - 1];
    expect(last.elements.map((e) => e.value)).toEqual([5, 4, 3, 2, 1]);
  });

  it('matches Move Zeroes by packing non-zeroes left and zeroes right', () => {
    const steps = generateDynamicDryRun(makeQ('Move Zeroes'), [0, 1, 0, 3, 12]);
    const last = steps[steps.length - 1];
    expect(last.elements.map((e) => e.value)).toEqual([1, 3, 12, 0, 0]);
  });

  it('matches Best Time to Buy and Sell Stock with accurate maxProfit', () => {
    const steps = generateDynamicDryRun(
      makeQ('Best Time to Buy and Sell Stock'),
      [7, 1, 5, 3, 6, 4]
    );
    const last = steps[steps.length - 1];
    expect(last.variables.maxProfit).toBe('$5');
  });

  it('matches Majority Element via Boyer-Moore Voting', () => {
    const steps = generateDynamicDryRun(makeQ('Majority Element'), [2, 2, 1, 1, 1, 2, 2]);
    const last = steps[steps.length - 1];
    expect(last.variables.majorityElement).toBe(2);
  });

  it('matches Two Sum via HashMap preserving original indices', () => {
    const steps = generateDynamicDryRun(makeQ('Two Sum'), [11, 2, 15, 7], 9);
    const last = steps[steps.length - 1];
    expect(last.actionTag).toBe('FOUND');
    expect(last.formula).toContain('[1, 3]');
  });

  it('matches Running Sum of 1D Array with cumulative prefix sums', () => {
    const steps = generateDynamicDryRun(
      makeQ('Running Sum of 1D Array', '1D Prefix Sum', 'Prefix Sums'),
      [1, 2, 3, 4]
    );
    const last = steps[steps.length - 1];
    expect(last.elements.map((e) => e.value)).toEqual([1, 3, 6, 10]);
  });

  it('renders a real 2D Triangle pyramid for Pascal Triangle problems', () => {
    const steps = generateDynamicDryRun(makeQ("Pascal's Triangle II", 'Traversal', 'Arrays'), [1, 2, 3, 4, 5]);
    const last = steps[steps.length - 1];
    expect(last.visual?.kind).toBe('triangle');
    if (last.visual?.kind === 'triangle') {
      expect(last.visual.rows).toHaveLength(5);
      expect(last.visual.rows[4].map((c) => c.value)).toEqual([1, 4, 6, 4, 1]);
    }
  });

  it('renders a real 2D Square Matrix for Rotate Image and Spiral Matrix', () => {
    const rotSteps = generateDynamicDryRun(makeQ('Rotate Image', 'Matrices', 'Matrices'), [1, 2, 3, 4, 5, 6, 7, 8, 9]);
    const lastRot = rotSteps[rotSteps.length - 1];
    expect(lastRot.visual?.kind).toBe('matrix');
    if (lastRot.visual?.kind === 'matrix') {
      expect(lastRot.visual.rows.map((r) => r.map((c) => c.value))).toEqual([
        [7, 4, 1],
        [8, 5, 2],
        [9, 6, 3],
      ]);
    }

    const dpSteps = generateDynamicDryRun(makeQ('Unique Paths', '2D DP', 'DP-2D'), [1, 2, 3]);
    const lastDp = dpSteps[dpSteps.length - 1];
    expect(lastDp.visual?.kind).toBe('matrix');
    if (lastDp.visual?.kind === 'matrix') {
      expect(lastDp.visual.rows[2][3].value).toBe(10);
    }
  });

  it('renders Linked List, Stack, Queue, Tree, and String visual shapes accurately', () => {
    const ll = generateDynamicDryRun(makeQ('Reverse Linked List', 'Pointers', 'Linked Lists'), [1, 2, 3, 4]);
    expect(ll[0].visual?.kind).toBe('linked-list');

    const st = generateDynamicDryRun(makeQ('Valid Parentheses', 'Valid Parentheses', 'Stacks'), [1, 2, 3]);
    expect(st[0].visual?.kind).toBe('stack');

    const q = generateDynamicDryRun(makeQ('Design Circular Queue', 'Queue', 'Queues & Deques'), [10, 20, 30]);
    expect(q[0].visual?.kind).toBe('queue');

    const tr = generateDynamicDryRun(makeQ('Binary Tree Inorder Traversal', 'DFS', 'Binary Trees'), [15, 8, 23, 4, 12, 19, 30]);
    expect(tr[0].visual?.kind).toBe('tree');

    const str = generateDynamicDryRun(makeQ('Valid Palindrome', 'Two Pointers', 'Strings'), [1, 2, 3]);
    expect(str[0].visual?.kind).toBe('string');
  });

  it('matches Merge Sorted Array and Pascal Triangle II using their real problem examples', () => {
    const arraysPath = path.resolve(__dirname, '../data/problems/arrays.json');
    const arrayProblems: QuestionItem[] = JSON.parse(fs.readFileSync(arraysPath, 'utf8'));

    const mergeQ = arrayProblems.find((q) => q.title === 'Merge Sorted Array')!;
    const mergeCases = getAvailableTestCasesForQuestion(mergeQ);
    const mergeSteps = generateDynamicDryRun(mergeQ, mergeCases[0].array, mergeCases[0].target, mergeCases[0].parsedExample);
    expect(mergeSteps[mergeSteps.length - 1].elements.map((e) => e.value)).toEqual([1, 2, 2, 3, 5, 6]);

    const pascalQ = arrayProblems.find((q) => q.title === "Pascal's Triangle II")!;
    const pascalCases = getAvailableTestCasesForQuestion(pascalQ);
    const pascalSteps = generateDynamicDryRun(pascalQ, pascalCases[0].array, pascalCases[0].target, pascalCases[0].parsedExample);
    const lastPascal = pascalSteps[pascalSteps.length - 1];
    expect(lastPascal.visual?.kind).toBe('triangle');
    if (lastPascal.visual?.kind === 'triangle') {
      expect(lastPascal.visual.rows[3].map((c) => c.value)).toEqual([1, 3, 3, 1]);
    }
  });

  it('generates valid, non-crashing, shape-accurate dry-runs across ALL 1,580 questions', () => {
    const dir = path.resolve(__dirname, '../data/problems');
    const files = fs.readdirSync(dir).filter((f: string) => f.endsWith('.json'));
    let checked = 0;

    for (const file of files) {
      const questions: QuestionItem[] = JSON.parse(fs.readFileSync(path.join(dir, file), 'utf8'));
      for (const q of questions) {
        const cases = getAvailableTestCasesForQuestion(q);
        expect(cases.length).toBeGreaterThan(0);
        const tc = cases[0];
        const steps = generateDynamicDryRun(q, tc.array, tc.target, tc.parsedExample);
        expect(steps.length).toBeGreaterThan(0);
        expect(steps[0].formula.length).toBeGreaterThan(0);
        expect(steps[0].plainEnglishTip.length).toBeGreaterThan(0);

        if (file === 'matrices.json') {
          expect(steps[0].visual?.kind).toBe('matrix');
        }
        checked++;
      }
    }

    expect(checked).toBeGreaterThan(1500);
  });
});
