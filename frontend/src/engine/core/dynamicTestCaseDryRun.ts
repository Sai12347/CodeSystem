/**
 * Dynamic Test Case Dry-Run Engine
 * Generates accurate, question-matched game-ready step-by-step animation frames,
 * live formulas, plain-English tips, and interactive decision challenges.
 */

import { QuestionItem, QuestionAnimationStep } from '../../data/questionBank';
import {
  DryRunVisualPayload,
  generateMultiShapeDryRun,
  detectVisualShapeLabel,
  buildQuestionFaithfulDryRun,
} from './multiShapeDryRun';
import { ParsedExample, parseAllExamplesForQuestion } from './exampleParser';

export { detectVisualShapeLabel };
export type { DryRunVisualPayload, ParsedExample };

export interface PredefinedTestCase {
  label: string;
  description: string;
  array: number[];
  target?: number;
  rawInputPreview?: string;
  parsedExample?: ParsedExample;
}

export type DryRunActionTag =
  | 'INIT'
  | 'COMPARE'
  | 'MOVE'
  | 'UPDATE'
  | 'SWAP'
  | 'WINDOW'
  | 'FOUND'
  | 'COMPLETE';

export interface DryRunGameChallenge {
  question: string;
  options: string[];
  correctIndex: number;
  hint: string;
  successMsg: string;
}

export interface GameDryRunStep extends QuestionAnimationStep {
  actionTag: DryRunActionTag;
  formula: string;
  plainEnglishTip: string;
  challenge?: DryRunGameChallenge;
  visual?: DryRunVisualPayload;
}

/**
 * Returns curated test cases tailored to the specific question so edge cases make sense
 */
export function getAvailableTestCasesForQuestion(question: QuestionItem): PredefinedTestCase[] {
  const parsedExamples = parseAllExamplesForQuestion(question);
  const cases: PredefinedTestCase[] = [];

  // 1. Always include the question's REAL examples first!
  parsedExamples.slice(0, 3).forEach((ex, idx) => {
    const fallbackArr =
      ex.primaryArray.length > 0
        ? ex.primaryArray
        : ex.primaryMatrix
        ? ex.primaryMatrix.flat().map((v) => (typeof v === 'number' ? v : Number(v) || 1)).slice(0, 9)
        : [1, 2, 3, 4, 5];

    cases.push({
      label: idx === 0 ? 'Example 1 (From Problem)' : `Example ${idx + 1} (From Problem)`,
      description: ex.rawOutput ? `Expected output: ${ex.rawOutput}` : 'Official problem example',
      array: fallbackArr,
      target: ex.target,
      rawInputPreview: ex.rawInput,
      parsedExample: ex,
    });
  });

  const base =
    cases[0]?.array && cases[0].array.length > 0
      ? cases[0].array
      : question.sampleArray && question.sampleArray.length > 0
      ? question.sampleArray
      : [12, 4, 19, 8, 23, 15, 42];

  if (cases.length < 4) {
    cases.push({
      label: 'Edge Case: Minimal Input',
      description: 'Small boundary with 2 elements',
      array: [base[0] ?? 5, base[1] ?? 10],
      target: (base[0] ?? 5) + (base[1] ?? 10),
    });
  }
  if (cases.length < 4) {
    cases.push({
      label: 'Edge Case: Negatives & Zero',
      description: 'Mixed signed numbers testing boundary logic',
      array: [-7, 0, 4, -2, 9, 3, -5],
      target: 2,
    });
  }

  return cases;
}

/**
 * Generates an automatic randomized test case
 */
export function generateAutomaticSystemTestCase(size: number = 7): { array: number[]; target: number } {
  const arr = Array.from({ length: size }, () => Math.floor(Math.random() * 45) + 2);
  const target = arr[Math.floor(Math.random() * arr.length)];
  return { array: arr, target };
}

/**
 * Parses a comma or space-separated user input string into an array of numbers
 */
export function parseUserTestCaseString(inputStr: string): number[] {
  const cleaned = inputStr
    .replace(/[\[\]]/g, '')
    .split(/[, \t]+/)
    .map((s) => s.trim())
    .filter((s) => s.length > 0)
    .map(Number);

  if (cleaned.some(isNaN)) {
    throw new Error('Input contains invalid non-numeric tokens.');
  }
  if (cleaned.length === 0) {
    throw new Error('Please enter at least one number.');
  }
  return cleaned;
}

/**
 * Dynamic Game Dry-Run Step Generator matched to each problem's actual algorithm
 */
export function generateDynamicDryRun(
  question: QuestionItem,
  arr: number[],
  customTarget?: number,
  parsedExample?: ParsedExample | null
): GameDryRunStep[] {
  const effectiveExample = parsedExample !== undefined ? parsedExample : parseAllExamplesForQuestion(question)[0] ?? null;

  // Check true-shape generators first (2D Matrix, Triangle, Linked List, Stack, Queue, Tree, String, etc.)
  const multiShapeSteps = generateMultiShapeDryRun(question, arr, customTarget, effectiveExample);
  if (multiShapeSteps && multiShapeSteps.length > 0) {
    return multiShapeSteps;
  }

  const n = arr.length;
  const subtopic = (question.subtopic || '').toLowerCase();
  const title = (question.title || '').toLowerCase();
  const topic = (question.topic || '').toLowerCase();

  // =========================================================================
  // 1. FIND MAXIMUM AND MINIMUM ELEMENT IN ARRAY
  // =========================================================================
  if (
    (title.includes('maximum') && title.includes('minimum')) ||
    (title.includes('max') && title.includes('min') && !title.includes('stack') && !title.includes('subarray'))
  ) {
    const steps: GameDryRunStep[] = [];
    let minVal = arr[0];
    let maxVal = arr[0];
    let minIdx = 0;
    let maxIdx = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Start with the first tile arr[0] = ${arr[0]} as both MIN and MAX.`,
      formula: `min = ${minVal},  max = ${maxVal}`,
      plainEnglishTip: 'We track BOTH the smallest (MIN) and largest (MAX) value at the same time in a single pass!',
      elements: arr.map((v, i) => ({
        id: `mm-${i}`,
        value: v,
        state: i === 0 ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'MIN/MAX' : '',
      })),
      variables: { i: 0, min: minVal, max: maxVal },
      explanation: `Initialize min = arr[0] (${minVal}) and max = arr[0] (${maxVal}).`,
    });

    for (let i = 1; i < n; i++) {
      const val = arr[i];
      const prevMin = minVal;
      const prevMax = maxVal;
      const isNewMin = val < minVal;
      const isNewMax = val > maxVal;

      if (isNewMin) {
        minVal = val;
        minIdx = i;
      }
      if (isNewMax) {
        maxVal = val;
        maxIdx = i;
      }

      const challenge: DryRunGameChallenge | undefined =
        i <= 4
          ? {
              question: `Checking arr[${i}] = ${val}. Current MIN = ${prevMin}, MAX = ${prevMax}. What updates?`,
              options: [
                `Update MIN to ${val} (${val} < ${prevMin})`,
                `Update MAX to ${val} (${val} > ${prevMax})`,
                `Keep both MIN (${prevMin}) & MAX (${prevMax})`,
              ],
              correctIndex: isNewMin ? 0 : isNewMax ? 1 : 2,
              hint: `Compare ${val} against MIN (${prevMin}) and MAX (${prevMax}).`,
              successMsg: isNewMin
                ? `New MIN! ${val} is smaller than ${prevMin}.`
                : isNewMax
                ? `New MAX! ${val} is larger than ${prevMax}.`
                : `Right! ${val} sits between ${prevMin} and ${prevMax}, so both stay unchanged.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: isNewMin || isNewMax ? 'UPDATE' : 'COMPARE',
        description: isNewMin
          ? `New MIN found! arr[${i}] (${val}) < ${prevMin}.`
          : isNewMax
          ? `New MAX found! arr[${i}] (${val}) > ${prevMax}.`
          : `arr[${i}] (${val}) is between MIN (${minVal}) and MAX (${maxVal}) — no change.`,
        formula: isNewMin
          ? `${val} < min (${prevMin})  →  min = ${val}, max = ${maxVal}`
          : isNewMax
          ? `${val} > max (${prevMax})  →  min = ${minVal}, max = ${val}`
          : `${minVal} ≤ ${val} ≤ ${maxVal}  →  keep min = ${minVal}, max = ${maxVal}`,
        plainEnglishTip: isNewMin
          ? `${val} is smaller than our current MIN (${prevMin}), so MIN moves to index ${i}!`
          : isNewMax
          ? `${val} is bigger than our current MAX (${prevMax}), so MAX moves to index ${i}!`
          : `${val} doesn't beat MIN or MAX, so we keep scanning right.`,
        elements: arr.map((v, idx) => ({
          id: `mm-${idx}`,
          value: v,
          state:
            idx === i
              ? isNewMin || isNewMax
                ? 'swapping'
                : 'comparing'
              : idx === minIdx || idx === maxIdx
              ? 'active'
              : idx < i
              ? 'eliminated'
              : 'default',
          label: `${idx}`,
          subLabel:
            idx === minIdx && idx === maxIdx
              ? 'MIN/MAX'
              : idx === minIdx
              ? 'MIN'
              : idx === maxIdx
              ? 'MAX'
              : idx === i
              ? 'SCAN'
              : '',
        })),
        variables: { i, 'arr[i]': val, min: minVal, max: maxVal },
        explanation: `After index ${i}: min = ${minVal} (index ${minIdx}), max = ${maxVal} (index ${maxIdx}).`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Done! Minimum = ${minVal} (index ${minIdx}) and Maximum = ${maxVal} (index ${maxIdx}).`,
      formula: `Result: MIN = ${minVal},  MAX = ${maxVal}  |  O(n) time`,
      plainEnglishTip: 'Found BOTH the minimum and maximum in just one single pass through the array!',
      elements: arr.map((v, i) => ({
        id: `mm-${i}`,
        value: v,
        state: i === minIdx || i === maxIdx ? 'found' : 'sorted',
        label: `${i}`,
        subLabel:
          i === minIdx && i === maxIdx
            ? '★ MIN/MAX'
            : i === minIdx
            ? '★ MIN'
            : i === maxIdx
            ? '★ MAX'
            : '',
      })),
      variables: { min: minVal, max: maxVal, minIdx, maxIdx },
      explanation: `Minimum and maximum elements are both highlighted in green.`,
    });

    return steps;
  }

  // =========================================================================
  // 2. REVERSE AN ARRAY IN-PLACE
  // =========================================================================
  if (title.includes('reverse') && !title.includes('polish') && !title.includes('linked')) {
    const steps: GameDryRunStep[] = [];
    const items = arr.map((val, idx) => ({ id: `rev-tile-${idx}`, val }));
    let left = 0;
    let right = items.length - 1;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Place pointer L at start (0) and R at end (${right}).`,
      formula: `left = 0 (${items[0].val}),  right = ${right} (${items[right].val})`,
      plainEnglishTip: 'To reverse in-place with O(1) space, swap the outer pair (L & R) and walk inward!',
      elements: items.map((it, i) => ({
        id: it.id,
        value: it.val,
        state: i === left || i === right ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === left ? 'L' : i === right ? 'R' : '',
      })),
      variables: { left, right },
      explanation: `We will repeatedly swap arr[left] with arr[right] until left meets right.`,
    });

    let stepNum = 0;
    while (left < right) {
      stepNum++;
      const a = items[left].val;
      const b = items[right].val;
      const lIdx = left;
      const rIdx = right;

      // Perform actual swap so Framer Motion animates the tiles flying across!
      const tmp = items[left];
      items[left] = items[right];
      items[right] = tmp;

      const challenge: DryRunGameChallenge | undefined =
        stepNum <= 3
          ? {
              question: `We are swapping arr[${lIdx}] (${a}) with arr[${rIdx}] (${b}). Where do L and R move next?`,
              options: [
                `L moves right (${lIdx + 1}), R moves left (${rIdx - 1})`,
                `Only L moves right`,
                `Only R moves left`,
              ],
              correctIndex: 0,
              hint: 'Both ends are done after swapping, so BOTH pointers step inward by 1!',
              successMsg: `Swapped ${a} ↔ ${b}! Now L=${lIdx + 1} and R=${rIdx - 1} step inward.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: 'SWAP',
        description: `Swap arr[${lIdx}] (${a}) ↔ arr[${rIdx}] (${b}), then move pointers inward.`,
        formula: `swap(arr[${lIdx}], arr[${rIdx}])  →  ${a} ↔ ${b}`,
        plainEnglishTip: `Outer tiles ${a} and ${b} trade spots and are now in their final reversed positions!`,
        elements: items.map((it, i) => ({
          id: it.id,
          value: it.val,
          state:
            i === lIdx || i === rIdx
              ? 'swapping'
              : i < lIdx || i > rIdx
              ? 'sorted'
              : 'default',
          label: `${i}`,
          subLabel: i === lIdx ? 'L' : i === rIdx ? 'R' : '',
        })),
        variables: { left: lIdx, right: rIdx, swapped: `${a} ↔ ${b}` },
        explanation: `Swapped index ${lIdx} and ${rIdx} in O(1) space.`,
        challenge,
      });

      left++;
      right--;
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Pointers met (L ≥ R)! Array is completely reversed in-place.`,
      formula: `Reversed = [${items.map((x) => x.val).join(', ')}]`,
      plainEnglishTip: 'Every pair traded places — zero extra arrays needed!',
      elements: items.map((it, i) => ({
        id: it.id,
        value: it.val,
        state: 'found',
        label: `${i}`,
      })),
      variables: { status: 'REVERSED', space: 'O(1)' },
      explanation: `Array reversed in-place in O(n/2) = O(n) time.`,
    });

    return steps;
  }

  // =========================================================================
  // 3. MOVE ZEROES
  // =========================================================================
  if (title.includes('move zero')) {
    const steps: GameDryRunStep[] = [];
    const items = arr.map((val, idx) => ({ id: `mz-${idx}`, val }));
    let write = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Use Write (W) for next non-zero slot and Read (R) to scan.`,
      formula: `write = 0,  read = 0`,
      plainEnglishTip: 'Whenever Read finds a NON-ZERO tile, swap it to the Write spot so all zeroes naturally drift right!',
      elements: items.map((it, i) => ({
        id: it.id,
        value: it.val,
        state: i === 0 ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'W/R' : '',
      })),
      variables: { write: 0, read: 0 },
      explanation: `Both write and read pointers start at index 0.`,
    });

    for (let read = 0; read < items.length; read++) {
      const val = items[read].val;
      const isNonZero = val !== 0;
      const wBefore = write;

      const challenge: DryRunGameChallenge | undefined =
        read <= 3
          ? {
              question: `Read pointer is at arr[${read}] = ${val} (Write slot W = ${wBefore}). What do we do?`,
              options: [
                `Non-zero! Place at W (${wBefore}) & advance W`,
                `It's 0! Skip it and leave W at ${wBefore}`,
              ],
              correctIndex: isNonZero ? 0 : 1,
              hint: `Only non-zero numbers get moved forward to the Write pointer W.`,
              successMsg: isNonZero
                ? `Nice! ${val} moves to slot ${wBefore} and W advances to ${wBefore + 1}.`
                : `Correct! Skip 0 so the next non-zero can take slot ${wBefore}.`,
            }
          : undefined;

      if (isNonZero) {
        if (write !== read) {
          const tmp = items[write];
          items[write] = items[read];
          items[read] = tmp;
        }
        write++;
      }

      steps.push({
        stepIndex: steps.length,
        actionTag: isNonZero ? (wBefore !== read ? 'SWAP' : 'UPDATE') : 'COMPARE',
        description: isNonZero
          ? wBefore !== read
            ? `Found non-zero ${val} at index ${read} → swap into write slot ${wBefore}!`
            : `arr[${read}] = ${val} is non-zero → keep at slot ${wBefore}, advance W.`
          : `arr[${read}] = 0 → skip it, keep write slot at ${wBefore}.`,
        formula: isNonZero
          ? `arr[${read}] (${val}) ≠ 0  →  swap(W=${wBefore}, R=${read}), W++`
          : `arr[${read}] == 0  →  skip (W stays ${wBefore})`,
        plainEnglishTip: isNonZero
          ? `Non-zero tile ${val} gets packed cleanly to the front at index ${wBefore}!`
          : `Zero stays behind — the next non-zero tile will jump ahead of it!`,
        elements: items.map((it, i) => ({
          id: it.id,
          value: it.val,
          state:
            i === wBefore && isNonZero
              ? wBefore !== read
                ? 'swapping'
                : 'sorted'
              : i === read && !isNonZero
              ? 'eliminated'
              : i < write
              ? 'sorted'
              : 'default',
          label: `${i}`,
          subLabel:
            i === write && i === read
              ? 'W/R'
              : i === write
              ? 'W'
              : i === read
              ? 'R'
              : '',
        })),
        variables: { read, write, 'arr[read]': val },
        explanation: `Non-zero elements occupy indices [0..${Math.max(0, write - 1)}].`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `All non-zeroes packed left in original order, zeroes pushed to the end!`,
      formula: `Result = [${items.map((x) => x.val).join(', ')}]`,
      plainEnglishTip: 'Done in one pass with O(1) extra memory — relative order preserved!',
      elements: items.map((it, i) => ({
        id: it.id,
        value: it.val,
        state: it.val === 0 ? 'eliminated' : 'found',
        label: `${i}`,
      })),
      variables: { nonZeroCount: write, status: 'DONE' },
      explanation: `All zeroes are now at the right end of the array.`,
    });

    return steps;
  }

  // =========================================================================
  // 4. BEST TIME TO BUY AND SELL STOCK
  // =========================================================================
  if (title.includes('buy and sell stock') || title.includes('stock')) {
    const steps: GameDryRunStep[] = [];
    let minPrice = arr[0];
    let buyDay = 0;
    let maxProfit = 0;
    let bestBuyDay = 0;
    let bestSellDay = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Day 0 price is $${arr[0]}. Track cheapest BUY price & highest SELL profit.`,
      formula: `minPrice = $${minPrice} (Day 0),  maxProfit = $0`,
      plainEnglishTip: 'To maximize profit, always remember the cheapest price seen BEFORE today, and check today’s profit!',
      elements: arr.map((v, i) => ({
        id: `st-${i}`,
        value: v,
        state: i === 0 ? 'active' : 'default',
        label: `D${i}`,
        subLabel: i === 0 ? 'BUY' : '',
      })),
      variables: { day: 0, minPrice, maxProfit: 0 },
      explanation: `Start with Day 0 ($${arr[0]}) as our lowest buy price.`,
    });

    for (let day = 1; day < n; day++) {
      const price = arr[day];
      const prevMin = minPrice;
      const prevProfit = maxProfit;
      const profitToday = price - minPrice;
      const isNewBuy = price < minPrice;
      const isNewProfit = !isNewBuy && profitToday > maxProfit;

      if (isNewBuy) {
        minPrice = price;
        buyDay = day;
      } else if (isNewProfit) {
        maxProfit = profitToday;
        bestBuyDay = buyDay;
        bestSellDay = day;
      }

      const challenge: DryRunGameChallenge | undefined =
        day <= 4
          ? {
              question: `Day ${day} price is $${price}. Cheapest BUY so far is $${prevMin}, best profit is $${prevProfit}. What happens?`,
              options: [
                `New cheapest BUY day ($${price} < $${prevMin})`,
                `New best SELL profit ($${price} - $${prevMin} = $${profitToday})`,
                `Skip — neither cheaper nor more profitable`,
              ],
              correctIndex: isNewBuy ? 0 : isNewProfit ? 1 : 2,
              hint: `First check if $${price} < $${prevMin}; otherwise check if $${price} - $${prevMin} beats $${prevProfit}.`,
              successMsg: isNewBuy
                ? `Great eye! Buying at $${price} gives better future profit.`
                : isNewProfit
                ? `Cha-ching! Selling on Day ${day} makes $${profitToday} profit!`
                : `Correct! Hold steady and check the next day.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: isNewProfit ? 'FOUND' : isNewBuy ? 'UPDATE' : 'COMPARE',
        description: isNewBuy
          ? `Day ${day}: Price dropped to $${price} — new cheapest BUY day!`
          : isNewProfit
          ? `Day ${day}: Sell at $${price} for $${profitToday} profit (new record)!`
          : `Day ${day}: Price $${price} → profit $${profitToday} doesn't beat $${maxProfit}.`,
        formula: isNewBuy
          ? `$${price} < minPrice ($${prevMin})  →  BUY = $${price}`
          : `profit = $${price} - $${minPrice} = $${profitToday}  |  maxProfit = $${maxProfit}`,
        plainEnglishTip: isNewBuy
          ? `Found a lower price ($${price}) — update our BUY day for bigger profits ahead!`
          : isNewProfit
          ? `Buy at $${minPrice}, sell at $${price} = $${profitToday} profit — new best!`
          : `Not better than our $${maxProfit} profit, keep scanning.`,
        elements: arr.map((v, i) => ({
          id: `st-${i}`,
          value: v,
          state:
            i === day
              ? isNewProfit
                ? 'found'
                : isNewBuy
                ? 'swapping'
                : 'comparing'
              : i === buyDay
              ? 'active'
              : i < day
              ? 'eliminated'
              : 'default',
          label: `D${i}`,
          subLabel:
            i === buyDay
              ? 'BUY'
              : i === day
              ? isNewProfit
                ? 'SELL!'
                : 'TODAY'
              : '',
        })),
        variables: { day, price: `$${price}`, minPrice: `$${minPrice}`, maxProfit: `$${maxProfit}` },
        explanation: `Cheapest buy is $${minPrice} (Day ${buyDay}); best profit is $${maxProfit}.`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description:
        maxProfit > 0
          ? `Best trade: Buy Day ${bestBuyDay} ($${arr[bestBuyDay]}) → Sell Day ${bestSellDay} ($${arr[bestSellDay]}) = $${maxProfit} profit!`
          : `Prices never rose — best action is no trade ($0 profit).`,
      formula: `Max Profit = $${maxProfit}`,
      plainEnglishTip: 'Solved in one single pass — O(n) time, O(1) space!',
      elements: arr.map((v, i) => ({
        id: `st-${i}`,
        value: v,
        state:
          maxProfit > 0 && (i === bestBuyDay || i === bestSellDay)
            ? 'found'
            : 'sorted',
        label: `D${i}`,
        subLabel:
          maxProfit > 0 && i === bestBuyDay
            ? '★ BUY'
            : maxProfit > 0 && i === bestSellDay
            ? '★ SELL'
            : '',
      })),
      variables: { maxProfit: `$${maxProfit}`, buyDay: bestBuyDay, sellDay: bestSellDay },
      explanation: `Optimal buy and sell days highlighted.`,
    });

    return steps;
  }

  // =========================================================================
  // 5. MAJORITY ELEMENT (BOYER-MOORE VOTING)
  // =========================================================================
  if (title.includes('majority element')) {
    const steps: GameDryRunStep[] = [];
    let candidate = arr[0];
    let count = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Boyer-Moore Voting: start with count = 0 and find the majority element.`,
      formula: `candidate = none,  count = 0`,
      plainEnglishTip: 'Think of an election: same value adds +1 vote, different value cancels -1 vote. The majority always survives!',
      elements: arr.map((v, i) => ({
        id: `mj-${i}`,
        value: v,
        state: 'default',
        label: `${i}`,
      })),
      variables: { candidate: 'none', count: 0 },
      explanation: `Whenever count hits 0, the current tile becomes the new candidate.`,
    });

    for (let i = 0; i < n; i++) {
      const val = arr[i];
      const switched = count === 0;
      if (switched) candidate = val;
      const same = val === candidate;
      const prevCount = count;
      count += same ? 1 : -1;

      const challenge: DryRunGameChallenge | undefined =
        i > 0 && i <= 4
          ? {
              question: `Tile arr[${i}] = ${val}. Current candidate = ${candidate}, count = ${prevCount}. What happens to count?`,
              options: [
                `Same as candidate → count + 1 (${prevCount + 1})`,
                `Different → count - 1 (${prevCount - 1})`,
                `Count was 0 → pick ${val} as new candidate (count = 1)`,
              ],
              correctIndex: switched ? 2 : same ? 0 : 1,
              hint: `If count == 0, switch candidate. Otherwise +1 if equal to candidate, -1 if different.`,
              successMsg: switched
                ? `Count was 0, so ${val} takes the lead with count = 1!`
                : same
                ? `Match! Vote count rises to ${count}.`
                : `Different value cancels 1 vote → count drops to ${count}.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: switched ? 'UPDATE' : same ? 'FOUND' : 'COMPARE',
        description: switched
          ? `Count was 0 → crown ${val} as new candidate (count = 1).`
          : same
          ? `arr[${i}] (${val}) == candidate (${candidate}) → vote +1 (count = ${count}).`
          : `arr[${i}] (${val}) ≠ candidate (${candidate}) → vote -1 (count = ${count}).`,
        formula: switched
          ? `count == 0  →  candidate = ${val}, count = 1`
          : same
          ? `${val} == ${candidate}  →  count = ${prevCount} + 1 = ${count}`
          : `${val} ≠ ${candidate}  →  count = ${prevCount} - 1 = ${count}`,
        plainEnglishTip: switched
          ? `Old candidate was cancelled out, so ${val} starts a fresh lead!`
          : same
          ? `Supporter found! ${candidate} gains +1 vote.`
          : `Opponent cancels 1 vote from ${candidate}.`,
        elements: arr.map((v, idx) => ({
          id: `mj-${idx}`,
          value: v,
          state:
            idx === i
              ? switched
                ? 'active'
                : same
                ? 'found'
                : 'swapping'
              : idx < i
              ? 'eliminated'
              : 'default',
          label: `${idx}`,
          subLabel: idx === i ? (switched ? 'NEW' : same ? '+1' : '-1') : '',
        })),
        variables: { i, 'arr[i]': val, candidate, count },
        explanation: `Current leading candidate is ${candidate} with balance ${count}.`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Election over! Majority Element is ${candidate}.`,
      formula: `Majority Element = ${candidate}  |  O(n) time, O(1) space`,
      plainEnglishTip: 'Because the majority appears > n/2 times, it can never be fully cancelled out!',
      elements: arr.map((v, i) => ({
        id: `mj-${i}`,
        value: v,
        state: v === candidate ? 'found' : 'eliminated',
        label: `${i}`,
        subLabel: v === candidate ? '★' : '',
      })),
      variables: { majorityElement: candidate },
      explanation: `All occurrences of ${candidate} are highlighted.`,
    });

    return steps;
  }

  // =========================================================================
  // 6. CONTAINS DUPLICATE (HASHSET)
  // =========================================================================
  if (title.includes('contains duplicate')) {
    const steps: GameDryRunStep[] = [];
    const seen = new Set<number>();
    let dupVal: number | null = null;
    let dupIdx = -1;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Start with an empty HashSet: seen = { }.`,
      formula: `seen = { }`,
      plainEnglishTip: 'Drop each number into a HashSet. The instant a number is ALREADY inside, we found a duplicate in O(1)!',
      elements: arr.map((v, i) => ({
        id: `cd-${i}`,
        value: v,
        state: 'default',
        label: `${i}`,
      })),
      variables: { seen: '{ }' },
      explanation: `HashSet lookup takes O(1) average time per element.`,
    });

    for (let i = 0; i < n; i++) {
      const val = arr[i];
      const alreadySeen = seen.has(val);
      const seenStr = `{ ${Array.from(seen).join(', ')} }`;

      const challenge: DryRunGameChallenge | undefined =
        i <= 4
          ? {
              question: `Checking arr[${i}] = ${val}. Current seen set = ${seenStr}. Is ${val} a duplicate?`,
              options: [
                `YES! ${val} is already in seen → return true`,
                `NO! Add ${val} to seen and keep scanning`,
              ],
              correctIndex: alreadySeen ? 0 : 1,
              hint: `Check if ${val} is inside ${seenStr}.`,
              successMsg: alreadySeen
                ? `Caught it! ${val} was already seen earlier!`
                : `Not seen yet — added ${val} to the HashSet.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: alreadySeen ? 'FOUND' : 'COMPARE',
        description: alreadySeen
          ? `DUPLICATE FOUND! ${val} is already in seen!`
          : `${val} is new → insert into seen set.`,
        formula: alreadySeen
          ? `${val} ∈ ${seenStr}  →  return TRUE!`
          : `${val} ∉ ${seenStr}  →  seen.add(${val})`,
        plainEnglishTip: alreadySeen
          ? `Instant O(1) catch! We can stop right here and return true.`
          : `First time seeing ${val}, so we save it in our HashSet.`,
        elements: arr.map((v, idx) => ({
          id: `cd-${idx}`,
          value: v,
          state:
            alreadySeen && v === val && idx <= i
              ? 'found'
              : idx === i
              ? 'comparing'
              : idx < i
              ? 'window'
              : 'default',
          label: `${idx}`,
          subLabel:
            alreadySeen && v === val && idx <= i
              ? 'DUP!'
              : idx === i
              ? 'CHECK'
              : '',
        })),
        variables: { i, 'arr[i]': val, seen: alreadySeen ? seenStr : `{ ${[...seen, val].join(', ')} }` },
        explanation: alreadySeen
          ? `Found duplicate value ${val} at index ${i}.`
          : `Added ${val} to seen set.`,
        challenge,
      });

      if (alreadySeen) {
        dupVal = val;
        dupIdx = i;
        break;
      }
      seen.add(val);
    }

    if (dupVal === null) {
      steps.push({
        stepIndex: steps.length,
        actionTag: 'COMPLETE',
        description: `Scanned all ${n} tiles — every element is unique! Return false.`,
        formula: `All ${n} values unique  →  return FALSE`,
        plainEnglishTip: 'No duplicates existed anywhere in the array.',
        elements: arr.map((v, i) => ({
          id: `cd-${i}`,
          value: v,
          state: 'sorted',
          label: `${i}`,
        })),
        variables: { result: 'false (All Unique)' },
        explanation: `Completed in O(n) time.`,
      });
    } else {
      void dupIdx;
    }

    return steps;
  }

  // =========================================================================
  // 7. REMOVE DUPLICATES FROM SORTED ARRAY
  // =========================================================================
  if (title.includes('remove duplicate')) {
    const sorted = [...arr].sort((a, b) => a - b);
    const steps: GameDryRunStep[] = [];
    let slow = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Sorted array ready. Slow pointer W = 0 holds the first unique tile (${sorted[0]}).`,
      formula: `W = 0 (unique count = 1)`,
      plainEnglishTip: 'Because duplicates are side-by-side in a sorted array, only copy a tile when it differs from arr[W]!',
      elements: sorted.map((v, i) => ({
        id: `rd-${i}`,
        value: v,
        state: i === 0 ? 'sorted' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'W' : '',
      })),
      variables: { W: 0, uniqueCount: 1 },
      explanation: `arr[0] is always unique.`,
    });

    for (let fast = 1; fast < sorted.length; fast++) {
      const isUnique = sorted[fast] !== sorted[slow];
      const prevW = slow;
      if (isUnique) {
        slow++;
        sorted[slow] = sorted[fast];
      }

      const challenge: DryRunGameChallenge | undefined =
        fast <= 4
          ? {
              question: `Fast pointer sees ${sorted[fast]}, last unique arr[W] is ${sorted[prevW]}. Keep or skip?`,
              options: [
                `New unique value! Move W forward & keep ${sorted[fast]}`,
                `Duplicate of ${sorted[prevW]}! Skip it`,
              ],
              correctIndex: isUnique ? 0 : 1,
              hint: `Compare ${sorted[fast]} with ${sorted[prevW]}.`,
              successMsg: isUnique
                ? `Unique! Packed ${sorted[fast]} at index ${slow}.`
                : `Skipped duplicate ${sorted[fast]}!`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: isUnique ? 'UPDATE' : 'COMPARE',
        description: isUnique
          ? `New unique value ${sorted[fast]} ≠ ${sorted[prevW]} → write to index ${slow}.`
          : `Duplicate ${sorted[fast]} == ${sorted[prevW]} → skip!`,
        formula: isUnique
          ? `arr[${fast}] (${sorted[fast]}) ≠ arr[${prevW}] (${sorted[prevW]})  →  W = ${slow}`
          : `arr[${fast}] (${sorted[fast]}) == arr[${prevW}]  →  skip`,
        plainEnglishTip: isUnique
          ? `Found a brand-new value (${sorted[fast]}) — compact it into slot ${slow}!`
          : `Already have ${sorted[fast]}, so ignore it and advance fast pointer.`,
        elements: sorted.map((v, i) => ({
          id: `rd-${i}`,
          value: v,
          state:
            i === fast
              ? isUnique
                ? 'active'
                : 'eliminated'
              : i <= slow
              ? 'sorted'
              : 'default',
          label: `${i}`,
          subLabel: i === slow ? 'W' : i === fast ? 'R' : '',
        })),
        variables: { W: slow, R: fast, uniqueCount: slow + 1 },
        explanation: `${slow + 1} unique elements compacted so far.`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Done! Found ${slow + 1} unique elements: [${sorted.slice(0, slow + 1).join(', ')}].`,
      formula: `k = ${slow + 1} unique elements`,
      plainEnglishTip: 'All unique values sit cleanly in the first k positions with O(1) extra space!',
      elements: sorted.map((v, i) => ({
        id: `rd-${i}`,
        value: v,
        state: i <= slow ? 'found' : 'eliminated',
        label: `${i}`,
      })),
      variables: { uniqueCount: slow + 1 },
      explanation: `Return k = ${slow + 1}.`,
    });

    return steps;
  }

  // =========================================================================
  // 8. PREFIX SUM / RUNNING SUM
  // =========================================================================
  if (
    subtopic.includes('prefix') ||
    topic.includes('prefix') ||
    title.includes('running sum') ||
    title.includes('prefix sum')
  ) {
    const steps: GameDryRunStep[] = [];
    const prefix = [...arr];

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Initialize running sum with arr[0] = ${prefix[0]}.`,
      formula: `prefix[0] = ${prefix[0]}`,
      plainEnglishTip: 'Each tile becomes the sum of everything up to and including itself: prefix[i] = prefix[i-1] + arr[i]!',
      elements: prefix.map((v, i) => ({
        id: `ps-${i}`,
        value: v,
        state: i === 0 ? 'sorted' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'SUM' : '',
      })),
      variables: { i: 0, runningSum: prefix[0] },
      explanation: `First prefix sum equals arr[0].`,
    });

    for (let i = 1; i < n; i++) {
      const prev = prefix[i - 1];
      const cur = arr[i];
      prefix[i] = prev + cur;

      const challenge: DryRunGameChallenge | undefined =
        i <= 3
          ? {
              question: `Previous running sum is ${prev}, and arr[${i}] = ${cur}. What is prefix[${i}]?`,
              options: [
                `${prev + cur}  (${prev} + ${cur})`,
                `${cur}`,
                `${prev - cur}`,
              ],
              correctIndex: 0,
              hint: `Add the current tile (${cur}) to the previous running sum (${prev})!`,
              successMsg: `Exactly! ${prev} + ${cur} = ${prev + cur}.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: 'UPDATE',
        description: `prefix[${i}] = ${prev} + ${cur} = ${prefix[i]}.`,
        formula: `prefix[${i}] = prefix[${i - 1}] (${prev}) + arr[${i}] (${cur}) = ${prefix[i]}`,
        plainEnglishTip: `Reuse the previous total (${prev}) instead of re-adding from index 0!`,
        elements: prefix.map((v, idx) => ({
          id: `ps-${idx}`,
          value: v,
          state: idx === i ? 'active' : idx < i ? 'sorted' : 'default',
          label: `${idx}`,
          subLabel: idx === i ? `+${cur}` : '',
        })),
        variables: { i, prevSum: prev, 'arr[i]': cur, runningSum: prefix[i] },
        explanation: `Updated index ${i} to cumulative sum ${prefix[i]}.`,
        challenge,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Prefix sum array complete: [${prefix.join(', ')}]!`,
      formula: `Result = [${prefix.join(', ')}]`,
      plainEnglishTip: 'Now ANY subarray sum [L..R] can be answered in O(1) time via prefix[R] - prefix[L-1]!',
      elements: prefix.map((v, i) => ({
        id: `ps-${i}`,
        value: v,
        state: 'found',
        label: `${i}`,
      })),
      variables: { totalSum: prefix[n - 1] },
      explanation: `Prefix sums computed in O(n) time.`,
    });

    return steps;
  }

  // =========================================================================
  // 9. TWO SUM (UNSORTED HASHMAP COMPLEMENT LOOKUP)
  // =========================================================================
  if (title === 'two sum' || (title.includes('two sum') && !title.includes('sorted') && !title.includes('ii'))) {
    const steps: GameDryRunStep[] = [];
    const target =
      customTarget !== undefined
        ? customTarget
        : n >= 2
        ? arr[0] + arr[Math.min(1, n - 1)]
        : (arr[0] || 0) * 2;
    const map = new Map<number, number>();
    let found = false;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Find two indices summing to target = ${target} using a HashMap.`,
      formula: `target = ${target},  map = { }`,
      plainEnglishTip: 'At each tile x, compute need = target - x. If "need" is already in our HashMap, we win instantly in O(1)!',
      elements: arr.map((v, i) => ({
        id: `ts-${i}`,
        value: v,
        state: 'default',
        label: `${i}`,
      })),
      variables: { target, map: '{ }' },
      explanation: `No sorting needed — HashMap preserves the original indices!`,
    });

    for (let i = 0; i < n; i++) {
      const val = arr[i];
      const need = target - val;
      const hasNeed = map.has(need);
      const matchIdx = map.get(need);

      const challenge: DryRunGameChallenge | undefined =
        i <= 3
          ? {
              question: `At arr[${i}] = ${val} (target = ${target}), we need ${need}. Is ${need} in our map yet?`,
              options: [
                `YES! Pair found: [${matchIdx ?? '?'}, ${i}]`,
                `NO! Save ${val} → index ${i} in map & continue`,
              ],
              correctIndex: hasNeed ? 0 : 1,
              hint: `Look at the map variable below to see if ${need} has been stored.`,
              successMsg: hasNeed
                ? `Boom! ${need} (index ${matchIdx}) + ${val} (index ${i}) = ${target}!`
                : `Right! Store ${val}: ${i} in the map and check the next tile.`,
            }
          : undefined;

      steps.push({
        stepIndex: steps.length,
        actionTag: hasNeed ? 'FOUND' : 'COMPARE',
        description: hasNeed
          ? `MATCH! Need ${need} is in map at index ${matchIdx}. Return [${matchIdx}, ${i}]!`
          : `Need ${target} - ${val} = ${need} (not in map) → store ${val} → index ${i}.`,
        formula: hasNeed
          ? `arr[${matchIdx}] (${need}) + arr[${i}] (${val}) = ${target}  →  [${matchIdx}, ${i}]`
          : `need = ${target} - ${val} = ${need} ∉ map  →  map[${val}] = ${i}`,
        plainEnglishTip: hasNeed
          ? `We found the exact complement ${need} in O(1) lookup time!`
          : `Remember ${val} at index ${i} in case a future tile needs it.`,
        elements: arr.map((v, idx) => ({
          id: `ts-${idx}`,
          value: v,
          state:
            hasNeed && (idx === matchIdx || idx === i)
              ? 'found'
              : idx === i
              ? 'comparing'
              : idx < i
              ? 'window'
              : 'default',
          label: `${idx}`,
          subLabel:
            hasNeed && idx === matchIdx
              ? '★ NEED'
              : hasNeed && idx === i
              ? '★ CUR'
              : idx === i
              ? `need ${need}`
              : '',
        })),
        variables: {
          i,
          'arr[i]': val,
          need,
          target,
          mapKeys: Array.from(map.keys()).join(', ') || 'empty',
        },
        explanation: hasNeed
          ? `Indices [${matchIdx}, ${i}] sum to ${target}.`
          : `Saved ${val} → index ${i} in HashMap.`,
        challenge,
      });

      if (hasNeed) {
        found = true;
        break;
      }
      map.set(val, i);
    }

    if (!found) {
      steps.push({
        stepIndex: steps.length,
        actionTag: 'COMPLETE',
        description: `Checked all ${n} tiles — no two elements sum to ${target}.`,
        formula: `No pair sums to ${target}`,
        plainEnglishTip: 'Every element was checked in a single O(n) pass.',
        elements: arr.map((v, i) => ({
          id: `ts-${i}`,
          value: v,
          state: 'eliminated',
          label: `${i}`,
        })),
        variables: { target, result: 'Not Found' },
        explanation: `Try another target or test case!`,
      });
    }

    return steps;
  }

  // =========================================================================
  // 10. BINARY SEARCH PATTERN
  // =========================================================================
  if (
    subtopic.includes('binary search') ||
    subtopic.includes('bisect') ||
    topic.includes('binary search') ||
    title.includes('binary search') ||
    title.includes('search insert') ||
    title.includes('search in rotated')
  ) {
    const steps: GameDryRunStep[] = [];
    const sorted = [...arr].sort((a, b) => a - b);
    const target =
      customTarget !== undefined
        ? customTarget
        : sorted[Math.min(sorted.length - 1, Math.floor(sorted.length * 0.65))];

    let left = 0;
    let right = sorted.length - 1;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Start Binary Search for target = ${target} in sorted array.`,
      formula: `left = 0, right = ${right}, target = ${target}`,
      plainEnglishTip: 'Binary Search cuts the search space in HALF every step by checking the middle tile!',
      elements: sorted.map((v, i) => ({
        id: `bs-${i}`,
        value: v,
        state: i === left || i === right ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === left && i === right ? 'L/R' : i === left ? 'L' : i === right ? 'R' : '',
      })),
      variables: { left, right, target },
      explanation: `Place L at index 0 and R at index ${right}.`,
    });

    let found = false;
    let guard = 0;
    while (left <= right && guard < 12) {
      guard++;
      const mid = Math.floor((left + right) / 2);
      const midVal = sorted[mid];
      const cmp = midVal === target ? '==' : midVal < target ? '<' : '>';

      const challenge: DryRunGameChallenge = {
        question: `Middle tile arr[${mid}] is ${midVal}, and our target is ${target}. What's the smart next move?`,
        options: [
          `Discard LEFT half (move L to ${mid + 1})`,
          `Discard RIGHT half (move R to ${mid - 1})`,
          `Bingo! Target found at index ${mid}`,
        ],
        correctIndex: midVal === target ? 2 : midVal < target ? 0 : 1,
        hint:
          midVal === target
            ? `arr[${mid}] equals ${target} — we found it!`
            : midVal < target
            ? `Since ${midVal} < ${target}, the target MUST be to the right of mid.`
            : `Since ${midVal} > ${target}, the target MUST be to the left of mid.`,
        successMsg:
          midVal === target
            ? `Bullseye! Found ${target} at index ${mid}!`
            : midVal < target
            ? `Spot on! Eliminated everything ≤ index ${mid} in one jump.`
            : `Nice! Eliminated everything ≥ index ${mid} in one jump.`,
      };

      steps.push({
        stepIndex: steps.length,
        actionTag: midVal === target ? 'FOUND' : 'COMPARE',
        description:
          midVal === target
            ? `Match! arr[${mid}] (${midVal}) equals target ${target}.`
            : `Check middle index ${mid}: arr[${mid}] = ${midVal} ${cmp} target (${target}).`,
        formula: `mid = ⌊(${left} + ${right}) / 2⌋ = ${mid}  →  arr[${mid}] (${midVal}) ${cmp} ${target}`,
        plainEnglishTip:
          midVal === target
            ? `Target locked in! We found ${target} without scanning every element.`
            : midVal < target
            ? `${midVal} is too small, so everything at or left of ${mid} can be thrown away!`
            : `${midVal} is too big, so everything at or right of ${mid} can be thrown away!`,
        elements: sorted.map((v, i) => ({
          id: `bs-${i}`,
          value: v,
          state:
            i === mid
              ? midVal === target
                ? 'found'
                : 'comparing'
              : i < left || i > right
              ? 'eliminated'
              : 'window',
          label: `${i}`,
          subLabel: i === mid ? 'MID' : i === left ? 'L' : i === right ? 'R' : '',
        })),
        variables: { left, mid, right, 'arr[mid]': midVal, target },
        explanation:
          midVal === target
            ? `arr[${mid}] == ${target}. Return index ${mid}.`
            : midVal < target
            ? `Move left pointer to ${mid + 1}.`
            : `Move right pointer to ${mid - 1}.`,
        challenge,
      });

      if (midVal === target) {
        found = true;
        break;
      } else if (midVal < target) {
        left = mid + 1;
      } else {
        right = mid - 1;
      }
    }

    if (!found) {
      steps.push({
        stepIndex: steps.length,
        actionTag: 'COMPLETE',
        description: `Search zone empty (left > right). Target ${target} is not in the array.`,
        formula: `left (${left}) > right (${right})  →  return -1`,
        plainEnglishTip: 'When L crosses R, zero candidates remain — target is missing!',
        elements: sorted.map((v, i) => ({
          id: `bs-${i}`,
          value: v,
          state: 'eliminated',
          label: `${i}`,
        })),
        variables: { left, right, result: -1 },
        explanation: `Confirmed ${target} does not exist in O(log n) comparisons.`,
      });
    }

    return steps;
  }

  // =========================================================================
  // 11. TWO POINTERS (CONVERGING)
  // =========================================================================
  if (
    subtopic.includes('two pointer') ||
    subtopic.includes('converging') ||
    topic.includes('two pointer') ||
    title.includes('two sum ii') ||
    title.includes('pair') ||
    title.includes('container')
  ) {
    const steps: GameDryRunStep[] = [];
    const sorted = [...arr].sort((a, b) => a - b);
    const target =
      customTarget !== undefined
        ? customTarget
        : (sorted[0] || 0) + (sorted[sorted.length - 1] || 0);

    let left = 0;
    let right = sorted.length - 1;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Place two pointers at opposite ends. Goal: find pair summing to ${target}.`,
      formula: `left = 0 (${sorted[left]}), right = ${right} (${sorted[right]}), target = ${target}`,
      plainEnglishTip: 'With a sorted array, moving LEFT makes the sum bigger and moving RIGHT makes it smaller!',
      elements: sorted.map((v, i) => ({
        id: `tp-${i}`,
        value: v,
        state: i === left || i === right ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === left ? 'L' : i === right ? 'R' : '',
      })),
      variables: { left, right, target, 'arr[L]': sorted[left], 'arr[R]': sorted[right] },
      explanation: `Start with smallest (${sorted[left]}) on left and largest (${sorted[right]}) on right.`,
    });

    let matched = false;
    let loopCount = 0;
    while (left < right && loopCount < 10) {
      loopCount++;
      const sum = sorted[left] + sorted[right];
      const cmp = sum === target ? '==' : sum < target ? '<' : '>';

      const challenge: DryRunGameChallenge = {
        question: `Current pair sum is ${sorted[left]} + ${sorted[right]} = ${sum}, target is ${target}. Which pointer moves?`,
        options: [
          'Move LEFT → (need a bigger sum)',
          'Move RIGHT ← (need a smaller sum)',
          'Match found! Stop & return pair',
        ],
        correctIndex: sum === target ? 2 : sum < target ? 0 : 1,
        hint:
          sum === target
            ? `${sum} matches ${target} exactly!`
            : sum < target
            ? `${sum} is too small — moving LEFT rightwards picks a larger number.`
            : `${sum} is too big — moving RIGHT leftwards picks a smaller number.`,
        successMsg:
          sum === target
            ? `Victory! [${left}, ${right}] sums right to ${target}!`
            : sum < target
            ? `Great call! Moving LEFT increases the sum.`
            : `Great call! Moving RIGHT decreases the sum.`,
      };

      steps.push({
        stepIndex: steps.length,
        actionTag: sum === target ? 'FOUND' : 'COMPARE',
        description:
          sum === target
            ? `Match! arr[${left}] (${sorted[left]}) + arr[${right}] (${sorted[right]}) = ${target}.`
            : `Test sum: ${sorted[left]} + ${sorted[right]} = ${sum} ${cmp} ${target}.`,
        formula: `arr[${left}] (${sorted[left]}) + arr[${right}] (${sorted[right]}) = ${sum} ${cmp} ${target}`,
        plainEnglishTip:
          sum === target
            ? `Exact match! Both pointers hit the target sum in linear time.`
            : sum < target
            ? `Sum ${sum} is too small → step LEFT forward to get a larger number.`
            : `Sum ${sum} is too large → step RIGHT backward to get a smaller number.`,
        elements: sorted.map((v, i) => ({
          id: `tp-${i}`,
          value: v,
          state:
            i === left || i === right
              ? sum === target
                ? 'found'
                : 'comparing'
              : i < left || i > right
              ? 'eliminated'
              : 'default',
          label: `${i}`,
          subLabel: i === left ? 'L' : i === right ? 'R' : '',
        })),
        variables: { left, right, sum, target, diff: sum - target },
        explanation:
          sum === target
            ? `Indices [${left}, ${right}] sum to ${target}.`
            : sum < target
            ? `Increment left (${left} → ${left + 1}).`
            : `Decrement right (${right} → ${right - 1}).`,
        challenge,
      });

      if (sum === target) {
        matched = true;
        break;
      } else if (sum < target) {
        left++;
      } else {
        right--;
      }
    }

    if (!matched) {
      steps.push({
        stepIndex: steps.length,
        actionTag: 'COMPLETE',
        description: `Pointers met (left >= right). No pair sums to ${target}.`,
        formula: `left (${left}) >= right (${right})  →  Not Found`,
        plainEnglishTip: 'Once L and R meet, every promising pair has been checked in O(n) time!',
        elements: sorted.map((v, i) => ({
          id: `tp-${i}`,
          value: v,
          state: 'eliminated',
          label: `${i}`,
        })),
        variables: { left, right, result: 'Not Found' },
        explanation: `No two elements sum to ${target}.`,
      });
    }

    return steps;
  }

  // =========================================================================
  // 12. KADANE'S ALGORITHM / MAXIMUM SUBARRAY SUM
  // =========================================================================
  if (subtopic.includes('kadane') || title.includes('maximum subarray') || title.includes('max subarray')) {
    const steps: GameDryRunStep[] = [];
    let maxSoFar = arr[0];
    let curMax = arr[0];
    let bestStart = 0;
    let bestEnd = 0;
    let curStart = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Start Kadane's Algorithm at index 0 with value ${arr[0]}.`,
      formula: `curMax = ${curMax},  bestMax = ${maxSoFar}`,
      plainEnglishTip: 'At each tile, ask one simple question: "Extend my current streak, or start fresh here?"',
      elements: arr.map((v, i) => ({
        id: `kd-${i}`,
        value: v,
        state: i === 0 ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'CUR' : '',
      })),
      variables: { i: 0, curMax, bestMax: maxSoFar },
      explanation: `First element initializes both curMax and bestMax.`,
    });

    for (let i = 1; i < arr.length; i++) {
      const prevCur = curMax;
      const extended = prevCur + arr[i];
      const didReset = arr[i] > extended;
      curMax = didReset ? arr[i] : extended;
      if (didReset) curStart = i;
      if (curMax > maxSoFar) {
        maxSoFar = curMax;
        bestStart = curStart;
        bestEnd = i;
      }

      const challenge: DryRunGameChallenge = {
        question: `At index ${i} (val = ${arr[i]}): extending gives ${prevCur} + ${arr[i]} = ${extended}, starting fresh gives ${arr[i]}. Which is better?`,
        options: [
          `Extend streak (sum = ${extended})`,
          `Reset & start fresh here (sum = ${arr[i]})`,
        ],
        correctIndex: didReset ? 1 : 0,
        hint: `Compare ${extended} vs ${arr[i]} — pick whichever is bigger!`,
        successMsg: didReset
          ? `Smart reset! Dropping the dragging negative prefix boosts our sum to ${arr[i]}.`
          : `Nice! Keeping the streak alive gives ${extended}.`,
      };

      steps.push({
        stepIndex: steps.length,
        actionTag: didReset ? 'SWAP' : 'UPDATE',
        description: didReset
          ? `Reset! Starting fresh at arr[${i}] (${arr[i]}) beats extending (${extended}).`
          : `Extend! Adding arr[${i}] (${arr[i]}) grows streak to ${curMax}.`,
        formula: `max(${arr[i]}, ${prevCur} + ${arr[i]}) = ${curMax}  |  best = ${maxSoFar}`,
        plainEnglishTip: didReset
          ? `Previous streak was dragging us down! Drop it and start a new window at index ${i}.`
          : `Previous streak still helps! Keep adding to it (running sum = ${curMax}).`,
        elements: arr.map((v, idx) => ({
          id: `kd-${idx}`,
          value: v,
          state:
            idx === i
              ? didReset
                ? 'swapping'
                : 'comparing'
              : idx >= curStart && idx < i
              ? 'window'
              : 'default',
          label: `${idx}`,
          subLabel: idx === i ? (didReset ? 'RESET' : 'ADD') : idx === curStart ? 'START' : '',
        })),
        variables: { i, 'arr[i]': arr[i], curMax, bestMax: maxSoFar },
        explanation: `curMax = ${curMax}, global bestMax = ${maxSoFar}.`,
        challenge: i <= 4 ? challenge : undefined,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Kadane's finished! Best subarray [${bestStart}..${bestEnd}] has sum = ${maxSoFar}.`,
      formula: `Maximum Subarray Sum = ${maxSoFar}  (indices ${bestStart}..${bestEnd})`,
      plainEnglishTip: 'One single pass — O(n) time and O(1) extra memory!',
      elements: arr.map((v, i) => ({
        id: `kd-${i}`,
        value: v,
        state: i >= bestStart && i <= bestEnd ? 'found' : 'eliminated',
        label: `${i}`,
        subLabel: i === bestStart ? 'BEST' : i === bestEnd ? 'END' : '',
      })),
      variables: { bestMax: maxSoFar, range: `[${bestStart}..${bestEnd}]` },
      explanation: `Highlighted tiles form the optimal contiguous subarray.`,
    });

    return steps;
  }

  // =========================================================================
  // 13. SLIDING WINDOW PATTERN
  // =========================================================================
  if (
    subtopic.includes('sliding window') ||
    subtopic.includes('window') ||
    topic.includes('sliding window') ||
    title.includes('window') ||
    title.includes('consecutive')
  ) {
    const steps: GameDryRunStep[] = [];
    const k = Math.min(3, Math.max(2, Math.floor(n / 2)));
    let windowSum = 0;
    for (let i = 0; i < k; i++) windowSum += arr[i];
    let maxSum = windowSum;
    let bestStart = 0;

    steps.push({
      stepIndex: 0,
      actionTag: 'WINDOW',
      description: `Build initial window of size k = ${k} (indices 0..${k - 1}). Sum = ${windowSum}.`,
      formula: `windowSum = ${arr.slice(0, k).join(' + ')} = ${windowSum}`,
      plainEnglishTip: 'Instead of re-adding all k tiles each step, slide the frame: subtract the leaving tile and add the new tile!',
      elements: arr.map((v, i) => ({
        id: `sw-${i}`,
        value: v,
        state: i < k ? 'window' : 'default',
        label: `${i}`,
        subLabel: i === 0 ? 'L' : i === k - 1 ? 'R' : '',
      })),
      variables: { k, windowSum, maxSum },
      explanation: `First ${k} elements form our baseline sliding window.`,
    });

    for (let i = k; i < n; i++) {
      const outgoing = arr[i - k];
      const incoming = arr[i];
      const prevSum = windowSum;
      windowSum = prevSum - outgoing + incoming;
      const isNewBest = windowSum > maxSum;
      if (isNewBest) {
        maxSum = windowSum;
        bestStart = i - k + 1;
      }

      const challenge: DryRunGameChallenge = {
        question: `Window slides right: tile ${outgoing} leaves, tile ${incoming} enters. Previous sum was ${prevSum}. What is the new sum?`,
        options: [
          `${prevSum - outgoing + incoming}  (${prevSum} - ${outgoing} + ${incoming})`,
          `${prevSum + incoming}  (${prevSum} + ${incoming})`,
          `${prevSum - outgoing}  (${prevSum} - ${outgoing})`,
        ],
        correctIndex: 0,
        hint: `Subtract the tile leaving on the left (${outgoing}) and add the tile entering on the right (${incoming})!`,
        successMsg: `Nailed it! O(1) window update: ${prevSum} - ${outgoing} + ${incoming} = ${windowSum}.`,
      };

      steps.push({
        stepIndex: steps.length,
        actionTag: isNewBest ? 'FOUND' : 'WINDOW',
        description: `Slide right: -${outgoing} (out) +${incoming} (in) → windowSum = ${windowSum}.`,
        formula: `${prevSum} - ${outgoing} (out) + ${incoming} (in) = ${windowSum}  |  max = ${maxSum}`,
        plainEnglishTip: isNewBest
          ? `New record window sum (${windowSum})! Updated maxSum without re-scanning the middle tiles.`
          : `Window slid in O(1) time. Best sum so far stays ${maxSum}.`,
        elements: arr.map((v, idx) => ({
          id: `sw-${idx}`,
          value: v,
          state:
            idx === i
              ? 'comparing'
              : idx === i - k
              ? 'eliminated'
              : idx >= i - k + 1 && idx < i
              ? 'window'
              : 'default',
          label: `${idx}`,
          subLabel: idx === i - k ? 'OUT' : idx === i ? 'IN' : idx === i - k + 1 ? 'L' : '',
        })),
        variables: { outgoing, incoming, windowSum, maxSum },
        explanation: `Removed arr[${i - k}] (${outgoing}) and added arr[${i}] (${incoming}).`,
        challenge: i <= k + 2 ? challenge : undefined,
      });
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'COMPLETE',
      description: `All windows checked! Best window [${bestStart}..${bestStart + k - 1}] has sum = ${maxSum}.`,
      formula: `Max Window Sum (k=${k}) = ${maxSum}`,
      plainEnglishTip: 'Every element entered once and left once — pure O(n) speed!',
      elements: arr.map((v, i) => ({
        id: `sw-${i}`,
        value: v,
        state: i >= bestStart && i < bestStart + k ? 'found' : 'sorted',
        label: `${i}`,
        subLabel: i === bestStart ? 'BEST' : '',
      })),
      variables: { result: maxSum, windowSize: k },
      explanation: `Optimal window highlighted in green.`,
    });

    return steps;
  }

  // =========================================================================
  // 14. SORTING PATTERN (ONLY FOR TRUE SORTING PROBLEMS — NOT "SORTED ARRAY"!)
  // =========================================================================
  if (
    topic === 'sorting' ||
    title.startsWith('sort ') ||
    title.includes('bubble sort') ||
    title.includes('insertion sort') ||
    title.includes('selection sort') ||
    title.includes('merge sort') ||
    title.includes('quick sort')
  ) {
    const steps: GameDryRunStep[] = [];
    const items = arr.slice(0, 8).map((val, idx) => ({ id: `sort-tile-${idx}`, val }));
    const m = items.length;

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Sort ${m} tiles in ascending order by comparing neighbors.`,
      formula: `Array = [${items.map((x) => x.val).join(', ')}]`,
      plainEnglishTip: 'When a left neighbor is bigger than its right neighbor, SWAP them so larger values bubble to the right!',
      elements: items.map((item, idx) => ({
        id: item.id,
        value: item.val,
        state: 'default',
        label: `${idx}`,
      })),
      variables: { length: m, swaps: 0 },
      explanation: `Each pass locks the largest remaining tile into its final sorted spot on the right.`,
    });

    let totalSwaps = 0;
    let challengeCount = 0;
    for (let pass = 0; pass < m - 1 && steps.length < 18; pass++) {
      let swappedInPass = false;
      for (let j = 0; j < m - 1 - pass && steps.length < 18; j++) {
        const a = items[j].val;
        const b = items[j + 1].val;
        const shouldSwap = a > b;

        const challenge: DryRunGameChallenge | undefined =
          challengeCount < 3
            ? {
                question: `Comparing neighbors ${a} (index ${j}) and ${b} (index ${j + 1}). Should we swap them?`,
                options: [
                  `Yes, SWAP (${a} > ${b})`,
                  `No, KEEP order (${a} ≤ ${b})`,
                ],
                correctIndex: shouldSwap ? 0 : 1,
                hint: `For ascending order, the smaller number must be on the left.`,
                successMsg: shouldSwap
                  ? `Swap! ${a} moves right and ${b} slides left.`
                  : `Correct! ${a} ≤ ${b}, already in order.`,
              }
            : undefined;
        if (challenge) challengeCount++;

        if (shouldSwap) {
          const temp = items[j];
          items[j] = items[j + 1];
          items[j + 1] = temp;
          totalSwaps++;
          swappedInPass = true;
        }

        steps.push({
          stepIndex: steps.length,
          actionTag: shouldSwap ? 'SWAP' : 'COMPARE',
          description: shouldSwap
            ? `Swapped ${a} and ${b} because ${a} > ${b}!`
            : `Compared ${a} and ${b} — already in ascending order.`,
          formula: shouldSwap ? `${a} > ${b}  →  SWAP tiles!` : `${a} ≤ ${b}  →  KEEP order`,
          plainEnglishTip: shouldSwap
            ? `${a} is heavier than ${b}, so they trade places!`
            : `${a} is already ≤ ${b}, so we leave them alone and move on.`,
          elements: items.map((item, idx) => ({
            id: item.id,
            value: item.val,
            state:
              idx >= m - pass
                ? 'sorted'
                : idx === j || idx === j + 1
                ? shouldSwap
                  ? 'swapping'
                  : 'comparing'
                : 'default',
            label: `${idx}`,
            subLabel: idx === j ? 'A' : idx === j + 1 ? 'B' : '',
          })),
          variables: { pass: pass + 1, j, swaps: totalSwaps },
          explanation: shouldSwap
            ? `Tiles at indices ${j} and ${j + 1} swapped positions.`
            : `No swap needed at indices ${j} and ${j + 1}.`,
          challenge,
        });
      }
      if (!swappedInPass) break;
    }

    steps.push({
      stepIndex: steps.length,
      actionTag: 'FOUND',
      description: `Sorting complete! Every tile is now in ascending order.`,
      formula: `Sorted = [${items.map((x) => x.val).join(', ')}]  (${totalSwaps} swaps)`,
      plainEnglishTip: 'Every element is now ≤ the element to its right — fully sorted!',
      elements: items.map((item, idx) => ({
        id: item.id,
        value: item.val,
        state: 'sorted',
        label: `${idx}`,
      })),
      variables: { status: 'SORTED', totalSwaps },
      explanation: `All ${m} elements are locked in final ascending order.`,
    });

    return steps;
  }

  // =========================================================================
  // 15. ROTATE ARRAY BY K STEPS
  // =========================================================================
  if (title.includes('rotate')) {
    const steps: GameDryRunStep[] = [];
    const k = Math.min(2, Math.max(1, n - 1));
    let items = arr.map((val, idx) => ({ id: `rot-${idx}`, val }));

    steps.push({
      stepIndex: 0,
      actionTag: 'INIT',
      description: `Rotate array right by k = ${k} step(s).`,
      formula: `k = ${k},  array = [${items.map((x) => x.val).join(', ')}]`,
      plainEnglishTip: 'Each right rotation takes the last tile from the right end and wraps it around to index 0!',
      elements: items.map((it, i) => ({
        id: it.id,
        value: it.val,
        state: i === items.length - 1 ? 'active' : 'default',
        label: `${i}`,
        subLabel: i === items.length - 1 ? 'TAIL' : '',
      })),
      variables: { k, rotationsDone: 0 },
      explanation: `Last element ${items[items.length - 1].val} will wrap to the front.`,
    });

    for (let step = 1; step <= k; step++) {
      const moved = items[items.length - 1];
      items = [moved, ...items.slice(0, items.length - 1)];

      steps.push({
        stepIndex: steps.length,
        actionTag: 'SWAP',
        description: `Rotation ${step}/${k}: wrapped ${moved.val} from end to index 0!`,
        formula: `shift right 1  →  [${items.map((x) => x.val).join(', ')}]`,
        plainEnglishTip: `Every tile shifted 1 slot right, and ${moved.val} landed at the front!`,
        elements: items.map((it, i) => ({
          id: it.id,
          value: it.val,
          state: i === 0 ? 'found' : 'window',
          label: `${i}`,
          subLabel: i === 0 ? 'WRAPPED' : '',
        })),
        variables: { k, rotationsDone: step, wrappedValue: moved.val },
        explanation: `Completed rotation ${step} of ${k}.`,
      });
    }

    return steps;
  }

  // =========================================================================
  // 16. QUESTION-FAITHFUL GUIDED DRY-RUN (USES REAL INPUT, HINTS & OUTPUT)
  // =========================================================================
  return buildQuestionFaithfulDryRun(question, arr, effectiveExample);
}
