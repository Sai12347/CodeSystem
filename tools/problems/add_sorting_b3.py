#!/usr/bin/env python3
"""Generate sorting problems 72-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "sorting"

ALLOWED_SUBTOPICS = {
    "Merge Sort",
    "Quick Sort",
    "Heap Sort",
    "Dutch Flag",
    "Custom Comparators",
}

ALLOWED_COMPANIES = {
    "Google",
    "Amazon",
    "Microsoft",
    "Meta",
    "Apple",
    "Netflix",
    "Uber",
    "Goldman Sachs",
    "Adobe",
    "Atlassian",
    "Salesforce",
    "Oracle",
    "Bloomberg",
    "LinkedIn",
}


def py_type(t: str) -> str:
    if t == "void":
        return "None"
    if t.endswith("[]"):
        return f"List[{py_type(t[:-2])}]"
    if t.startswith("List<") and t.endswith(">"):
        return f"List[{py_type(t[5:-1])}]"
    return {
        "int": "int",
        "long": "int",
        "Integer": "int",
        "Long": "int",
        "double": "float",
        "Double": "float",
        "boolean": "bool",
        "Boolean": "bool",
        "char": "str",
        "Character": "str",
        "String": "str",
    }[t]


def _rng_parity_balanced(seed: int, half: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    evens = [r.randint(lo, hi) * 2 for _ in range(half)]
    odds = [r.randint(lo, hi) * 2 + 1 for _ in range(half)]
    arr = evens + odds
    r.shuffle(arr)
    return arr


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_distinct_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return r.sample(range(lo, hi + 1), n)


def _rng_perm(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    arr = list(range(n))
    r.shuffle(arr)
    return arr


def _rng_relative_sort(seed: int, n1: int, n2: int, max_v: int = 1000) -> tuple[list[int], list[int]]:
    r = random.Random(seed)
    arr2 = r.sample(range(0, max_v + 1), n2)
    arr1 = list(arr2)
    for _ in range(n1 - n2):
        if r.random() < 0.7:
            arr1.append(r.choice(arr2))
        else:
            arr1.append(r.randint(0, max_v))
    r.shuffle(arr1)
    return arr1, arr2


def _rng_alpha_str(seed: int, n: int) -> str:
    r = random.Random(seed)
    alpha = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(r.choice(alpha) for _ in range(n))


def _rng_mod_k_sortable(seed: int, n: int, k: int, sortable: bool) -> list[int]:
    r = random.Random(seed)
    base = sorted(r.randint(-50000, 50000) for _ in range(n))
    arr = list(base)
    for rem in range(k):
        idxs = list(range(rem, n, k))
        vals = [arr[i] for i in idxs]
        r.shuffle(vals)
        for i, v in zip(idxs, vals):
            arr[i] = v
    if not sortable and n >= 2 and k >= 2:
        # Force a swap across two different residue classes with distinct values
        for i in range(n):
            for j in range(i + 1, n):
                if i % k != j % k and base[i] != base[j]:
                    # Check if swapping arr[i] and arr[j] breaks residue multiset
                    arr[i], arr[j] = arr[j], arr[i]
                    return arr
    return arr


def _rng_words(seed: int, n: int, min_len: int, max_len: int, alpha: str = "abcdefghijklmnopqrstuvwxyz") -> list[str]:
    r = random.Random(seed)
    return ["".join(r.choice(alpha) for _ in range(r.randint(min_len, max_len))) for _ in range(n)]


def _rng_logs(seed: int, n: int) -> list[str]:
    r = random.Random(seed)
    vocab = ["alpha", "beta", "gamma", "delta", "zero", "one", "art", "can", "let", "own", "kit", "dig"]
    logs = []
    for i in range(n):
        ident = f"id{r.randint(1, 999)}{chr(97 + (i % 26))}"
        if r.random() < 0.65:
            words = [r.choice(vocab) for _ in range(r.randint(1, 4))]
        else:
            words = [str(r.randint(0, 999)) for _ in range(r.randint(1, 4))]
        logs.append(ident + " " + " ".join(words))
    return logs


def _rng_student_scores(seed: int, m: int, n: int, k: int) -> list[list[int]]:
    r = random.Random(seed)
    k_vals = r.sample(range(1, 100000), m)
    mat = []
    for i in range(m):
        row = [r.randint(1, 100000) for _ in range(n)]
        row[k] = k_vals[i]
        mat.append(row)
    return mat


def _rng_versions(seed: int, n: int) -> list[str]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        parts = r.randint(1, 5)
        comps = []
        for _ in range(parts):
            v = r.choice([0, 0, 1, 2, 3, 10, 20, r.randint(0, 500)])
            if r.random() < 0.25:
                comps.append("0" * r.randint(1, 2) + str(v))
            else:
                comps.append(str(v))
        out.append(".".join(comps))
    return out


def _rng_queue_people(seed: int, n: int, max_h: int = 1000) -> list[list[int]]:
    r = random.Random(seed)
    heights = [r.randint(0, max_h) for _ in range(n)]
    people = []
    for i, h in enumerate(heights):
        k = sum(1 for j in range(i) if heights[j] >= h)
        people.append([h, k])
    r.shuffle(people)
    return people


def _rng_events(seed: int, n: int, max_day: int) -> list[list[int]]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        s = r.randint(1, max_day)
        e = min(max_day, s + r.randint(0, max(1, max_day // 10)))
        out.append([s, e])
    return out


def _rng_unique_intervals(seed: int, n: int, max_coord: int) -> list[list[int]]:
    r = random.Random(seed)
    seen: set[tuple[int, int]] = set()
    out: list[list[int]] = []
    while len(out) < n:
        a = r.randint(0, max_coord - 1)
        b = r.randint(a + 1, min(max_coord, a + max(2, max_coord // 5)))
        if (a, b) not in seen:
            seen.add((a, b))
            out.append([a, b])
    return out


def _rng_two_city(seed: int, n_pairs: int, max_c: int = 100000) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(1, max_c), r.randint(1, max_c)] for _ in range(2 * n_pairs)]


def _rng_votes(seed: int, num_voters: int, num_teams: int) -> list[str]:
    r = random.Random(seed)
    teams = [chr(65 + i) for i in range(num_teams)]
    out = []
    for _ in range(num_voters):
        perm = list(teams)
        r.shuffle(perm)
        out.append("".join(perm))
    return out


def _rng_envelopes(seed: int, n: int, max_wh: int = 100000) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(1, max_wh), r.randint(1, max_wh)] for _ in range(n)]


_REL_1, _REL_2 = _rng_relative_sort(7901, 2000, 120)
_REL_3, _REL_4 = _rng_relative_sort(7902, 3000, 250)


TASKS: list[dict] = [
    # 72
    {
        "slug": "72-sort-array-by-parity-ii",
        "title": "Sort Array By Parity II",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "Given an integer array `nums` of even length `n` containing an equal number of even and odd integers, return a new array `res` of length `n` such that every even index `i` (`0, 2, 4, ...`) holds an even integer and every odd index `i` (`1, 3, 5, ...`) holds an odd integer. To ensure a unique output, preserve the original relative order of all even integers and preserve the original relative order of all odd integers.",
        "cons": [
            "2 <= nums.length <= 2 * 10^4",
            "nums.length is even.",
            "-10^9 <= nums[i] <= 10^9",
            "Half of the integers in nums are even and half are odd.",
        ],
        "hints": [
            "Maintain two write pointers into the result array: `evenIdx = 0` and `oddIdx = 1`, each advancing by `2`.",
            "Scan `nums` from left to right and place each even number at `evenIdx` and each odd number at `oddIdx`; because you scan in order, relative order within both parities is automatically preserved.",
        ],
        "explanations": [
            "Evens in order are [4, 2] (placed at indices 0, 2) and odds in order are [5, 7] (placed at indices 1, 3), giving [4, 5, 2, 7].",
            "Evens in order are [2] and odds are [3], giving [2, 3].",
            "Evens are [-4, 0, 8] and odds are [-3, -1, 5], yielding [-4, -3, 0, -1, 8, 5].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sortArrayByParityII",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        res = [0] * len(nums)
        even_idx, odd_idx = 0, 1
        for x in nums:
            if (x & 1) == 0:
                res[even_idx] = x
                even_idx += 2
            else:
                res[odd_idx] = x
                odd_idx += 2
        return res""",
        "java": """        int[] res = new int[nums.length];
        int evenIdx = 0, oddIdx = 1;
        for (int x : nums) {
            if ((x & 1) == 0) {
                res[evenIdx] = x;
                evenIdx += 2;
            } else {
                res[oddIdx] = x;
                oddIdx += 2;
            }
        }
        return res;""",
        "brute": """        evens = [x for x in nums if x % 2 == 0]
        odds = [x for x in nums if x % 2 != 0]
        out = []
        for e, o in zip(evens, odds):
            out.append(e)
            out.append(o)
        return out""",
        "visible": [
            {"nums": [4, 2, 5, 7]},
            {"nums": [2, 3]},
            {"nums": [-3, -4, 0, -1, 5, 8]},
        ],
        "hidden": [
            {"nums": [3, 2]},
            {"nums": [0, 1]},
            {"nums": [2, 2, 1, 1]},
            {"nums": [1, 3, 5, 2, 4, 6]},
            {"nums": [8, 6, 4, 2, 9, 7, 5, 3]},
            {"nums": [-1000000000, -999999999, 1000000000, 999999999]},
            {"nums": [0, 0, 0, -1, -1, -1]},
            {"nums": _rng_parity_balanced(7201, 500, -10000, 10000)},
            {"nums": _rng_parity_balanced(7202, 1200, -500000000, 500000000)},
        ],
    },
    # 73
    {
        "slug": "73-segregate-negative-zero-positive",
        "title": "Segregate Negative, Zero, and Positive",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Adobe", "Bloomberg"],
        "desc": "Given an integer array `nums`, return a new array containing the same elements rearranged so that all strictly negative integers (`< 0`) appear first, followed by all zeros (`== 0`), followed by all strictly positive integers (`> 0`). The relative order of elements within each of the three groups must be preserved.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Count how many elements are strictly negative and how many are zero in a first linear pass.",
            "That gives the exact starting index of each of the three buckets (`0`, `negCount`, and `negCount + zeroCount`), allowing a second linear pass to place every element stably.",
        ],
        "explanations": [
            "Negatives [-2, -5] come first, then zeros [0, 0], then positives [3, 1] in original order.",
            "All elements are already grouped as negative, zero, positive.",
            "There are no zeros; negatives [-4, -1] precede positives [5, 2].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "segregateThreeWay",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        neg_cnt = 0
        zero_cnt = 0
        for x in nums:
            if x < 0:
                neg_cnt += 1
            elif x == 0:
                zero_cnt += 1
        res = [0] * len(nums)
        p_neg = 0
        p_zero = neg_cnt
        p_pos = neg_cnt + zero_cnt
        for x in nums:
            if x < 0:
                res[p_neg] = x
                p_neg += 1
            elif x == 0:
                res[p_zero] = x
                p_zero += 1
            else:
                res[p_pos] = x
                p_pos += 1
        return res""",
        "java": """        int negCnt = 0, zeroCnt = 0;
        for (int x : nums) {
            if (x < 0) negCnt++;
            else if (x == 0) zeroCnt++;
        }
        int[] res = new int[nums.length];
        int pNeg = 0, pZero = negCnt, pPos = negCnt + zeroCnt;
        for (int x : nums) {
            if (x < 0) res[pNeg++] = x;
            else if (x == 0) res[pZero++] = x;
            else res[pPos++] = x;
        }
        return res;""",
        "brute": """        return [x for x in nums if x < 0] + [x for x in nums if x == 0] + [x for x in nums if x > 0]""",
        "visible": [
            {"nums": [3, -2, 0, 1, -5, 0]},
            {"nums": [-1, 0, 2]},
            {"nums": [5, -4, 2, -1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-7]},
            {"nums": [42]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [-1, -2, -3, -4]},
            {"nums": [1000000000, 0, -1000000000, 1, -1, 0]},
            {"nums": _rng_ints(7301, 1500, -5, 5)},
            {"nums": _rng_ints(7302, 2500, -1000000000, 1000000000)},
        ],
    },
    # 74
    {
        "slug": "74-minimum-swaps-to-sort-three-colors",
        "title": "Minimum Swaps to Sort Three Colors",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": "Given an integer array `nums` containing only the values `0`, `1`, and `2`, return the minimum number of swaps needed to sort `nums` in non-decreasing order. In a single swap, you may exchange the elements at any two indices `i` and `j` (they do not need to be adjacent).",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is 0, 1, or 2.",
        ],
        "hints": [
            "Determine the three target regions `[0, c0)`, `[c0, c0 + c1)`, and `[c0 + c1, n)` from the counts of `0`, `1`, and `2`, and build a `3 x 3` mismatch matrix `m[a][b]` counting how many `b`s currently sit in region `a`.",
            "Every direct 2-cycle `(a <-> b)` fixes two misplaced elements in 1 swap (`min(m[a][b], m[b][a])`); all remaining misplaced elements form disjoint 3-cycles, each requiring 2 swaps to fix 3 elements.",
        ],
        "explanations": [
            "Swap index 0 (2) with index 2 (0) to get [0, 1, 2], taking 1 swap.",
            "The three elements form a 3-cycle [2, 0, 1] -> [0, 2, 1] -> [0, 1, 2], requiring 2 swaps.",
            "The array [0, 0, 1, 2, 2] is already sorted, so 0 swaps are needed.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minSwapsThreeColors",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        c0 = nums.count(0)
        c1 = nums.count(1)
        m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for i, v in enumerate(nums):
            region = 0 if i < c0 else (1 if i < c0 + c1 else 2)
            m[region][v] += 1
        d01 = min(m[0][1], m[1][0])
        d02 = min(m[0][2], m[2][0])
        d12 = min(m[1][2], m[2][1])
        direct = d01 + d02 + d12
        misplaced = m[0][1] + m[0][2] + m[1][0] + m[1][2] + m[2][0] + m[2][1]
        rem = misplaced - 2 * direct
        return direct + 2 * (rem // 3)""",
        "java": """        int c0 = 0, c1 = 0;
        for (int v : nums) {
            if (v == 0) c0++;
            else if (v == 1) c1++;
        }
        int[][] m = new int[3][3];
        for (int i = 0; i < nums.length; i++) {
            int region = i < c0 ? 0 : (i < c0 + c1 ? 1 : 2);
            m[region][nums[i]]++;
        }
        int d01 = Math.min(m[0][1], m[1][0]);
        int d02 = Math.min(m[0][2], m[2][0]);
        int d12 = Math.min(m[1][2], m[2][1]);
        int direct = d01 + d02 + d12;
        int misplaced = m[0][1] + m[0][2] + m[1][0] + m[1][2] + m[2][0] + m[2][1];
        int rem = misplaced - 2 * direct;
        return direct + 2 * (rem / 3);""",
        "brute": """        target = tuple(sorted(nums))
        start = tuple(nums)
        if start == target:
            return 0
        n = len(nums)
        if n <= 9:
            q = deque([(start, 0)])
            seen = {start}
            while q:
                cur, dist = q.popleft()
                for i in range(n):
                    for j in range(i + 1, n):
                        if cur[i] != cur[j]:
                            nxt = list(cur)
                            nxt[i], nxt[j] = nxt[j], nxt[i]
                            t = tuple(nxt)
                            if t == target:
                                return dist + 1
                            if t not in seen:
                                seen.add(t)
                                q.append((t, dist + 1))
        arr = list(nums)
        c0 = arr.count(0)
        c1 = arr.count(1)
        pos = [[[] for _ in range(3)] for _ in range(3)]
        for i, v in enumerate(arr):
            reg = 0 if i < c0 else (1 if i < c0 + c1 else 2)
            if reg != v:
                pos[reg][v].append(i)
        swaps = 0
        for a, b in ((0, 1), (0, 2), (1, 2)):
            while pos[a][b] and pos[b][a]:
                i = pos[a][b].pop()
                j = pos[b][a].pop()
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
        while pos[0][1] or pos[0][2]:
            if pos[0][1]:
                i, j, k = pos[0][1].pop(), pos[1][2].pop(), pos[2][0].pop()
            else:
                i, j, k = pos[0][2].pop(), pos[2][1].pop(), pos[1][0].pop()
            arr[i], arr[j] = arr[j], arr[i]
            arr[i], arr[k] = arr[k], arr[i]
            swaps += 2
        assert tuple(arr) == target
        return swaps""",
        "visible": [
            {"nums": [2, 1, 0]},
            {"nums": [2, 0, 1]},
            {"nums": [0, 0, 1, 2, 2]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [2, 2, 2, 2]},
            {"nums": [1, 2, 0, 1, 2, 0]},
            {"nums": [2, 2, 1, 1, 0, 0]},
            {"nums": [1, 0, 2, 1, 0, 2, 1]},
            {"nums": [2, 0, 2, 1, 1, 0, 2, 0]},
            {"nums": [1, 0, 1, 0, 1, 0]},
            {"nums": _rng_ints(7401, 1500, 0, 2)},
            {"nums": _rng_ints(7402, 3000, 0, 2)},
        ],
    },
    # 75
    {
        "slug": "75-minimum-adjacent-swaps-group-binary",
        "title": "Minimum Adjacent Swaps to Group Binary Array",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Microsoft", "Meta", "Goldman Sachs"],
        "desc": "Given a binary array `nums` containing only `0`s and `1`s, you may swap two adjacent elements in one move. Return the minimum number of adjacent swaps required so that either all `0`s appear before all `1`s OR all `1`s appear before all `0`s (whichever requires fewer swaps).",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is 0 or 1.",
        ],
        "hints": [
            "Moving all `0`s to the left requires exactly one swap for every pair `(i, j)` with `i < j`, `nums[i] == 1`, and `nums[j] == 0`.",
            "In a single pass, count both `(1, 0)` inversions (for `0`s-first) and `(0, 1)` inversions (for `1`s-first) using 64-bit integers, and return the minimum.",
        ],
        "explanations": [
            "Moving the single 0 to the end takes 1 swap ([1, 1, 0]), whereas moving it to the front takes 2 swaps ([0, 1, 1]).",
            "All 0s are already before all 1s, so 0 swaps are needed.",
            "Moving all 1s to the left takes 3 swaps; moving all 0s to the left also takes 3 swaps.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minAdjacentSwapsBinary",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        ones = 0
        zeros = 0
        swaps_0_first = 0
        swaps_1_first = 0
        for x in nums:
            if x == 0:
                swaps_0_first += ones
                zeros += 1
            else:
                swaps_1_first += zeros
                ones += 1
        return min(swaps_0_first, swaps_1_first)""",
        "java": """        long ones = 0, zeros = 0;
        long swaps0First = 0, swaps1First = 0;
        for (int x : nums) {
            if (x == 0) {
                swaps0First += ones;
                zeros++;
            } else {
                swaps1First += zeros;
                ones++;
            }
        }
        return Math.min(swaps0First, swaps1First);""",
        "brute": """        n = len(nums)
        if n <= 300:
            inv10 = 0
            inv01 = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if nums[i] == 1 and nums[j] == 0:
                        inv10 += 1
                    elif nums[i] == 0 and nums[j] == 1:
                        inv01 += 1
            return min(inv10, inv01)
        z_pos = [i for i, v in enumerate(nums) if v == 0]
        o_pos = [i for i, v in enumerate(nums) if v == 1]
        c0 = sum(p - idx for idx, p in enumerate(z_pos))
        c1 = sum(p - idx for idx, p in enumerate(o_pos))
        return min(c0, c1)""",
        "visible": [
            {"nums": [1, 0, 1]},
            {"nums": [0, 0, 1, 1]},
            {"nums": [0, 1, 0, 1, 0]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [1, 1, 1, 1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 1, 1, 0, 0]},
            {"nums": [0, 1, 1, 1, 0, 0, 1, 0]},
            {"nums": [1, 0] * 25},
            {"nums": _rng_ints(7501, 2000, 0, 1)},
            {"nums": _rng_ints(7502, 4000, 0, 1)},
        ],
    },
    # 76
    {
        "slug": "76-sorting-three-groups",
        "title": "Sorting Three Groups",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given an integer array `nums` where every element belongs to `{1, 2, 3}`, in one operation you may remove any element from `nums` (or equivalently change it to another value in `{1, 2, 3}`). Return the minimum number of operations needed to make `nums` non-decreasing.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 3",
        ],
        "hints": [
            "Maintain three DP states `dp1`, `dp2`, and `dp3` representing the minimum operations needed so that the prefix processed so far is non-decreasing with all elements `<= 1`, `<= 2`, and `<= 3`, respectively.",
            "For each element `x`, update `dp1 += (x != 1)`, `dp2 = min(dp1, dp2 + (x != 2))`, and `dp3 = min(dp2, dp3 + (x != 3))`.",
        ],
        "explanations": [
            "Remove the first element (2) and the two 1s, or remove the 3 and two 2s; keeping [1, 2, 3] or [1, 1, 2] requires removing 3 elements.",
            "Remove the 3 at index 1 and the 2 at index 3 to leave [1, 2, 3], or remove the 3 at index 1 and 1 at index 2; minimum is 2 operations.",
            "Remove the single 1 at the end to leave [2, 2, 2, 3, 3], requiring 1 operation.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumOperations",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        dp1 = dp2 = dp3 = 0
        for x in nums:
            dp1 += 0 if x == 1 else 1
            dp2 = min(dp1, dp2 + (0 if x == 2 else 1))
            dp3 = min(dp2, dp3 + (0 if x == 3 else 1))
        return dp3""",
        "java": """        int dp1 = 0, dp2 = 0, dp3 = 0;
        for (int x : nums) {
            dp1 += (x == 1 ? 0 : 1);
            dp2 = Math.min(dp1, dp2 + (x == 2 ? 0 : 1));
            dp3 = Math.min(dp2, dp3 + (x == 3 ? 0 : 1));
        }
        return dp3;""",
        "brute": """        n = len(nums)
        if n <= 120:
            p1 = [0] * (n + 1)
            p2 = [0] * (n + 1)
            p3 = [0] * (n + 1)
            for i, x in enumerate(nums):
                p1[i + 1] = p1[i] + (1 if x == 1 else 0)
                p2[i + 1] = p2[i] + (1 if x == 2 else 0)
                p3[i + 1] = p3[i] + (1 if x == 3 else 0)
            best = 0
            for i in range(n + 1):
                for j in range(i, n + 1):
                    kept = p1[i] + (p2[j] - p2[i]) + (p3[n] - p3[j])
                    if kept > best:
                        best = kept
            return n - best
        tails = []
        for x in nums:
            idx = bisect.bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x
        return n - len(tails)""",
        "visible": [
            {"nums": [2, 1, 3, 2, 1]},
            {"nums": [1, 3, 2, 1, 3, 3]},
            {"nums": [2, 2, 2, 3, 3, 1]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [3]},
            {"nums": [1, 1, 2, 2, 3, 3]},
            {"nums": [3, 3, 2, 2, 1, 1]},
            {"nums": [3, 2, 1, 3, 2, 1, 3, 2, 1]},
            {"nums": [2, 2, 2, 2, 2]},
            {"nums": [1, 3, 1, 3, 1, 3, 2, 2, 2]},
            {"nums": _rng_ints(7601, 1500, 1, 3)},
            {"nums": _rng_ints(7602, 3000, 1, 3)},
        ],
    },
    # 77
    {
        "slug": "77-lsd-radix-sort-after-k-passes",
        "title": "LSD Radix Sort After K Passes",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Apple", "Oracle"],
        "desc": "Given an array of non-negative integers `nums` and a positive integer `k`, perform exactly `k` stable base-10 Least-Significant-Digit (LSD) radix sort passes on `nums` and return the resulting array. Pass 1 stably sorts by the `10^0` (ones) digit, pass 2 stably sorts by the `10^1` (tens) digit, ..., and pass `k` stably sorts by the `10^(k-1)` digit. Any missing leading digit of a shorter number is treated as `0`.",
        "cons": [
            "1 <= nums.length <= 5 * 10^4",
            "0 <= nums[i] <= 10^9",
            "1 <= k <= 10",
        ],
        "hints": [
            "In each pass `p` (`exp = 10^p`), use a counting sort of size 10 (`0..9`) to stably distribute elements into a temporary buffer.",
            "Use a 64-bit integer for `exp` (`long` in Java) so multiplying by `10` up to `k = 10` does not overflow 32-bit signed integers.",
        ],
        "explanations": [
            "After 1 pass (ones digit): 170(0), 90(0), 802(2), 2(2), 24(4), 45(5), 75(5), 66(6).",
            "After 2 passes (tens digit after ones): [802, 2, 24, 45, 66, 170, 75, 90].",
            "After 3 passes (hundreds digit), all numbers <= 999 are fully sorted: [2, 24, 45, 66, 75, 90, 170, 802].",
        ],
        "time": "O(k * n)",
        "space": "O(n)",
        "method": "lsdRadixSortPasses",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        arr = list(nums)
        n = len(arr)
        buf = [0] * n
        exp = 1
        for _ in range(k):
            cnt = [0] * 10
            for x in arr:
                cnt[(x // exp) % 10] += 1
            for d in range(1, 10):
                cnt[d] += cnt[d - 1]
            for i in range(n - 1, -1, -1):
                d = (arr[i] // exp) % 10
                cnt[d] -= 1
                buf[cnt[d]] = arr[i]
            arr, buf = buf, arr
            exp *= 10
        return arr""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] buf = new int[n];
        long exp = 1L;
        for (int pass = 0; pass < k; pass++) {
            int[] cnt = new int[10];
            for (int x : arr) {
                cnt[(int) ((x / exp) % 10)]++;
            }
            for (int d = 1; d < 10; d++) {
                cnt[d] += cnt[d - 1];
            }
            for (int i = n - 1; i >= 0; i--) {
                int d = (int) ((arr[i] / exp) % 10);
                buf[--cnt[d]] = arr[i];
            }
            int[] tmp = arr;
            arr = buf;
            buf = tmp;
            exp *= 10L;
        }
        return arr;""",
        "brute": """        mod = 10 ** k
        return sorted(nums, key=lambda x: x % mod)""",
        "visible": [
            {"nums": [170, 45, 75, 90, 802, 24, 2, 66], "k": 1},
            {"nums": [170, 45, 75, 90, 802, 24, 2, 66], "k": 2},
            {"nums": [170, 45, 75, 90, 802, 24, 2, 66], "k": 3},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [0, 0, 0], "k": 5},
            {"nums": [91, 81, 71, 61, 51], "k": 1},
            {"nums": [1000000000, 999999999, 0, 123456789, 23456789], "k": 10},
            {"nums": [1000000000, 999999999, 500000000, 100000000], "k": 9},
            {"nums": [523, 123, 923, 423, 23], "k": 2},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2, 1, 0], "k": 1},
            {"nums": _rng_ints(7701, 1500, 0, 100000), "k": 3},
            {"nums": _rng_ints(7702, 2000, 0, 1000000000), "k": 10},
        ],
    },
    # 78
    {
        "slug": "78-smaller-numbers-than-current",
        "title": "How Many Numbers Are Smaller Than the Current Number",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Apple", "Microsoft"],
        "desc": "Given an integer array `nums` where `0 <= nums[i] <= 100`, for each index `i` find how many elements `nums[j]` in the array are strictly smaller than `nums[i]` (i.e., `j != i` and `nums[j] < nums[i]`). Return the answers as an integer array of the same length.",
        "cons": [
            "2 <= nums.length <= 5 * 10^4",
            "0 <= nums[i] <= 100",
        ],
        "hints": [
            "Since every value lies in `[0, 100]`, count the frequency of each value in a fixed-size array `cnt[101]`.",
            "Convert `cnt` into a prefix sum array so `cnt[v - 1]` gives the exact count of numbers strictly less than `v` in `O(1)` time per element.",
        ],
        "explanations": [
            "For 8 there are 4 smaller numbers (1,2,2,3); for 1 there are 0; for 2 there is 1; for 3 there are 3.",
            "Values strictly smaller than 6, 5, 4, 8 are 2, 1, 0, 3 respectively.",
            "All elements are equal to 7, so no element is strictly smaller than any other.",
        ],
        "time": "O(n + R)",
        "space": "O(n + R)",
        "method": "smallerNumbersThanCurrent",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        cnt = [0] * 101
        for x in nums:
            cnt[x] += 1
        for v in range(1, 101):
            cnt[v] += cnt[v - 1]
        return [0 if x == 0 else cnt[x - 1] for x in nums]""",
        "java": """        int[] cnt = new int[101];
        for (int x : nums) {
            cnt[x]++;
        }
        for (int v = 1; v <= 100; v++) {
            cnt[v] += cnt[v - 1];
        }
        int[] res = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            res[i] = nums[i] == 0 ? 0 : cnt[nums[i] - 1];
        }
        return res;""",
        "brute": """        n = len(nums)
        if n <= 400:
            return [sum(1 for y in nums if y < x) for x in nums]
        s = sorted(nums)
        return [bisect.bisect_left(s, x) for x in nums]""",
        "visible": [
            {"nums": [8, 1, 2, 2, 3]},
            {"nums": [6, 5, 4, 8]},
            {"nums": [7, 7, 7, 7]},
        ],
        "hidden": [
            {"nums": [0, 0]},
            {"nums": [0, 100]},
            {"nums": [100, 0]},
            {"nums": [0, 1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1, 0]},
            {"nums": [100, 100, 99, 0, 0, 1]},
            {"nums": [50, 50, 50, 49, 51]},
            {"nums": _rng_ints(7801, 1500, 0, 100)},
            {"nums": _rng_ints(7802, 3000, 0, 100)},
        ],
    },
    # 79
    {
        "slug": "79-relative-sort-array",
        "title": "Relative Sort Array",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": "Given two integer arrays `arr1` and `arr2`, the elements of `arr2` are distinct and every element in `arr2` also appears in `arr1`. Sort the elements of `arr1` such that the relative ordering of items that appear in `arr2` matches their order in `arr2`. Elements that do not appear in `arr2` must be placed at the end of the result in ascending order.",
        "cons": [
            "1 <= arr1.length, arr2.length <= 10^4",
            "0 <= arr1[i], arr2[i] <= 1000",
            "All the elements of arr2 are distinct.",
            "Each arr2[i] is in arr1.",
        ],
        "hints": [
            "Because all values lie in `[0, 1000]`, tally the frequency of every element of `arr1` in a counting array `cnt[1001]`.",
            "First emit each value `v` of `arr2` `cnt[v]` times and zero out `cnt[v]`, then sweep `v = 0..1000` to append all remaining elements in ascending order.",
        ],
        "explanations": [
            "Elements in arr2 appear in order 2, 1, 4, 3, 9, 6 with their multiplicities, followed by leftover 7 and 19 in ascending order.",
            "Elements 22, 28, 8, 6 come first, followed by 17 and 44 in ascending order.",
            "Only 5 is in arr2; remaining elements [0, 1, 9] follow in ascending order.",
        ],
        "time": "O(n + m + R)",
        "space": "O(n + R)",
        "method": "relativeSortArray",
        "params": [("arr1", "int[]"), ("arr2", "int[]")],
        "ret": "int[]",
        "py": """        cnt = [0] * 1001
        for x in arr1:
            cnt[x] += 1
        res = []
        for x in arr2:
            if cnt[x]:
                res.extend([x] * cnt[x])
                cnt[x] = 0
        for v in range(1001):
            if cnt[v]:
                res.extend([v] * cnt[v])
        return res""",
        "java": """        int[] cnt = new int[1001];
        for (int x : arr1) {
            cnt[x]++;
        }
        int[] res = new int[arr1.length];
        int idx = 0;
        for (int x : arr2) {
            while (cnt[x] > 0) {
                res[idx++] = x;
                cnt[x]--;
            }
        }
        for (int v = 0; v <= 1000; v++) {
            while (cnt[v] > 0) {
                res[idx++] = v;
                cnt[v]--;
            }
        }
        return res;""",
        "brute": """        rank = {v: i for i, v in enumerate(arr2)}
        return sorted(arr1, key=lambda x: (0, rank[x]) if x in rank else (1, x))""",
        "visible": [
            {"arr1": [2, 3, 1, 3, 2, 4, 6, 7, 9, 2, 19], "arr2": [2, 1, 4, 3, 9, 6]},
            {"arr1": [28, 6, 22, 8, 44, 17], "arr2": [22, 28, 8, 6]},
            {"arr1": [9, 5, 1, 5, 0], "arr2": [5]},
        ],
        "hidden": [
            {"arr1": [0], "arr2": [0]},
            {"arr1": [1000, 0, 1000, 0], "arr2": [1000, 0]},
            {"arr1": [5, 5, 5, 5], "arr2": [5]},
            {"arr1": [1, 2, 3, 4, 5], "arr2": [5, 4, 3, 2, 1]},
            {"arr1": [10, 20, 30, 40, 50], "arr2": [30]},
            {"arr1": [1000, 999, 1, 0, 500, 500], "arr2": [500, 0]},
            {"arr1": [3, 3, 2, 2, 1, 1, 4, 0], "arr2": [2, 3]},
            {"arr1": _REL_1, "arr2": _REL_2},
            {"arr1": _REL_3, "arr2": _REL_4},
        ],
    },
    # 80
    {
        "slug": "80-sort-vowels-in-a-string",
        "title": "Sort Vowels in a String",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given a string `s` consisting of uppercase and lowercase English letters, permute `s` to form a new string `t` of the same length such that every consonant remains at its original index, and all vowels (`'A'`, `'E'`, `'I'`, `'O'`, `'U'`, `'a'`, `'e'`, `'i'`, `'o'`, `'u'`) are sorted in non-decreasing order of their ASCII values. Return the resulting string `t`.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of uppercase and lowercase English letters.",
        ],
        "hints": [
            "There are only 10 possible vowels, whose sorted ASCII order is `'A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u'`.",
            "Count the frequency of each of the 10 vowels in one pass, then scan `s` again replacing each vowel position with the next available vowel in ASCII order in `O(n)` total time.",
        ],
        "explanations": [
            "The vowels are 'e', 'E', 'e', 'o', 'e' -> sorted by ASCII: 'E', 'e', 'e', 'e', 'o', producing 'lEOtcede'.",
            "There are no vowels in 'lYmpH', so the string is unchanged.",
            "All characters are vowels; sorting by ASCII places uppercase before lowercase: 'AEIOUaeiou'.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sortVowels",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        order = "AEIOUaeiou"
        idx_map = {ch: i for i, ch in enumerate(order)}
        cnt = [0] * 10
        for ch in s:
            if ch in idx_map:
                cnt[idx_map[ch]] += 1
        out = []
        p = 0
        for ch in s:
            if ch in idx_map:
                while cnt[p] == 0:
                    p += 1
                out.append(order[p])
                cnt[p] -= 1
            else:
                out.append(ch)
        return "".join(out)""",
        "java": """        String order = "AEIOUaeiou";
        int[] cnt = new int[128];
        int n = s.length();
        char[] arr = s.toCharArray();
        for (char c : arr) {
            if (order.indexOf(c) >= 0) {
                cnt[c]++;
            }
        }
        int p = 0;
        for (int i = 0; i < n; i++) {
            if (order.indexOf(arr[i]) >= 0) {
                while (cnt[order.charAt(p)] == 0) {
                    p++;
                }
                char v = order.charAt(p);
                arr[i] = v;
                cnt[v]--;
            }
        }
        return new String(arr);""",
        "brute": """        vowels = set("AEIOUaeiou")
        vs = sorted(ch for ch in s if ch in vowels)
        it = iter(vs)
        return "".join(next(it) if ch in vowels else ch for ch in s)""",
        "visible": [
            {"s": "lEetcOde"},
            {"s": "lYmpH"},
            {"s": "uoieaUOIEA"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "Z"},
            {"s": "AEIOUaeiou"},
            {"s": "aeiouAEIOU"},
            {"s": "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"},
            {"s": "aAaAaAeEeEuUuU"},
            {"s": "SortingVowelsInAStringExample"},
            {"s": _rng_alpha_str(8001, 2000)},
            {"s": _rng_alpha_str(8002, 5000)},
        ],
    },
    # 81
    {
        "slug": "81-minimum-swaps-to-sort-permutation",
        "title": "Minimum Swaps to Sort a Permutation",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": "Given an integer array `nums` of length `n` that is a permutation of `[0, 1, ..., n - 1]`, return the minimum number of arbitrary swaps (swapping elements at any two indices) required to sort `nums` in ascending order `[0, 1, ..., n - 1]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums is a permutation of [0, 1, ..., nums.length - 1].",
        ],
        "hints": [
            "View `i -> nums[i]` as a directed graph where every node has in-degree 1 and out-degree 1, decomposing `nums` into disjoint cycles.",
            "Sorting a cycle of length `L` takes exactly `L - 1` swaps, so the minimum total swaps equals `n - number_of_cycles`.",
        ],
        "explanations": [
            "Two disjoint 2-cycles (0, 2) and (1, 3) take (2 - 1) + (2 - 1) = 2 swaps.",
            "A single 4-cycle (0 -> 1 -> 2 -> 3 -> 0) takes 4 - 1 = 3 swaps.",
            "Already sorted into 5 fixed points, requiring 0 swaps.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minSwapsPermutation",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or nums[i] == i:
                continue
            cycle_len = 0
            cur = i
            while not visited[cur]:
                visited[cur] = True
                cur = nums[cur]
                cycle_len += 1
            swaps += cycle_len - 1
        return swaps""",
        "java": """        int n = nums.length;
        boolean[] visited = new boolean[n];
        int swaps = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i] || nums[i] == i) continue;
            int cycleLen = 0;
            int cur = i;
            while (!visited[cur]) {
                visited[cur] = true;
                cur = nums[cur];
                cycleLen++;
            }
            swaps += cycleLen - 1;
        }
        return swaps;""",
        "brute": """        arr = list(nums)
        pos = [0] * len(arr)
        for i, v in enumerate(arr):
            pos[v] = i
        swaps = 0
        for i in range(len(arr)):
            if arr[i] != i:
                j = pos[i]
                pos[arr[i]] = j
                pos[i] = i
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
        return swaps""",
        "visible": [
            {"nums": [2, 3, 0, 1]},
            {"nums": [1, 2, 3, 0]},
            {"nums": [0, 1, 2, 3, 4]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1, 0]},
            {"nums": [4, 3, 2, 1, 0]},
            {"nums": [5, 4, 3, 2, 1, 0]},
            {"nums": [0, 2, 1, 4, 3, 6, 5]},
            {"nums": [1, 2, 0, 4, 5, 3, 6]},
            {"nums": [7, 0, 1, 2, 3, 4, 5, 6]},
            {"nums": _rng_perm(8101, 1500)},
            {"nums": _rng_perm(8102, 3000)},
        ],
    },
    # 82
    {
        "slug": "82-minimum-swaps-to-sort-distinct-array",
        "title": "Minimum Swaps to Sort Distinct Array",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": "Given an integer array `nums` of `n` distinct integers, return the minimum number of arbitrary swaps (swapping elements at any two indices) needed to sort `nums` in strictly increasing order.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "All elements of nums are distinct.",
        ],
        "hints": [
            "Pair each value with its original index and sort the pairs by value to determine where each element belongs in the sorted array.",
            "Follow the resulting permutation cycles: each cycle of length `L` requires `L - 1` swaps.",
        ],
        "explanations": [
            "Swapping 4 with 1 and 3 with 2 sorts [4, 3, 2, 1] in 2 swaps.",
            "Swapping 5 with 2 and 4 with 3 sorts [1, 5, 4, 3, 2] into [1, 2, 3, 4, 5] in 2 swaps.",
            "Already strictly increasing, so 0 swaps are needed.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minSwapsDistinct",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        order = sorted(range(n), key=lambda i: nums[i])
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or order[i] == i:
                continue
            cycle_len = 0
            cur = i
            while not visited[cur]:
                visited[cur] = True
                cur = order[cur]
                cycle_len += 1
            swaps += cycle_len - 1
        return swaps""",
        "java": """        int n = nums.length;
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        Arrays.sort(order, (a, b) -> Integer.compare(nums[a], nums[b]));
        boolean[] visited = new boolean[n];
        int swaps = 0;
        for (int i = 0; i < n; i++) {
            if (visited[i] || order[i] == i) continue;
            int cycleLen = 0;
            int cur = i;
            while (!visited[cur]) {
                visited[cur] = true;
                cur = order[cur];
                cycleLen++;
            }
            swaps += cycleLen - 1;
        }
        return swaps;""",
        "brute": """        rank = {v: i for i, v in enumerate(sorted(nums))}
        arr = [rank[v] for v in nums]
        pos = [0] * len(arr)
        for i, v in enumerate(arr):
            pos[v] = i
        swaps = 0
        for i in range(len(arr)):
            if arr[i] != i:
                j = pos[i]
                pos[arr[i]] = j
                pos[i] = i
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
        return swaps""",
        "visible": [
            {"nums": [4, 3, 2, 1]},
            {"nums": [1, 5, 4, 3, 2]},
            {"nums": [-10, -3, 0, 7, 15]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [10, -10]},
            {"nums": [10, 19, 6, 3, 5]},
            {"nums": [1000000000, -1000000000, 0]},
            {"nums": [20, 10, 40, 30, 60, 50]},
            {"nums": [5, 1, 2, 3, 4]},
            {"nums": [-1, -2, -3, -4, -5, -6, -7]},
            {"nums": _rng_distinct_ints(8201, 1500, -100000, 100000)},
            {"nums": _rng_distinct_ints(8202, 2500, -1000000000, 1000000000)},
        ],
    },
    # 83
    {
        "slug": "83-sort-by-modulo-k-swaps",
        "title": "Sortable by Modulo-K Index Swaps",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Amazon", "Atlassian", "Uber"],
        "desc": "Given an integer array `nums` of length `n` and a positive integer `k`, you may swap the elements at any two indices `i` and `j` as many times as you like if and only if `i % k == j % k`. Return `true` if `nums` can be sorted in non-decreasing order using such swaps, and `false` otherwise.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Indices with the same remainder `r = i % k` can be rearranged into any order among themselves, but no element can ever move to a different remainder class.",
            "Sort each residue group `r, r + k, r + 2k, ...` independently and place the sorted values back; `nums` is sortable if and only if the resulting array is non-decreasing.",
        ],
        "explanations": [
            "For k = 2, even indices [3, 1] sort to [1, 3] and odd indices [4, 2] sort to [2, 4], giving [1, 2, 3, 4], which is sorted.",
            "For k = 2, even indices [2, 3] stay [2, 3] and odd index [1] stays [1], giving [2, 1, 3], which is not sorted.",
            "For k = 1, any two indices share remainder 0, so every array can be sorted.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "canSortByModKSwaps",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "boolean",
        "py": """        n = len(nums)
        if k == 1:
            return True
        arr = list(nums)
        for r in range(k):
            group = sorted(arr[r::k])
            arr[r::k] = group
        return all(arr[i] <= arr[i + 1] for i in range(n - 1))""",
        "java": """        int n = nums.length;
        if (k == 1) return true;
        int[] arr = new int[n];
        for (int r = 0; r < k; r++) {
            int size = (n - 1 - r) / k + 1;
            int[] group = new int[size];
            for (int j = 0, idx = r; idx < n; j++, idx += k) {
                group[j] = nums[idx];
            }
            Arrays.sort(group);
            for (int j = 0, idx = r; idx < n; j++, idx += k) {
                arr[idx] = group[j];
            }
        }
        for (int i = 0; i < n - 1; i++) {
            if (arr[i] > arr[i + 1]) return false;
        }
        return true;""",
        "brute": """        target = sorted(nums)
        for r in range(k):
            if Counter(nums[r::k]) != Counter(target[r::k]):
                return False
        return True""",
        "visible": [
            {"nums": [3, 4, 1, 2], "k": 2},
            {"nums": [2, 1, 3], "k": 2},
            {"nums": [5, 1, 4, 2, 3], "k": 1},
        ],
        "hidden": [
            {"nums": [7], "k": 1},
            {"nums": [1, 2, 3, 4], "k": 4},
            {"nums": [1, 3, 2, 4], "k": 4},
            {"nums": [2, 2, 2, 2, 2], "k": 3},
            {"nums": [4, 2, 3, 1, 2, 3], "k": 3},
            {"nums": [-5, -1, -10, -2, 0, -3], "k": 2},
            {"nums": [1000000000, -1000000000, -1000000000, 1000000000], "k": 2},
            {"nums": _rng_mod_k_sortable(8301, 2000, 17, True), "k": 17},
            {"nums": _rng_mod_k_sortable(8302, 2000, 17, False), "k": 17},
        ],
    },
    # 84
    {
        "slug": "84-stable-sort-strings-by-length",
        "title": "Stable Sort Strings by Length",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Salesforce", "Adobe"],
        "desc": "Given an array of strings `words` where each string has length between `1` and `100`, return a new array containing the same strings sorted in non-decreasing order of string length. Strings with the same length must retain their original relative order from `words`.",
        "cons": [
            "1 <= words.length <= 10^4",
            "1 <= words[i].length <= 100",
            "words[i] consists of lowercase English letters.",
        ],
        "hints": [
            "Since string lengths are bounded in `[1, 100]`, create 101 buckets (one per length) instead of using a comparison sort.",
            "Append each word to `buckets[len(word)]` in order, then concatenate the buckets from length `1` to `100` to preserve stability in linear time.",
        ],
        "explanations": [
            "Lengths are [5, 3, 3, 2, 4]; grouping stably by length gives ['to', 'bat', 'cat', 'pear', 'apple'].",
            "All words have length 3, so their original order ['dog', 'ant', 'bee'] is preserved.",
            "Words are ordered from length 1 up to length 4.",
        ],
        "time": "O(n + L)",
        "space": "O(n + L)",
        "method": "sortStringsByLength",
        "params": [("words", "String[]")],
        "ret": "String[]",
        "py": """        buckets: List[List[str]] = [[] for _ in range(101)]
        for w in words:
            buckets[len(w)].append(w)
        res: List[str] = []
        for b in buckets:
            res.extend(b)
        return res""",
        "java": """        @SuppressWarnings("unchecked")
        List<String>[] buckets = new ArrayList[101];
        for (String w : words) {
            int len = w.length();
            if (buckets[len] == null) buckets[len] = new ArrayList<>();
            buckets[len].add(w);
        }
        String[] res = new String[words.length];
        int idx = 0;
        for (int len = 1; len <= 100; len++) {
            if (buckets[len] != null) {
                for (String w : buckets[len]) {
                    res[idx++] = w;
                }
            }
        }
        return res;""",
        "brute": """        return sorted(words, key=len)""",
        "visible": [
            {"words": ["apple", "bat", "cat", "to", "pear"]},
            {"words": ["dog", "ant", "bee"]},
            {"words": ["code", "a", "is", "fun"]},
        ],
        "hidden": [
            {"words": ["z"]},
            {"words": ["a" * 100, "b", "c" * 100, "d"]},
            {"words": ["same", "same", "same"]},
            {"words": ["a", "bb", "ccc", "dddd"]},
            {"words": ["dddd", "ccc", "bb", "a"]},
            {"words": ["zz", "aa", "mm", "bb", "cc"]},
            {"words": ["alpha", "be", "gamma", "de", "epsilon", "z"]},
            {"words": _rng_words(8401, 800, 1, 30)},
            {"words": _rng_words(8402, 1200, 1, 40)},
        ],
    },
    # 85
    {
        "slug": "85-count-ordered-color-triplets",
        "title": "Count Ordered 0-1-2 Triplets",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Meta", "Amazon", "Goldman Sachs"],
        "desc": "Given an integer array `nums` containing only `0`, `1`, and `2`, return the number of index triplets `(i, j, k)` satisfying `0 <= i < j < k < nums.length` such that `nums[i] == 0`, `nums[j] == 1`, and `nums[k] == 2`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is 0, 1, or 2.",
        ],
        "hints": [
            "Track three running 64-bit counters as you scan left to right: `c0` (number of `0`s seen), `c01` (number of ordered `0-1` pairs seen), and `c012` (number of ordered `0-1-2` triplets seen).",
            "Each `0` increments `c0`; each `1` adds `c0` to `c01`; each `2` adds `c01` to `c012`.",
        ],
        "explanations": [
            "Triplets (i, j, k) are (0,1,2), (0,1,5), (0,4,5), and (3,4,5), totaling 4.",
            "Every combination of two 0s, two 1s, and two 2s forms a valid triplet: 2 * 2 * 2 = 8.",
            "No 0 appears before a 1 before a 2, so the count is 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countColorTriplets",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        c0 = c01 = c012 = 0
        for x in nums:
            if x == 0:
                c0 += 1
            elif x == 1:
                c01 += c0
            else:
                c012 += c01
        return c012""",
        "java": """        long c0 = 0, c01 = 0, c012 = 0;
        for (int x : nums) {
            if (x == 0) {
                c0++;
            } else if (x == 1) {
                c01 += c0;
            } else {
                c012 += c01;
            }
        }
        return c012;""",
        "brute": """        n = len(nums)
        if n <= 80:
            ans = 0
            for i in range(n):
                if nums[i] != 0:
                    continue
                for j in range(i + 1, n):
                    if nums[j] != 1:
                        continue
                    for k in range(j + 1, n):
                        if nums[k] == 2:
                            ans += 1
            return ans
        rem2 = nums.count(2)
        seen0 = 0
        ans = 0
        for x in nums:
            if x == 0:
                seen0 += 1
            elif x == 1:
                ans += seen0 * rem2
            else:
                rem2 -= 1
        return ans""",
        "visible": [
            {"nums": [0, 1, 2, 0, 1, 2]},
            {"nums": [0, 0, 1, 1, 2, 2]},
            {"nums": [2, 1, 0, 2, 1, 0]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [0, 1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [0, 2, 1, 0, 2, 1]},
            {"nums": [0, 1, 0, 1, 2, 1, 2]},
            {"nums": [0] * 10 + [1] * 10 + [2] * 10},
            {"nums": [2, 0, 1, 2, 0, 1, 2, 0, 1]},
            {"nums": _rng_ints(8501, 2000, 0, 2)},
            {"nums": [0] * 1200 + [1] * 1200 + [2] * 1200},
        ],
    },
    # 86
    {
        "slug": "86-minimum-adjacent-swaps-group-three-colors",
        "title": "Minimum Adjacent Swaps to Group Three Colors",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": "Given an integer array `nums` containing only `0`, `1`, and `2`, you may swap two adjacent elements in one move. Return the minimum number of adjacent swaps needed so that all `0`s form a single contiguous block, all `1`s form a single contiguous block, and all `2`s form a single contiguous block, in ANY order of the three color blocks.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is 0, 1, or 2.",
        ],
        "hints": [
            "Precompute the `3 x 3` pairwise inversion table `inv[a][b]`, the number of index pairs `i < j` with `nums[i] == a` and `nums[j] == b`, in a single `O(n)` pass.",
            "For any target block ordering `(p0, p1, p2)` of the 6 permutations of `(0, 1, 2)`, the exact minimum adjacent swaps is `inv[p1][p0] + inv[p2][p0] + inv[p2][p1]`; return the minimum over all 6 permutations.",
        ],
        "explanations": [
            "Moving the trailing 0 left twice yields [0, 0, 2, 1] in 2 adjacent swaps, which is the minimum across all color orderings.",
            "All three colors are already contiguous blocks (order 2, 0, 1), so 0 swaps are needed.",
            "For [0, 1, 2, 0, 1, 2], any block order requires 3 swaps (e.g., [0, 0, 1, 1, 2, 2] takes 3 adjacent swaps).",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minAdjacentSwapsThreeColors",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        cnt = [0, 0, 0]
        inv = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for x in nums:
            for prev in range(3):
                if prev != x:
                    inv[prev][x] += cnt[prev]
            cnt[x] += 1
        perms = (
            (0, 1, 2),
            (0, 2, 1),
            (1, 0, 2),
            (1, 2, 0),
            (2, 0, 1),
            (2, 1, 0),
        )
        return min(inv[b][a] + inv[c][a] + inv[c][b] for a, b, c in perms)""",
        "java": """        long[] cnt = new long[3];
        long[][] inv = new long[3][3];
        for (int x : nums) {
            for (int prev = 0; prev < 3; prev++) {
                if (prev != x) {
                    inv[prev][x] += cnt[prev];
                }
            }
            cnt[x]++;
        }
        int[][] perms = {
            {0, 1, 2}, {0, 2, 1}, {1, 0, 2},
            {1, 2, 0}, {2, 0, 1}, {2, 1, 0}
        };
        long best = Long.MAX_VALUE;
        for (int[] p : perms) {
            long cost = inv[p[1]][p[0]] + inv[p[2]][p[0]] + inv[p[2]][p[1]];
            if (cost < best) best = cost;
        }
        return best;""",
        "brute": """        from itertools import permutations
        n = len(nums)
        best = None
        for perm in permutations((0, 1, 2)):
            rank = {c: i for i, c in enumerate(perm)}
            if n <= 200:
                cost = 0
                for i in range(n):
                    ri = rank[nums[i]]
                    for j in range(i + 1, n):
                        if ri > rank[nums[j]]:
                            cost += 1
            else:
                seen = [0, 0, 0]
                cost = 0
                for x in nums:
                    rx = rank[x]
                    for r in range(rx + 1, 3):
                        cost += seen[r]
                    seen[rx] += 1
            if best is None or cost < best:
                best = cost
        return best""",
        "visible": [
            {"nums": [0, 2, 1, 0]},
            {"nums": [2, 2, 0, 0, 1, 1]},
            {"nums": [0, 1, 2, 0, 1, 2]},
        ],
        "hidden": [
            {"nums": [2]},
            {"nums": [1, 1, 1, 1]},
            {"nums": [0, 2, 0, 2, 0]},
            {"nums": [1, 0, 2, 1, 2, 0, 1]},
            {"nums": [2, 0, 1, 2, 0, 1, 2, 0, 1]},
            {"nums": [0, 1, 0, 2, 1, 2, 0, 1, 2, 0]},
            {"nums": [2, 2, 1, 0, 2, 1, 0, 0]},
            {"nums": _rng_ints(8601, 2000, 0, 2)},
            {"nums": _rng_ints(8602, 4000, 0, 2)},
        ],
    },
    # 87
    {
        "slug": "87-counting-sort-kth-smallest-bounded",
        "title": "Counting Sort Kth Smallest in Bounded Range",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Microsoft", "Apple", "Oracle"],
        "desc": "Given an integer array `nums` where every element satisfies `-1000 <= nums[i] <= 1000` and a 1-indexed integer `k` (`1 <= k <= nums.length`), return the `k`-th smallest element in `nums` (counting duplicate occurrences). Achieve `O(n + R)` time complexity where `R = 2001` is the value range.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-1000 <= nums[i] <= 1000",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Shift every value by `OFFSET = 1000` so `-1000..1000` maps to indices `0..2000` in a frequency array.",
            "Scan the frequency array from `0` to `2000`, adding counts to a running total until it reaches or exceeds `k`, then return `index - OFFSET`.",
        ],
        "explanations": [
            "Sorted order is [-5, -1, 0, 3, 7]; the 3rd smallest element is 0.",
            "Sorted order is [2, 2, 2, 5, 5]; the 4th smallest element is 5.",
            "The 1st smallest element is the minimum value -1000.",
        ],
        "time": "O(n + R)",
        "space": "O(R)",
        "method": "kthSmallestBounded",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        offset = 1000
        cnt = [0] * 2001
        for x in nums:
            cnt[x + offset] += 1
        seen = 0
        for i, c in enumerate(cnt):
            seen += c
            if seen >= k:
                return i - offset
        return 0""",
        "java": """        int offset = 1000;
        int[] cnt = new int[2001];
        for (int x : nums) {
            cnt[x + offset]++;
        }
        int seen = 0;
        for (int i = 0; i < cnt.length; i++) {
            seen += cnt[i];
            if (seen >= k) {
                return i - offset;
            }
        }
        return 0;""",
        "brute": """        return sorted(nums)[k - 1]""",
        "visible": [
            {"nums": [7, -5, 3, 0, -1], "k": 3},
            {"nums": [5, 2, 5, 2, 2], "k": 4},
            {"nums": [1000, -1000, 0], "k": 1},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [-1000, -1000, -1000], "k": 2},
            {"nums": [1000, 999, -999, -1000], "k": 4},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 6},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 1},
            {"nums": [-50, 50, -50, 50, 0, 0], "k": 3},
            {"nums": [-1000, 1000], "k": 2},
            {"nums": _rng_ints(8701, 2000, -1000, 1000), "k": 1000},
            {"nums": _rng_ints(8702, 3500, -1000, 1000), "k": 3499},
        ],
    },
    # 88
    {
        "slug": "88-reorder-data-in-log-files",
        "title": "Reorder Data in Log Files",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Bloomberg"],
        "desc": "You are given an array of `logs`. Each log is a space-delimited string of words where the first word is an alphanumeric identifier. There are two types of logs: letter-logs (all words after the identifier consist of lowercase English letters) and digit-logs (all words after the identifier consist of digits). Reorder the logs so that: (1) all letter-logs come before all digit-logs; (2) letter-logs are sorted lexicographically by their contents, and if their contents are the same, sorted lexicographically by their identifiers; (3) digit-logs maintain their original relative ordering. Return the reordered array of logs.",
        "cons": [
            "1 <= logs.length <= 1000",
            "3 <= logs[i].length <= 100",
            "All tokens of logs[i] are separated by a single space.",
            "Every log has an identifier and at least one word after the identifier.",
        ],
        "hints": [
            "Split each log at the first space into `(identifier, content)` and inspect `content[0]` to classify whether it is a digit-log or a letter-log.",
            "Collect letter-logs and digit-logs separately, sort only the letter-logs by `(content, identifier)`, and append the untouched digit-logs at the end.",
        ],
        "explanations": [
            "Letter-logs sort by content ('art can', 'own kit dig', 'art zero') before digit-logs which stay in original order.",
            "Letter-logs 'g1 act car', 'a8 act zoo', 'ab1 off key dog' precede digit-logs 'a1 9 2 3 1' and 'zo4 4 7'.",
            "Identical contents 'same content' are broken by identifier ('a1' < 'b2').",
        ],
        "time": "O(m * n log n)",
        "space": "O(m * n)",
        "method": "reorderLogFiles",
        "params": [("logs", "String[]")],
        "ret": "String[]",
        "py": """        letters = []
        digits = []
        for log in logs:
            ident, content = log.split(" ", 1)
            if content[0].isdigit():
                digits.append(log)
            else:
                letters.append((content, ident, log))
        letters.sort(key=lambda item: (item[0], item[1]))
        return [item[2] for item in letters] + digits""",
        "java": """        List<String> letters = new ArrayList<>();
        List<String> digits = new ArrayList<>();
        for (String log : logs) {
            int sp = log.indexOf(' ');
            if (Character.isDigit(log.charAt(sp + 1))) {
                digits.add(log);
            } else {
                letters.add(log);
            }
        }
        letters.sort((a, b) -> {
            int sa = a.indexOf(' ');
            int sb = b.indexOf(' ');
            int cmp = a.substring(sa + 1).compareTo(b.substring(sb + 1));
            if (cmp != 0) return cmp;
            return a.substring(0, sa).compareTo(b.substring(0, sb));
        });
        String[] res = new String[logs.length];
        int idx = 0;
        for (String s : letters) res[idx++] = s;
        for (String s : digits) res[idx++] = s;
        return res;""",
        "brute": """        from functools import cmp_to_key
        indexed = list(enumerate(logs))
        def cmp(p1, p2):
            i1, s1 = p1
            i2, s2 = p2
            id1, c1 = s1.split(" ", 1)
            id2, c2 = s2.split(" ", 1)
            d1, d2 = c1[0].isdigit(), c2[0].isdigit()
            if not d1 and not d2:
                if c1 != c2:
                    return -1 if c1 < c2 else 1
                if id1 != id2:
                    return -1 if id1 < id2 else 1
                return i1 - i2
            if d1 and d2:
                return i1 - i2
            return 1 if d1 else -1
        indexed.sort(key=cmp_to_key(cmp))
        return [s for _, s in indexed]""",
        "visible": [
            {"logs": ["dig1 8 1 5 1", "let1 art can", "dig2 3 6", "let2 own kit dig", "let3 art zero"]},
            {"logs": ["a1 9 2 3 1", "g1 act car", "zo4 4 7", "ab1 off key dog", "a8 act zoo"]},
            {"logs": ["b2 same content", "d1 1 2", "a1 same content", "d0 0 9"]},
        ],
        "hidden": [
            {"logs": ["a1 0"]},
            {"logs": ["a1 alpha"]},
            {"logs": ["d2 5 6", "d1 1 2", "d3 9 0"]},
            {"logs": ["z1 a b", "a1 a b", "m1 a b"]},
            {"logs": ["a2 act", "a10 act", "a1 act"]},
            {"logs": ["id1 a", "id2 a a", "id3 a b", "id0 1"]},
            {"logs": ["let2 own kit dig", "let1 art can", "let3 art can", "dig1 8 1", "dig0 2 3"]},
            {"logs": _rng_logs(8801, 200)},
            {"logs": _rng_logs(8802, 500)},
        ],
    },
    # 89
    {
        "slug": "89-sort-array-by-increasing-frequency",
        "title": "Sort Array by Increasing Frequency",
        "difficulty": "Easy",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Google", "Meta", "Uber"],
        "desc": "Given an integer array `nums`, sort the array in increasing order based on the frequency of each value. If multiple values have the same frequency, sort those values in decreasing order of value. Return the sorted array.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "-1000 <= nums[i] <= 1000",
        ],
        "hints": [
            "First count the frequency of every value in `nums` using a hash map or offset frequency array.",
            "Sort elements using the composite key `(frequency[x], -x)` so lower frequencies come first and ties break by larger values.",
        ],
        "explanations": [
            "3 has frequency 1, 1 has frequency 2, and 2 has frequency 3 -> [3, 1, 1, 2, 2, 2].",
            "2 and 3 both have frequency 2 (3 before 2), while 1 has frequency 1 -> [1, 3, 3, 2, 2].",
            "Frequencies are 1 (for 5 and -1), 2 (for 4 and -6), and 3 (for 1); ties break descending, giving [5, -1, 4, 4, -6, -6, 1, 1, 1].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "frequencySort",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        freq = Counter(nums)
        return sorted(nums, key=lambda x: (freq[x], -x))""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) {
            freq.merge(x, 1, Integer::sum);
        }
        Integer[] boxed = new Integer[nums.length];
        for (int i = 0; i < nums.length; i++) boxed[i] = nums[i];
        Arrays.sort(boxed, (a, b) -> {
            int fa = freq.get(a), fb = freq.get(b);
            if (fa != fb) return Integer.compare(fa, fb);
            return Integer.compare(b, a);
        });
        int[] res = new int[nums.length];
        for (int i = 0; i < nums.length; i++) res[i] = boxed[i];
        return res;""",
        "brute": """        freq = Counter(nums)
        buckets = defaultdict(list)
        for v, f in freq.items():
            buckets[f].append(v)
        out = []
        for f in range(1, len(nums) + 1):
            for v in sorted(buckets[f], reverse=True):
                out.extend([v] * f)
        return out""",
        "visible": [
            {"nums": [1, 1, 2, 2, 2, 3]},
            {"nums": [2, 3, 1, 3, 2]},
            {"nums": [-1, 1, -6, 4, 5, -6, 1, 4, 1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [-1000, 1000, 0]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [-2, -2, -1, -1, 0, 0]},
            {"nums": [10, 10, 10, -10, -10, 0, 0, 0]},
            {"nums": _rng_ints(8901, 1500, -50, 50)},
            {"nums": _rng_ints(8902, 2500, -1000, 1000)},
        ],
    },
    # 90
    {
        "slug": "90-sort-the-jumbled-numbers",
        "title": "Sort the Jumbled Numbers",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Apple", "Microsoft"],
        "desc": "You are given a 0-indexed integer array `mapping` of length `10` where `mapping[d]` is the mapped digit for digit `d` (`0 <= d <= 9`), and an array of non-negative integers `nums`. The mapped value of a number is obtained by replacing each decimal digit `d` with `mapping[d]` (ignoring leading zeros in the resulting integer, with all-zero mapped digits evaluating to `0`). Return `nums` sorted in non-decreasing order based on their mapped values. Elements with the same mapped value must keep their original relative order, and the returned array must contain the original values from `nums`.",
        "cons": [
            "mapping.length == 10",
            "0 <= mapping[i] <= 9",
            "All values of mapping are unique.",
            "1 <= nums.length <= 3 * 10^4",
            "0 <= nums[i] < 10^9",
        ],
        "hints": [
            "Write a helper `mappedValue(x)` that handles `x == 0` explicitly (returning `mapping[0]`) and otherwise extracts digits from least to most significant.",
            "Precompute `(mappedValue(nums[i]), i)` for each element and sort by that pair so ties break strictly by original index `i`.",
        ],
        "explanations": [
            "991 maps to 669, 338 maps to 007 (7), and 38 maps to 07 (7); 338 stays before 38, giving [338, 38, 991].",
            "With the identity mapping, 789, 456, and 123 map to themselves and sort to [123, 456, 789].",
            "0 maps to 9 and 9 maps to 0, so [0, 9, 90] maps to [9, 0, 9] -> [9, 0, 90].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "sortJumbled",
        "params": [("mapping", "int[]"), ("nums", "int[]")],
        "ret": "int[]",
        "py": """        def map_val(x: int) -> int:
            if x == 0:
                return mapping[0]
            res = 0
            place = 1
            while x > 0:
                res += mapping[x % 10] * place
                place *= 10
                x //= 10
            return res

        pairs = [(map_val(x), i, x) for i, x in enumerate(nums)]
        pairs.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in pairs]""",
        "java": """        int n = nums.length;
        long[][] pairs = new long[n][2];
        for (int i = 0; i < n; i++) {
            pairs[i][0] = mapVal(mapping, nums[i]);
            pairs[i][1] = i;
        }
        Arrays.sort(pairs, (a, b) -> {
            if (a[0] != b[0]) return Long.compare(a[0], b[0]);
            return Long.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        for (int i = 0; i < n; i++) {
            res[i] = nums[(int) pairs[i][1]];
        }
        return res;""",
        "java_extra": """    private long mapVal(int[] mapping, int x) {
        if (x == 0) return mapping[0];
        long res = 0;
        long place = 1;
        while (x > 0) {
            res += mapping[x % 10] * place;
            place *= 10;
            x /= 10;
        }
        return res;
    }""",
        "brute": """        def mv(x):
            return int("".join(str(mapping[int(c)]) for c in str(x)))
        return sorted(nums, key=mv)""",
        "visible": [
            {"mapping": [8, 9, 4, 0, 2, 1, 3, 5, 7, 6], "nums": [991, 338, 38]},
            {"mapping": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "nums": [789, 456, 123]},
            {"mapping": [9, 8, 7, 6, 5, 4, 3, 2, 1, 0], "nums": [0, 9, 90]},
        ],
        "hidden": [
            {"mapping": [5, 4, 3, 2, 1, 0, 9, 8, 7, 6], "nums": [0]},
            {"mapping": [1, 0, 2, 3, 4, 5, 6, 7, 8, 9], "nums": [1, 11, 111, 0]},
            {"mapping": [0, 9, 8, 7, 6, 5, 4, 3, 2, 1], "nums": [999999999, 100000000, 0, 10]},
            {"mapping": [9, 0, 1, 2, 3, 4, 5, 6, 7, 8], "nums": [12, 112, 1112, 2]},
            {"mapping": [2, 3, 4, 5, 6, 7, 8, 9, 0, 1], "nums": [8, 88, 888, 80, 0]},
            {"mapping": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "nums": [5, 5, 5, 5]},
            {"mapping": [7, 6, 5, 4, 3, 2, 1, 0, 9, 8], "nums": [70, 7, 77, 707, 770]},
            {"mapping": [8, 9, 4, 0, 2, 1, 3, 5, 7, 6], "nums": _rng_ints(9001, 1500, 0, 100000)},
            {"mapping": [9, 8, 7, 6, 5, 4, 3, 2, 1, 0], "nums": _rng_ints(9002, 2000, 0, 999999999)},
        ],
    },
    # 91
    {
        "slug": "91-sort-the-students-by-kth-score",
        "title": "Sort the Students by Their Kth Score",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Microsoft", "Meta", "Adobe"],
        "desc": "There is a class with `m` students and `n` exams represented by a 0-indexed `m x n` integer matrix `score`, where `score[i][j]` is the score of the `i`-th student in the `j`-th exam. All scores in column `k` are distinct. Given `score` and an integer `k`, sort the rows of `score` in descending order based on their score in the `k`-th exam and return the resulting matrix.",
        "cons": [
            "1 <= m, n <= 250",
            "1 <= score[i][j] <= 10^5",
            "All values in column k of score are distinct.",
            "0 <= k < n",
        ],
        "hints": [
            "Each student is represented by a row reference, so sorting rows only swaps row references without copying individual cells during comparisons.",
            "Pass a custom comparator comparing `rowB[k]` with `rowA[k]` (descending order).",
        ],
        "explanations": [
            "Column 2 values are [9, 11, 3], so rows are ordered 11 -> 9 -> 3.",
            "Column 0 values are [3, 5], so row [5, 6] comes before [3, 4].",
            "Only one row exists, so the matrix is unchanged.",
        ],
        "time": "O(m log m)",
        "space": "O(m)",
        "method": "sortTheStudents",
        "params": [("score", "int[][]"), ("k", "int")],
        "ret": "int[][]",
        "py": """        return sorted(score, key=lambda row: row[k], reverse=True)""",
        "java": """        int m = score.length;
        int[][] res = new int[m][];
        for (int i = 0; i < m; i++) {
            res[i] = score[i];
        }
        Arrays.sort(res, (a, b) -> Integer.compare(b[k], a[k]));
        return res;""",
        "brute": """        rows = [list(r) for r in score]
        m = len(rows)
        for i in range(m):
            best = i
            for j in range(i + 1, m):
                if rows[j][k] > rows[best][k]:
                    best = j
            rows[i], rows[best] = rows[best], rows[i]
        return rows""",
        "visible": [
            {"score": [[10, 6, 9, 1], [7, 5, 11, 2], [4, 8, 3, 15]], "k": 2},
            {"score": [[3, 4], [5, 6]], "k": 0},
            {"score": [[42, 17, 99]], "k": 1},
        ],
        "hidden": [
            {"score": [[1]], "k": 0},
            {"score": [[1], [3], [2], [5], [4]], "k": 0},
            {"score": [[1, 10], [2, 20], [3, 30]], "k": 1},
            {"score": [[3, 30], [2, 20], [1, 10]], "k": 1},
            {"score": [[100, 1, 50], [100, 3, 40], [100, 2, 60]], "k": 1},
            {"score": [[5, 9, 100000], [5, 9, 1], [5, 9, 50000]], "k": 2},
            {"score": [[10, 20, 30, 40], [15, 25, 35, 10], [5, 50, 1, 90], [2, 3, 4, 5]], "k": 3},
            {"score": _rng_student_scores(9101, 80, 12, 7), "k": 7},
            {"score": _rng_student_scores(9102, 150, 10, 0), "k": 0},
        ],
    },
    # 92
    {
        "slug": "92-sort-even-and-odd-indices-independently",
        "title": "Sort Even and Odd Indices Independently",
        "difficulty": "Easy",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Google", "Meta", "Oracle"],
        "desc": "Given a 0-indexed integer array `nums`, rearrange its values according to two independent rules: (1) sort the values at odd indices of `nums` in non-increasing order, and (2) sort the values at even indices of `nums` in non-decreasing order. Return the resulting array.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Extract elements at even indices (`0, 2, 4, ...`) and odd indices (`1, 3, 5, ...`) into two separate arrays.",
            "Sort the even-index array ascending and the odd-index array descending, then write them back into their respective parity positions.",
        ],
        "explanations": [
            "Even indices [4, 2] become [2, 4] and odd indices [1, 3] become [3, 1], giving [2, 3, 4, 1].",
            "Only one even index and one odd index exist, so [2, 1] stays [2, 1].",
            "Even indices [9, 3, 1] sort ascending to [1, 3, 9]; odd indices [2, 8] sort descending to [8, 2].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "sortEvenOdd",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        res = list(nums)
        res[0::2] = sorted(res[0::2])
        res[1::2] = sorted(res[1::2], reverse=True)
        return res""",
        "java": """        int n = nums.length;
        int evenLen = (n + 1) / 2;
        int oddLen = n / 2;
        int[] evens = new int[evenLen];
        int[] odds = new int[oddLen];
        for (int i = 0; i < n; i++) {
            if ((i & 1) == 0) evens[i / 2] = nums[i];
            else odds[i / 2] = nums[i];
        }
        Arrays.sort(evens);
        Arrays.sort(odds);
        int[] res = new int[n];
        for (int i = 0; i < evenLen; i++) res[2 * i] = evens[i];
        for (int i = 0; i < oddLen; i++) res[2 * i + 1] = odds[oddLen - 1 - i];
        return res;""",
        "brute": """        n = len(nums)
        arr = list(nums)
        if n <= 300:
            for i in range(0, n, 2):
                for j in range(i + 2, n, 2):
                    if arr[j] < arr[i]:
                        arr[i], arr[j] = arr[j], arr[i]
            for i in range(1, n, 2):
                for j in range(i + 2, n, 2):
                    if arr[j] > arr[i]:
                        arr[i], arr[j] = arr[j], arr[i]
            return arr
        evens = sorted(arr[i] for i in range(0, n, 2))
        odds = sorted((arr[i] for i in range(1, n, 2)), reverse=True)
        out = []
        for i in range(n):
            out.append(evens[i // 2] if i % 2 == 0 else odds[i // 2])
        return out""",
        "visible": [
            {"nums": [4, 1, 2, 3]},
            {"nums": [2, 1]},
            {"nums": [9, 2, 3, 8, 1]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [6, 5, 4, 3, 2, 1]},
            {"nums": [-10, -5, -20, -1, 0, -100]},
            {"nums": [1000000000, -1000000000, -1000000000, 1000000000]},
            {"nums": [3, 1, 3, 1, 2, 2, 1, 3]},
            {"nums": _rng_ints(9201, 1500, -100000, 100000)},
            {"nums": _rng_ints(9202, 2500, -1000000000, 1000000000)},
        ],
    },
    # 93
    {
        "slug": "93-sort-semantic-versions",
        "title": "Sort Semantic Versions",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Atlassian", "Microsoft", "Apple"],
        "desc": "Given an array of version strings `versions` where each string consists of one or more non-negative integer components separated by dots `'.'` (for example, `\"1.02.0\"`, `\"1.2\"`, `\"2.0.1\"`), sort `versions` in ascending numerical order by comparing components from left to right. Missing trailing components are treated as `0`, and leading zeros within a component are ignored when comparing numerically. If two version strings are numerically equal (such as `\"1.2\"` and `\"1.02.0\"`), break ties first by shorter string length, and if their lengths are also equal, lexicographically by ASCII order. Return the sorted array of strings.",
        "cons": [
            "1 <= versions.length <= 5000",
            "1 <= versions[i].length <= 50",
            "versions[i] consists of digits and '.', with no leading, trailing, or consecutive dots.",
            "Every numeric component fits in a 32-bit signed non-negative integer (0 <= component <= 10^9).",
        ],
        "hints": [
            "Parse each version into a list of integer components and strip all trailing zeros; two versions are numerically equal if and only if their trimmed integer tuples are identical.",
            "Comparing trimmed non-negative integer tuples lexicographically matches padded-zero numerical comparison exactly; append `(len(s), s)` to the sort key for deterministic tie-breaking.",
        ],
        "explanations": [
            "Numerically 1.2 == 1.02.0 < 1.10 < 2.0.1; between '1.2' and '1.02.0', shorter length '1.2' comes first.",
            "All three versions equal 0 numerically; tie-breaking orders by length ('0' < '00' < '0.0').",
            "Comparing components numerically puts 1.2.3 before 1.10.1 and 1.10.1 before 1.10.2.",
        ],
        "time": "O(n * L log n)",
        "space": "O(n * L)",
        "method": "sortVersions",
        "params": [("versions", "String[]")],
        "ret": "String[]",
        "py": """        def key_fn(v: str):
            parts = [int(p) for p in v.split(".")]
            while parts and parts[-1] == 0:
                parts.pop()
            return (parts, len(v), v)

        return sorted(versions, key=key_fn)""",
        "java": """        int n = versions.length;
        int[][] keys = new int[n][];
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            String[] segs = versions[i].split("\\\\.");
            int end = segs.length;
            int[] nums = new int[end];
            for (int j = 0; j < end; j++) {
                nums[j] = Integer.parseInt(segs[j]);
            }
            while (end > 0 && nums[end - 1] == 0) {
                end--;
            }
            keys[i] = Arrays.copyOf(nums, end);
        }
        Arrays.sort(idx, (a, b) -> {
            int[] ka = keys[a], kb = keys[b];
            int lim = Math.min(ka.length, kb.length);
            for (int i = 0; i < lim; i++) {
                if (ka[i] != kb[i]) return Integer.compare(ka[i], kb[i]);
            }
            if (ka.length != kb.length) return Integer.compare(ka.length, kb.length);
            String sa = versions[a], sb = versions[b];
            if (sa.length() != sb.length()) return Integer.compare(sa.length(), sb.length());
            return sa.compareTo(sb);
        });
        String[] res = new String[n];
        for (int i = 0; i < n; i++) res[i] = versions[idx[i]];
        return res;""",
        "brute": """        from functools import cmp_to_key
        def cmp(a, b):
            pa = [int(x) for x in a.split(".")]
            pb = [int(x) for x in b.split(".")]
            m = max(len(pa), len(pb))
            for i in range(m):
                va = pa[i] if i < len(pa) else 0
                vb = pb[i] if i < len(pb) else 0
                if va != vb:
                    return -1 if va < vb else 1
            if len(a) != len(b):
                return -1 if len(a) < len(b) else 1
            if a != b:
                return -1 if a < b else 1
            return 0
        return sorted(versions, key=cmp_to_key(cmp))""",
        "visible": [
            {"versions": ["1.10", "1.02.0", "2.0.1", "1.2"]},
            {"versions": ["0.0", "00", "0"]},
            {"versions": ["1.10.2", "1.2.3", "1.10.1"]},
        ],
        "hidden": [
            {"versions": ["0"]},
            {"versions": ["1.0.0", "1.0", "1", "01.0", "1.00"]},
            {"versions": ["0.1", "0.0.1", "0.0.0.1", "1"]},
            {"versions": ["10.0.0", "2.0.0", "1.9.9", "1.10.0"]},
            {"versions": ["1000000000.0", "999999999.999999999", "1000000000"]},
            {"versions": ["1.02", "1.2.0", "01.2", "1.2"]},
            {"versions": ["2.1", "2.1", "2.01", "2.1.0"]},
            {"versions": _rng_versions(9301, 500)},
            {"versions": _rng_versions(9302, 1200)},
        ],
    },
    # 94
    {
        "slug": "94-queue-reconstruction-by-height",
        "title": "Queue Reconstruction by Height",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "You are given an array `people` where `people[i] = [h_i, k_i]` describes the `i`-th person in a queue: they have height `h_i` and there are exactly `k_i` other people standing in front of them who have a height greater than or equal to `h_i`. Reconstruct and return the queue represented by `people`.",
        "cons": [
            "1 <= people.length <= 2000",
            "0 <= h_i <= 10^6",
            "0 <= k_i < people.length",
            "It is guaranteed that the queue can be reconstructed.",
        ],
        "hints": [
            "Sorting by `(height ascending, k descending)` lets you place shorter people into their final indices first: a person with `(h, k)` must occupy the `(k + 1)`-th currently empty slot.",
            "Using a Fenwick tree (Binary Indexed Tree) with binary lifting finds and marks the `(k + 1)`-th empty slot in `O(log n)` time, yielding an `O(n log n)` solution.",
        ],
        "explanations": [
            "Each person in [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]] has the exact required count of taller-or-equal people ahead of them.",
            "Queue [[4,0],[5,0],[2,2],[3,2],[1,4],[6,0]] satisfies every person's (h, k) constraint.",
            "All people have height 5, so they appear in order of k = 0, 1, 2.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "reconstructQueue",
        "params": [("people", "int[][]")],
        "ret": "int[][]",
        "py": """        n = len(people)
        arr = sorted(people, key=lambda p: (p[0], -p[1]))
        bit = [0] * (n + 1)
        for i in range(1, n + 1):
            bit[i] += 1
            j = i + (i & -i)
            if j <= n:
                bit[j] += bit[i]
        res = [None] * n
        max_bit = 1
        while (max_bit << 1) <= n:
            max_bit <<= 1
        for p in arr:
            target = p[1] + 1
            idx = 0
            step = max_bit
            while step > 0:
                nxt = idx + step
                if nxt <= n and bit[nxt] < target:
                    target -= bit[nxt]
                    idx = nxt
                step >>= 1
            pos = idx  # 0-based slot = (idx + 1) - 1
            res[pos] = p
            u = pos + 1
            while u <= n:
                bit[u] -= 1
                u += u & -u
        return res""",
        "java": """        int n = people.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = people[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] bit = new int[n + 1];
        for (int i = 1; i <= n; i++) {
            bit[i] += 1;
            int j = i + (i & -i);
            if (j <= n) bit[j] += bit[i];
        }
        int maxBit = Integer.highestOneBit(n);
        int[][] res = new int[n][];
        for (int[] p : arr) {
            int target = p[1] + 1;
            int idx = 0;
            for (int step = maxBit; step > 0; step >>= 1) {
                int nxt = idx + step;
                if (nxt <= n && bit[nxt] < target) {
                    target -= bit[nxt];
                    idx = nxt;
                }
            }
            res[idx] = p;
            for (int u = idx + 1; u <= n; u += u & -u) {
                bit[u]--;
            }
        }
        return res;""",
        "brute": """        arr = sorted(people, key=lambda p: (-p[0], p[1]))
        res = []
        for p in arr:
            res.insert(p[1], p)
        return res""",
        "visible": [
            {"people": [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]},
            {"people": [[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]},
            {"people": [[5, 2], [5, 0], [5, 1]]},
        ],
        "hidden": [
            {"people": [[0, 0]]},
            {"people": [[10, 0], [20, 0]]},
            {"people": [[10, 1], [20, 0]]},
            {"people": [[1, 0], [2, 0], [3, 0], [4, 0]]},
            {"people": [[4, 0], [3, 1], [2, 2], [1, 3]]},
            {"people": [[0, 0], [0, 1], [1000000, 0], [500000, 1]]},
            {"people": _rng_queue_people(9400, 20, 5)},
            {"people": _rng_queue_people(9401, 400, 100)},
            {"people": _rng_queue_people(9402, 1000, 1000000)},
        ],
    },
    # 95
    {
        "slug": "95-maximum-number-of-events-that-can-be-attended",
        "title": "Maximum Number of Events That Can Be Attended",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Uber"],
        "desc": "You are given an array of `events` where `events[i] = [startDay_i, endDay_i]` means event `i` starts on `startDay_i` and ends on `endDay_i` (inclusive). You can attend event `i` on any single day `d` where `startDay_i <= d <= endDay_i`, and you can attend at most one event per day. Return the maximum number of events you can attend.",
        "cons": [
            "1 <= events.length <= 10^5",
            "events[i].length == 2",
            "1 <= startDay_i <= endDay_i <= 10^5",
        ],
        "hints": [
            "Sort events by `startDay` ascending and maintain a min-heap of `endDay` for all events that have already started.",
            "On each active day, discard expired events (`endDay < day`), greedily attend the available event that ends soonest, and whenever the heap is empty jump `day` directly to the next event's `startDay`.",
        ],
        "explanations": [
            "Attend [1,2] on day 1, [2,3] on day 2, and [3,4] on day 3 for a total of 3 events.",
            "Attend the two [1, 2] events on days 1 and 2, [2, 3] on day 3, and [3, 4] on day 4 to attend all 4 events.",
            "Only one event can be attended on day 1, so at most 1 of the three [1,1] events can be attended.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "maxEvents",
        "params": [("events", "int[][]")],
        "ret": "int",
        "py": """        arr = sorted(events, key=lambda e: e[0])
        n = len(arr)
        heap = []
        i = 0
        day = 0
        attended = 0
        while i < n or heap:
            if not heap:
                day = arr[i][0]
            while i < n and arr[i][0] <= day:
                heapq.heappush(heap, arr[i][1])
                i += 1
            while heap and heap[0] < day:
                heapq.heappop(heap)
            if heap:
                heapq.heappop(heap)
                attended += 1
                day += 1
        return attended""",
        "java": """        int n = events.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = events[i];
        Arrays.sort(arr, (a, b) -> Integer.compare(a[0], b[0]));
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        int i = 0, day = 0, attended = 0;
        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty()) {
                day = arr[i][0];
            }
            while (i < n && arr[i][0] <= day) {
                pq.offer(arr[i][1]);
                i++;
            }
            while (!pq.isEmpty() && pq.peek() < day) {
                pq.poll();
            }
            if (!pq.isEmpty()) {
                pq.poll();
                attended++;
                day++;
            }
        }
        return attended;""",
        "brute": """        arr = sorted(events, key=lambda e: (e[1], e[0]))
        parent = {}
        def find(x):
            path = []
            while x in parent:
                path.append(x)
                x = parent[x]
            for p in path:
                parent[p] = x
            return x
        attended = 0
        for s, e in arr:
            d = find(s)
            if d <= e:
                attended += 1
                parent[d] = find(d + 1)
        return attended""",
        "visible": [
            {"events": [[1, 2], [2, 3], [3, 4]]},
            {"events": [[1, 2], [2, 3], [3, 4], [1, 2]]},
            {"events": [[1, 1], [1, 1], [1, 1]]},
        ],
        "hidden": [
            {"events": [[100000, 100000]]},
            {"events": [[1, 4], [4, 4], [2, 2], [3, 4], [1, 1]]},
            {"events": [[1, 100000], [1, 1], [2, 2], [3, 3]]},
            {"events": [[1, 2], [1, 2], [3, 3], [1, 5], [1, 5]]},
            {"events": [[5, 5], [1, 1], [10, 10], [3, 3]]},
            {"events": [[1, 3], [1, 3], [1, 3], [1, 3]]},
            {"events": [[2, 5], [1, 2], [2, 2], [3, 3], [4, 4], [5, 5]]},
            {"events": _rng_events(9501, 1000, 500)},
            {"events": _rng_events(9502, 2000, 100000)},
        ],
    },
    # 96
    {
        "slug": "96-remove-covered-intervals",
        "title": "Remove Covered Intervals",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "Given an array `intervals` where `intervals[i] = [l_i, r_i]` represents the interval `[l_i, r_i)`, remove all intervals that are covered by another interval in the list. An interval `[a, b)` is covered by `[c, d)` if and only if `c <= a` and `b <= d`. Return the number of remaining intervals.",
        "cons": [
            "1 <= intervals.length <= 10^5",
            "intervals[i].length == 2",
            "0 <= l_i < r_i <= 10^9",
            "All the given intervals are unique.",
        ],
        "hints": [
            "Sort the intervals by left endpoint ascending, and break ties by right endpoint descending so a wider interval starting at the same `l` always comes first.",
            "Sweep once tracking `maxRight`: an interval is NOT covered by any previous interval if and only if its right endpoint is strictly greater than `maxRight`.",
        ],
        "explanations": [
            "Interval [3, 6] is covered by [2, 8], leaving 2 intervals: [1, 4] and [2, 8].",
            "[2, 3] is covered by [1, 4], leaving 1 interval.",
            "Both [1, 2] and [3, 4] are covered by [1, 4], leaving only 1 interval.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "removeCoveredIntervals",
        "params": [("intervals", "int[][]")],
        "ret": "int",
        "py": """        arr = sorted(intervals, key=lambda x: (x[0], -x[1]))
        remaining = 0
        max_r = -1
        for _, r in arr:
            if r > max_r:
                remaining += 1
                max_r = r
        return remaining""",
        "java": """        int n = intervals.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = intervals[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int remaining = 0;
        int maxR = -1;
        for (int[] iv : arr) {
            if (iv[1] > maxR) {
                remaining++;
                maxR = iv[1];
            }
        }
        return remaining;""",
        "brute": """        n = len(intervals)
        if n <= 400:
            rem = 0
            for i in range(n):
                covered = False
                for j in range(n):
                    if i != j and intervals[j][0] <= intervals[i][0] and intervals[i][1] <= intervals[j][1]:
                        covered = True
                        break
                if not covered:
                    rem += 1
            return rem
        arr = sorted(intervals, key=lambda x: (x[0], -x[1]))
        stack = []
        for l, r in arr:
            if not stack or r > stack[-1][1]:
                stack.append((l, r))
        return len(stack)""",
        "visible": [
            {"intervals": [[1, 4], [3, 6], [2, 8]]},
            {"intervals": [[1, 4], [2, 3]]},
            {"intervals": [[1, 2], [1, 4], [3, 4]]},
        ],
        "hidden": [
            {"intervals": [[0, 1]]},
            {"intervals": [[0, 10], [5, 12]]},
            {"intervals": [[3, 10], [4, 10], [5, 11]]},
            {"intervals": [[1, 2], [2, 3], [3, 4], [4, 5]]},
            {"intervals": [[0, 1000000000], [1, 999999999], [0, 999999999], [1, 1000000000]]},
            {"intervals": [[5, 10], [5, 8], [5, 6], [5, 12]]},
            {"intervals": [[1, 5], [2, 6], [3, 7], [4, 8]]},
            {"intervals": _rng_unique_intervals(9601, 1000, 10000)},
            {"intervals": _rng_unique_intervals(9602, 2000, 1000000000)},
        ],
    },
    # 97
    {
        "slug": "97-two-city-scheduling",
        "title": "Two City Scheduling",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg", "Uber"],
        "desc": "A company is planning to interview `2n` people. Given an array `costs` of length `2n` where `costs[i] = [aCost_i, bCost_i]` is the cost of flying the `i`-th person to city A and city B respectively, return the minimum total cost to fly every person to a city such that exactly `n` people arrive in city A and exactly `n` people arrive in city B.",
        "cons": [
            "2 <= costs.length <= 2000",
            "costs.length is even.",
            "1 <= aCost_i, bCost_i <= 10^5",
        ],
        "hints": [
            "Sending person `i` to city A instead of city B changes the total cost by `delta_i = aCost_i - bCost_i`.",
            "Sort all `2n` people in ascending order of `aCost_i - bCost_i`: send the first `n` people (those who save the most in city A) to city A and the remaining `n` people to city B.",
        ],
        "explanations": [
            "Send people 0 and 1 to A (10 + 30) and people 2 and 3 to B (50 + 20) for total cost 110.",
            "Optimal assignment yields total cost 1859.",
            "Both people have equal costs across cities, so total cost is 100 + 100 = 200.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "twoCitySchedCost",
        "params": [("costs", "int[][]")],
        "ret": "int",
        "py": """        arr = sorted(costs, key=lambda c: c[0] - c[1])
        half = len(arr) // 2
        total = 0
        for i in range(half):
            total += arr[i][0]
        for i in range(half, len(arr)):
            total += arr[i][1]
        return total""",
        "java": """        int m = costs.length;
        int[][] arr = new int[m][];
        for (int i = 0; i < m; i++) arr[i] = costs[i];
        Arrays.sort(arr, (x, y) -> Integer.compare(x[0] - x[1], y[0] - y[1]));
        int half = m / 2;
        int total = 0;
        for (int i = 0; i < half; i++) total += arr[i][0];
        for (int i = half; i < m; i++) total += arr[i][1];
        return total;""",
        "brute": """        m = len(costs)
        half = m // 2
        if m <= 80:
            INF = 10**18
            dp = [INF] * (half + 1)
            dp[0] = 0
            for a, b in costs:
                ndp = [INF] * (half + 1)
                for k in range(half + 1):
                    if dp[k] == INF:
                        continue
                    if k + 1 <= half:
                        ndp[k + 1] = min(ndp[k + 1], dp[k] + a)
                    ndp[k] = min(ndp[k], dp[k] + b)
                dp = ndp
            return dp[half]
        base = sum(b for _, b in costs)
        deltas = heapq.nsmallest(half, (a - b for a, b in costs))
        return base + sum(deltas)""",
        "visible": [
            {"costs": [[10, 20], [30, 200], [400, 50], [30, 20]]},
            {"costs": [[259, 770], [448, 54], [926, 667], [184, 139], [840, 118], [577, 469]]},
            {"costs": [[100, 100], [100, 100]]},
        ],
        "hidden": [
            {"costs": [[1, 100000], [100000, 1]]},
            {"costs": [[1, 100000], [2, 100000]]},
            {"costs": [[515, 563], [451, 713], [537, 709], [343, 819], [855, 779], [457, 60], [650, 359], [631, 42]]},
            {"costs": [[10, 1], [10, 2], [10, 3], [10, 4]]},
            {"costs": [[1, 10], [2, 10], [3, 10], [4, 10]]},
            {"costs": [[100000, 100000], [100000, 100000], [100000, 100000], [100000, 100000]]},
            {"costs": _rng_two_city(9700, 25, 1000)},
            {"costs": _rng_two_city(9701, 400, 50000)},
            {"costs": _rng_two_city(9702, 800, 100000)},
        ],
    },
    # 98
    {
        "slug": "98-lexicographically-smallest-concatenation",
        "title": "Lexicographically Smallest Concatenation",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given an array of non-empty strings `words` consisting of lowercase English letters, arrange all strings in `words` in some order and concatenate them to produce the lexicographically smallest possible string. Return that string.",
        "cons": [
            "1 <= words.length <= 5000",
            "1 <= words[i].length <= 20",
            "words[i] consists only of lowercase English letters.",
        ],
        "hints": [
            "Between any two strings `a` and `b`, `a` should precede `b` if and only if `a + b < b + a` lexicographically.",
            "This comparator defines a strict weak ordering (it is transitive), so sorting `words` with `cmp(a, b) = compare(a + b, b + a)` and concatenating them yields the global minimum.",
        ],
        "explanations": [
            "Since 'ba' + 'b' = 'bab' < 'bba' = 'b' + 'ba', ordering ['a', 'ba', 'b'] produces the smallest string 'abab'.",
            "Concatenating 'cb', 'c', 'cba' in order 'c', 'cb', 'cba' gives 'ccbcba', whereas 'cbacbc' is smaller ('cba' < 'cb' < 'c').",
            "All strings are identical ('aa'), so concatenation is 'aaaaaa'.",
        ],
        "time": "O(n * L log n)",
        "space": "O(n * L)",
        "method": "smallestConcatenation",
        "params": [("words", "String[]")],
        "ret": "String",
        "py": """        from functools import cmp_to_key

        def cmp(a: str, b: str) -> int:
            ab = a + b
            ba = b + a
            if ab < ba:
                return -1
            if ab > ba:
                return 1
            return 0

        return "".join(sorted(words, key=cmp_to_key(cmp)))""",
        "java": """        String[] arr = Arrays.copyOf(words, words.length);
        Arrays.sort(arr, (a, b) -> (a + b).compareTo(b + a));
        StringBuilder sb = new StringBuilder();
        for (String w : arr) sb.append(w);
        return sb.toString();""",
        "brute": """        from itertools import permutations
        if len(words) <= 7:
            return min("".join(p) for p in permutations(words))
        max_len = max(len(w) for w in words)
        target = 2 * max_len
        return "".join(sorted(words, key=lambda w: (w * (target // len(w) + 1))[:target]))""",
        "visible": [
            {"words": ["b", "ba", "a"]},
            {"words": ["c", "cb", "cba"]},
            {"words": ["aa", "aa", "aa"]},
        ],
        "hidden": [
            {"words": ["z"]},
            {"words": ["ab", "aba"]},
            {"words": ["ab", "abc"]},
            {"words": ["aba", "ab", "a", "b"]},
            {"words": ["zz", "z", "za", "az", "a"]},
            {"words": ["bc", "b", "bca", "bcb", "bb"]},
            {"words": ["x", "xy", "xyx", "xyxx", "yx"]},
            {"words": _rng_words(9801, 400, 1, 8, "abc")},
            {"words": _rng_words(9802, 1000, 1, 10, "abcdef")},
        ],
    },
    # 99
    {
        "slug": "99-rank-teams-by-votes",
        "title": "Rank Teams by Votes",
        "difficulty": "Medium",
        "subtopic": "Custom Comparators",
        "companies": ["Atlassian", "Google", "Amazon", "Meta", "Uber"],
        "desc": "In a special ranking system, each voter gives a rank from highest to lowest to all teams participating in the competition. You are given an array of strings `votes` where each string is a permutation of the same set of distinct uppercase English letters representing one voter's ranking. Teams are ordered by the most first-place votes; if tied, by the most second-place votes, and so on until all positions are compared. If two or more teams remain tied across every position, rank them alphabetically (`'A'` before `'B'`, etc.). Return a string of all teams sorted by this ranking system.",
        "cons": [
            "1 <= votes.length <= 1000",
            "1 <= votes[i].length <= 26",
            "votes[i].length == votes[0].length",
            "votes[i] consists of distinct uppercase English letters.",
            "Every votes[i] is a permutation of votes[0].",
        ],
        "hints": [
            "Build a `26 x m` frequency table `counts[team][pos]` recording how many times each team finished in position `pos`.",
            "Sort the participating teams by the key `(-counts[team][0], -counts[team][1], ..., -counts[team][m - 1], team)`.",
        ],
        "explanations": [
            "Team A receives 5 first-place votes; for second place, C gets 3 votes to B's 2 votes, giving 'ACB'.",
            "X and W tie with 1 first-place vote each, then X wins the tiebreaker with 1 second-place vote to W's 0; Y and Z follow to give 'XWYZ'.",
            "Only one voter voted 'ZMNAGUEDSJYLBOPHRQICWFXTVK', so that exact order is returned.",
        ],
        "time": "O(V * m + m^2 log m)",
        "space": "O(m^2)",
        "method": "rankTeams",
        "params": [("votes", "String[]")],
        "ret": "String",
        "py": """        m = len(votes[0])
        counts = {ch: [0] * m for ch in votes[0]}
        for v in votes:
            for pos, ch in enumerate(v):
                counts[ch][pos] += 1
        teams = sorted(votes[0], key=lambda ch: ([-c for c in counts[ch]], ch))
        return "".join(teams)""",
        "java": """        int m = votes[0].length();
        int[][] counts = new int[26][m];
        for (String v : votes) {
            for (int pos = 0; pos < m; pos++) {
                counts[v.charAt(pos) - 'A'][pos]++;
            }
        }
        Character[] teams = new Character[m];
        for (int i = 0; i < m; i++) teams[i] = votes[0].charAt(i);
        Arrays.sort(teams, (a, b) -> {
            int ia = a - 'A', ib = b - 'A';
            for (int pos = 0; pos < m; pos++) {
                if (counts[ia][pos] != counts[ib][pos]) {
                    return Integer.compare(counts[ib][pos], counts[ia][pos]);
                }
            }
            return Character.compare(a, b);
        });
        StringBuilder sb = new StringBuilder(m);
        for (char c : teams) sb.append(c);
        return sb.toString();""",
        "brute": """        from functools import cmp_to_key
        m = len(votes[0])
        teams = list(votes[0])
        def cmp(a, b):
            for pos in range(m):
                ca = sum(1 for v in votes if v[pos] == a)
                cb = sum(1 for v in votes if v[pos] == b)
                if ca != cb:
                    return -1 if ca > cb else 1
            return -1 if a < b else (1 if a > b else 0)
        teams.sort(key=cmp_to_key(cmp))
        return "".join(teams)""",
        "visible": [
            {"votes": ["ABC", "ACB", "ABC", "ACB", "ACB"]},
            {"votes": ["WXYZ", "XYZW"]},
            {"votes": ["ZMNAGUEDSJYLBOPHRQICWFXTVK"]},
        ],
        "hidden": [
            {"votes": ["A"]},
            {"votes": ["BCA", "CAB", "CBA", "ABC", "ACB", "BAC"]},
            {"votes": ["M", "M", "M", "M"]},
            {"votes": ["FVSHJIEMNGYPTQOURLWCZKAX", "AITFQORCEHPVJMXGKSLNZWUY", "OTERVXFZUMHNIYSCQAWGPKJL", "VMSERIJYLZNWCPQTOKFUHAXG", "VNHOZWKQCEFYPSGLAMXJIUTR", "ANPHQIJMXCWOSKTYGULFVERZ", "RFYUXJEWCKQOMGATHZVILNSP", "SCPYUMQJTVEXKRNLIOWGHAFZ", "VIKTSJCEYQGLOMPZWAHFXURN"]},
            {"votes": ["BA", "AB"]},
            {"votes": ["DCBA", "ABCD", "BADC", "CDAB"]},
            {"votes": ["ZYX", "ZYX", "XYZ"]},
            {"votes": _rng_votes(9901, 200, 12)},
            {"votes": _rng_votes(9902, 500, 26)},
        ],
    },
    # 100
    {
        "slug": "100-russian-doll-envelopes",
        "title": "Russian Doll Envelopes",
        "difficulty": "Hard",
        "subtopic": "Custom Comparators",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple", "Netflix"],
        "desc": "You are given a 2D integer array `envelopes` where `envelopes[i] = [w_i, h_i]` represents the width and height of an envelope. One envelope can fit inside another if and only if both the width and height of the outer envelope are strictly greater than the width and height of the inner envelope (`w_1 < w_2` and `h_1 < h_2`). Envelopes cannot be rotated. Return the maximum number of envelopes you can Russian doll (put one inside the other).",
        "cons": [
            "1 <= envelopes.length <= 10^5",
            "envelopes[i].length == 2",
            "1 <= w_i, h_i <= 10^5",
        ],
        "hints": [
            "Sort envelopes by width ascending and break ties by height DESCENDING: sorting equal widths by descending height guarantees that no two envelopes with the same width can ever both appear in a strictly increasing subsequence of heights.",
            "Once sorted, the answer is simply the length of the Longest Strictly Increasing Subsequence (LIS) of the heights, solvable in `O(n log n)` via patience sorting with binary search.",
        ],
        "explanations": [
            "The maximum chain has length 3: [2,3] -> [5,4] -> [6,7].",
            "All envelopes have identical dimensions [1,1], so none can nest inside another; maximum is 1.",
            "Envelopes with the same width cannot nest; longest valid chain is [1,1] -> [2,2] -> [3,3] of length 3.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "maxEnvelopes",
        "params": [("envelopes", "int[][]")],
        "ret": "int",
        "py": """        arr = sorted(envelopes, key=lambda e: (e[0], -e[1]))
        tails = []
        for _, h in arr:
            idx = bisect.bisect_left(tails, h)
            if idx == len(tails):
                tails.append(h)
            else:
                tails[idx] = h
        return len(tails)""",
        "java": """        int n = envelopes.length;
        int[][] arr = new int[n][];
        for (int i = 0; i < n; i++) arr[i] = envelopes[i];
        Arrays.sort(arr, (a, b) -> a[0] != b[0] ? Integer.compare(a[0], b[0]) : Integer.compare(b[1], a[1]));
        int[] tails = new int[n];
        int size = 0;
        for (int[] e : arr) {
            int h = e[1];
            int lo = 0, hi = size;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (tails[mid] < h) lo = mid + 1;
                else hi = mid;
            }
            tails[lo] = h;
            if (lo == size) size++;
        }
        return size;""",
        "brute": """        n = len(envelopes)
        if n <= 300:
            arr = sorted(envelopes)
            dp = [1] * n
            for i in range(n):
                wi, hi = arr[i]
                for j in range(i):
                    if arr[j][0] < wi and arr[j][1] < hi:
                        if dp[j] + 1 > dp[i]:
                            dp[i] = dp[j] + 1
            return max(dp)
        # Independent Fenwick-tree DP grouped by equal widths
        hs = sorted({h for _, h in envelopes})
        comp = {h: i + 1 for i, h in enumerate(hs)}
        m = len(hs)
        bit = [0] * (m + 1)
        def query(i):
            res = 0
            while i > 0:
                if bit[i] > res:
                    res = bit[i]
                i -= i & -i
            return res
        def update(i, val):
            while i <= m:
                if val > bit[i]:
                    bit[i] = val
                i += i & -i
        by_w = defaultdict(list)
        for w, h in envelopes:
            by_w[w].append(comp[h])
        ans = 0
        for w in sorted(by_w):
            updates = []
            for ch in by_w[w]:
                best = query(ch - 1) + 1
                updates.append((ch, best))
                if best > ans:
                    ans = best
            for ch, val in updates:
                update(ch, val)
        return ans""",
        "visible": [
            {"envelopes": [[5, 4], [6, 4], [6, 7], [2, 3]]},
            {"envelopes": [[1, 1], [1, 1], [1, 1]]},
            {"envelopes": [[1, 1], [1, 2], [2, 2], [2, 3], [3, 3]]},
        ],
        "hidden": [
            {"envelopes": [[10, 20]]},
            {"envelopes": [[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]},
            {"envelopes": [[1, 10], [2, 9], [3, 8], [4, 7]]},
            {"envelopes": [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]},
            {"envelopes": [[2, 100], [3, 200], [4, 300], [5, 500], [5, 400], [5, 250], [6, 370], [6, 360], [7, 380]]},
            {"envelopes": [[100000, 100000], [1, 1], [50000, 50000], [100000, 1], [1, 100000]]},
            {"envelopes": [[3, 5], [3, 4], [3, 3], [3, 2], [3, 1]]},
            {"envelopes": _rng_envelopes(10001, 1000, 500)},
            {"envelopes": _rng_envelopes(10002, 2000, 100000)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(72, 101))
    actual_prefixes = [int(p["slug"].split("-", 1)[0]) for p in TASKS]
    assert actual_prefixes == expected_prefixes, f"Prefix mismatch: {actual_prefixes}"

    existing_slugs: dict[str, Path] = {}
    existing_titles: dict[str, Path] = {}
    for p in (ROOT / "problems").rglob("problem.json"):
        m = re.match(r"^(\d{2,3})-(.+)$", p.parent.name)
        if m:
            existing_slugs[m.group(2)] = p.parent
        meta = json.loads(p.read_text(encoding="utf-8"))
        existing_titles[meta["title"].lower()] = p.parent

    seen_new_slugs: set[str] = set()
    seen_new_titles: set[str] = set()

    for p in TASKS:
        assert p["subtopic"] in ALLOWED_SUBTOPICS, f"Bad subtopic: {p['subtopic']}"
        assert all(c in ALLOWED_COMPANIES for c in p["companies"]), f"Bad company: {p['companies']}"
        assert len(p["desc"].strip()) >= 60, f"Short description: {p['slug']}"
        assert len(p["hints"]) >= 2, f"Expected >=2 hints: {p['slug']}"
        assert len(p["visible"]) == 3, f"Expected 3 visible tests: {p['slug']}"
        assert len(p["hidden"]) == 9, f"Expected 9 hidden tests: {p['slug']}"
        assert len(p["explanations"]) == 3, f"Expected 3 explanations: {p['slug']}"

        seen_inputs = set()
        for t in p["visible"] + p["hidden"]:
            key = json.dumps(t, sort_keys=True)
            assert key not in seen_inputs, f"Duplicate test input in {p['slug']}"
            seen_inputs.add(key)

        slug_only = p["slug"].split("-", 1)[1]
        folder = BASE / p["slug"]

        assert slug_only not in seen_new_slugs, f"Duplicate slug in batch: {slug_only}"
        assert p["title"].lower() not in seen_new_titles, f"Duplicate title in batch: {p['title']}"
        seen_new_slugs.add(slug_only)
        seen_new_titles.add(p["title"].lower())

        if slug_only in existing_slugs and existing_slugs[slug_only] != folder:
            raise AssertionError(f"Global duplicate slug '{slug_only}' already in {existing_slugs[slug_only]}")
        if p["title"].lower() in existing_titles and existing_titles[p["title"].lower()] != folder:
            raise AssertionError(
                f"Global duplicate title '{p['title']}' already in {existing_titles[p['title'].lower()]}"
            )

        folder.mkdir(parents=True, exist_ok=True)

        params = [{"name": n, "type": t} for n, t in p["params"]]
        meta = {
            "title": p["title"],
            "difficulty": p["difficulty"],
            "subtopic": p["subtopic"],
            "companies": p["companies"],
            "description": p["desc"],
            "constraints": p["cons"],
            "hints": p["hints"],
            "examples": [{"explanation": e} for e in p["explanations"]],
            "timeComplexity": p["time"],
            "spaceComplexity": p["space"],
            "compare": p.get("compare", "exact"),
            "signature": {
                "kind": "function",
                "method": p["method"],
                "params": params,
                "returns": p["ret"],
            },
        }
        (folder / "problem.json").write_text(json.dumps(meta, indent=2) + "\n", encoding="utf-8")

        pyparams = "".join(f", {n}: {py_type(t)}" for n, t in p["params"])
        (folder / "solution.py").write_text(
            f"class Solution:\n    def {p['method']}(self{pyparams}) -> {py_type(p['ret'])}:\n"
            + p["py"]
            + "\n",
            encoding="utf-8",
        )

        if "brute" in p:
            (folder / "brute.py").write_text(
                f"class Solution:\n    def {p['method']}(self{pyparams}) -> {py_type(p['ret'])}:\n"
                + p["brute"]
                + "\n",
                encoding="utf-8",
            )

        jparams = ", ".join(f"{t} {n}" for n, t in p["params"])
        java_extra = ("\n\n" + p["java_extra"]) if p.get("java_extra") else ""
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }"
            + java_extra
            + "\n}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} sorting problems (72-100) cleanly.")


if __name__ == "__main__":
    main()
