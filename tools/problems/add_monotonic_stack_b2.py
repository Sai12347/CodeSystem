#!/usr/bin/env python3
"""Generate monotonic-stack problems 42-71 (Batch 2) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "monotonic-stack"

ALLOWED_SUBTOPICS = {
    "Next Greater Element",
    "Histogram Area",
    "Sliding Window Max",
    "Stock Span",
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


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_matrix(seed: int, rows: int, cols: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(lo, hi) for _ in range(cols)] for _ in range(rows)]


def _rng_checkerboard_matrix(seed: int, rows: int, cols: int, flip_prob: float = 0.08) -> list[list[int]]:
    r = random.Random(seed)
    mat = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = (i + j) & 1
            if r.random() < flip_prob:
                val ^= 1
            row.append(val)
        mat.append(row)
    return mat


def _rng_points(seed: int, n: int, max_step: int, y_lo: int, y_hi: int) -> list[list[int]]:
    r = random.Random(seed)
    x = r.randint(-5000, -1000)
    out = []
    for _ in range(n):
        x += r.randint(1, max_step)
        y = r.randint(y_lo, y_hi)
        out.append([x, y])
    return out


TASKS: list[dict] = [
    # 42
    {
        "slug": "42-minimum-increments-target-histogram",
        "title": "Minimum Increments on Subarrays to Form Target Array",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an integer array `target` of length `n` consisting of positive integers. "
            "You start with an array `initial` of the same length filled with zeros. In a single operation, "
            "you may choose any non-empty contiguous subarray of `initial` and increment every element in "
            "that subarray by `1`. Return the minimum total number of operations required to transform "
            "`initial` into `target` as a 64-bit integer."
        ),
        "cons": [
            "1 <= target.length <= 10^5",
            "1 <= target[i] <= 10^9",
        ],
        "hints": [
            "Visualize `target` as a histogram: any horizontal stroke that builds `target[i - 1]` can extend into `target[i]` for free up to `min(target[i - 1], target[i])`.",
            "Whenever `target[i] > target[i - 1]`, you must start `target[i] - target[i - 1]` new increment operations; sum `target[0]` plus all positive step-ups.",
        ],
        "explanations": [
            "Start with 1 op on [0..4] -> [1,1,1,1,1], then +1 on [1..3] -> [1,2,2,2,1], then +1 on [2..2] -> [1,2,3,2,1]. Total = 3.",
            "Need 3 ops for index 0, reuse 1 for index 1, +4 new ops for index 2 (1 -> 5), and reuse heights for indices 3 and 4: total = 3 + 4 = 7.",
            "Need 3 ops for index 0, reuse 1 for indices 1 and 2, and +1 new op for index 3 (1 -> 2): total = 3 + 1 = 4.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minNumberOperations",
        "params": [("target", "int[]")],
        "ret": "long",
        "py": """        ops = target[0]
        for i in range(1, len(target)):
            if target[i] > target[i - 1]:
                ops += target[i] - target[i - 1]
        return ops""",
        "java": """        long ops = target[0];
        for (int i = 1; i < target.length; i++) {
            if (target[i] > target[i - 1]) {
                ops += (long) target[i] - target[i - 1];
            }
        }
        return ops;""",
        "brute": """        stack = [(0, len(target) - 1, 0)]
        ops = 0
        while stack:
            l, r, base = stack.pop()
            mn = min(target[l : r + 1])
            ops += mn - base
            cur = l
            while cur <= r:
                if target[cur] == mn:
                    cur += 1
                    continue
                seg_l = cur
                while cur <= r and target[cur] > mn:
                    cur += 1
                stack.append((seg_l, cur - 1, mn))
        return ops""",
        "visible": [
            {"target": [1, 2, 3, 2, 1]},
            {"target": [3, 1, 5, 4, 2]},
            {"target": [3, 1, 1, 2]},
        ],
        "hidden": [
            {"target": [1]},
            {"target": [1000000000]},
            {"target": [5, 5, 5, 5, 5]},
            {"target": [1, 2, 3, 4, 5, 6]},
            {"target": [6, 5, 4, 3, 2, 1]},
            {"target": [1000000000, 1, 1000000000, 1, 1000000000, 1, 1000000000]},
            {"target": [2, 1, 4, 1, 3, 2, 5, 1]},
            {"target": _rng_ints(4201, 400, 1, 100000)},
            {"target": _rng_ints(4202, 550, 1, 1000000000)},
        ],
    },
    # 43
    {
        "slug": "43-count-mutually-visible-pairs",
        "title": "Count Mutually Visible Pairs in Array",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Meta", "Amazon", "Uber", "Bloomberg"],
        "desc": (
            "You are given an integer array `heights` of length `n` representing people standing in a line. "
            "Two indices `i < j` are considered mutually visible if and only if every strictly inner element "
            "`heights[m]` (`i < m < j`) is strictly smaller than `min(heights[i], heights[j])`. In particular, "
            "every adjacent pair `(i, i + 1)` has no inner elements and is always mutually visible. Return the "
            "total number of mutually visible pairs `(i, j)` with `0 <= i < j < n` as a 64-bit integer."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "-10^9 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Any element `heights[m] >= heights[i]` blocks index `i` from seeing every index strictly to the right of `m`, because `heights[m] >= min(heights[i], heights[k])` for all `k > m`.",
            "Maintain a strictly decreasing monotonic stack as you scan left to right: pop every element `< heights[j]` (each forms a visible pair with `j`), then if the stack is non-empty add `1` for the top element, popping it as well if it equals `heights[j]`.",
        ],
        "explanations": [
            "Mutually visible pairs in [10, 6, 8, 5, 11] are (0,1), (0,2), (0,4), (1,2), (2,3), (2,4), (3,4) = 7 pairs.",
            "In [5, 5, 5], only adjacent pairs (0,1) and (1,2) are visible because index 1 has height 5, which is not strictly less than min(5, 5) = 5.",
            "In [10, 5, 5, 6], visible pairs are (0,1), (0,3), (1,2), (2,3) = 4 pairs; (0,2) and (1,3) are blocked by an equal height 5.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countMutuallyVisiblePairs",
        "params": [("heights", "int[]")],
        "ret": "long",
        "py": """        st: List[int] = []
        ans = 0
        for h in heights:
            while st and st[-1] < h:
                st.pop()
                ans += 1
            if st:
                ans += 1
                if st[-1] == h:
                    st.pop()
            st.append(h)
        return ans""",
        "java": """        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int h : heights) {
            while (top > 0 && st[top - 1] < h) {
                top--;
                ans++;
            }
            if (top > 0) {
                ans++;
                if (st[top - 1] == h) {
                    top--;
                }
            }
            st[top++] = h;
        }
        return ans;""",
        "brute": """        n = len(heights)
        ans = 0
        for i in range(n):
            mx = None
            for j in range(i + 1, n):
                if mx is None or mx < min(heights[i], heights[j]):
                    ans += 1
                if mx is None or heights[j] > mx:
                    mx = heights[j]
        return ans""",
        "visible": [
            {"heights": [10, 6, 8, 5, 11]},
            {"heights": [5, 5, 5]},
            {"heights": [10, 5, 5, 6]},
        ],
        "hidden": [
            {"heights": [42]},
            {"heights": [1, 2]},
            {"heights": [1, 2, 3, 4, 5, 6]},
            {"heights": [6, 5, 4, 3, 2, 1]},
            {"heights": [-1000000000, -500000000, 0, -500000000, 1000000000]},
            {"heights": [3, 1, 2, 1, 3, 1, 2, 1, 3]},
            {"heights": [7, 7, 3, 3, 7, 7, 1, 7]},
            {"heights": _rng_ints(4301, 350, -20, 20)},
            {"heights": _rng_ints(4302, 500, -1000000000, 1000000000)},
        ],
    },
    # 44
    {
        "slug": "44-number-of-valid-subarrays-leftmost-min",
        "title": "Number of Valid Subarrays",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": (
            "Given an integer array `nums` of length `n`, return the total number of non-empty contiguous "
            "subarrays `[l, r]` (`0 <= l <= r < n`) whose leftmost element `nums[l]` is less than or equal "
            "to every other element in the subarray (that is, `nums[l] <= nums[m]` for all `l <= m <= r`). "
            "Return the count as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "For a fixed starting index `l`, a subarray `[l, r]` is valid until the first index `r` where `nums[r] < nums[l]`.",
            "Maintain a non-decreasing monotonic stack of values while scanning left to right: after popping elements strictly greater than `nums[i]` and pushing `nums[i]`, every element currently on the stack starts a valid subarray ending at `i`.",
        ],
        "explanations": [
            "Valid subarrays of [1, 4, 2, 5, 3] are [1],[1,4],[1,4,2],[1,4,2,5],[1,4,2,5,3],[4],[2],[2,5],[2,5,3],[5],[3], totaling 11.",
            "Since [3, 2, 1] is strictly decreasing, only the 3 single-element subarrays are valid.",
            "Since [2, 2, 2] is all equal, all 3 * 4 / 2 = 6 non-empty subarrays are valid.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "validSubarrays",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        st: List[int] = []
        ans = 0
        for x in nums:
            while st and st[-1] > x:
                st.pop()
            st.append(x)
            ans += len(st)
        return ans""",
        "java": """        int[] st = new int[nums.length];
        int top = 0;
        long ans = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] > x) {
                top--;
            }
            st[top++] = x;
            ans += top;
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for l in range(n):
            first = nums[l]
            for r in range(l, n):
                if nums[r] < first:
                    break
                ans += 1
        return ans""",
        "visible": [
            {"nums": [1, 4, 2, 5, 3]},
            {"nums": [3, 2, 1]},
            {"nums": [2, 2, 2]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-5, -5, -5, -5]},
            {"nums": [-10, -5, 0, 5, 10]},
            {"nums": [10, 5, 0, -5, -10]},
            {"nums": [1, 2, 1, 2, 1, 2]},
            {"nums": [1000000000, -1000000000, 1000000000, -1000000000]},
            {"nums": [5, 1, 3, 2, 4, 2, 1]},
            {"nums": _rng_ints(4401, 400, -50, 50)},
            {"nums": _rng_ints(4402, 550, -1000000000, 1000000000)},
        ],
    },
    # 45
    {
        "slug": "45-count-subarrays-rightmost-max",
        "title": "Count Subarrays Where Last Element Is Maximum",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Amazon", "Google", "Meta", "Adobe"],
        "desc": (
            "Given an integer array `nums` of length `n`, return the total number of non-empty contiguous "
            "subarrays `[l, r]` (`0 <= l <= r < n`) whose rightmost element `nums[r]` is greater than or "
            "equal to every element in the subarray (that is, `nums[r] >= nums[m]` for all `l <= m <= r`). "
            "Return the count as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "For a fixed ending index `r`, a subarray `[l, r]` is valid if and only if `l` is strictly to the right of the nearest index `p < r` with `nums[p] > nums[r]`.",
            "Maintain a strictly decreasing monotonic stack of indices: pop while `nums[st[-1]] <= nums[r]`, then add `r - (st[-1] if st else -1)` to the answer.",
        ],
        "explanations": [
            "For [3, 1, 2, 2], valid counts per right endpoint are 1, 1, 2, 3, totaling 7.",
            "Since [1, 2, 3, 4] is increasing, every non-empty subarray ends at its maximum: 4 * 5 / 2 = 10.",
            "Since [5, 4, 3] is strictly decreasing, only the 3 single-element subarrays qualify.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countSubarraysRightmostMax",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        st: List[int] = []
        ans = 0
        for r, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                st.pop()
            left = st[-1] if st else -1
            ans += r - left
            st.append(r)
        return ans""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int r = 0; r < n; r++) {
            int x = nums[r];
            while (top > 0 && nums[st[top - 1]] <= x) {
                top--;
            }
            int left = (top > 0) ? st[top - 1] : -1;
            ans += r - left;
            st[top++] = r;
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for r in range(n):
            last = nums[r]
            for l in range(r, -1, -1):
                if nums[l] > last:
                    break
                ans += 1
        return ans""",
        "visible": [
            {"nums": [3, 1, 2, 2]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [5, 4, 3]},
        ],
        "hidden": [
            {"nums": [-7]},
            {"nums": [4, 4, 4, 4]},
            {"nums": [-1000000000, 0, 1000000000]},
            {"nums": [1000000000, 0, -1000000000]},
            {"nums": [2, 1, 2, 1, 2, 1]},
            {"nums": [1, 5, 2, 4, 3, 5]},
            {"nums": [-3, -1, -4, -1, -5, -9, -2]},
            {"nums": _rng_ints(4501, 400, -50, 50)},
            {"nums": _rng_ints(4502, 550, -1000000000, 1000000000)},
        ],
    },
    # 46
    {
        "slug": "46-longest-subarray-leftmost-min",
        "title": "Longest Subarray Where First Element Is Minimum",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Microsoft", "Atlassian"],
        "desc": (
            "Given an integer array `nums` of length `n`, return the maximum length `r - l + 1` of a "
            "contiguous subarray `[l, r]` (`0 <= l <= r < n`) whose leftmost element is less than or equal "
            "to every element in the subarray (that is, `nums[l] <= nums[m]` for all `l <= m <= r`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Starting at index `l`, you can extend right until the first index `r > l` with `nums[r] < nums[l]` (or `n` if none exists).",
            "Use a non-decreasing monotonic stack of indices: whenever `nums[i] < nums[st[-1]]`, pop `idx` and update the answer with `i - idx`; remaining indices on the stack extend to `n`.",
        ],
        "explanations": [
            "Starting at index 1 (value 2), the subarray [2, 5, 3, 4] has length 4 with 2 as its minimum.",
            "In strictly decreasing [5, 4, 3, 2, 1], no subarray of length > 1 has its leftmost element as minimum, so answer is 1.",
            "In [3, 3, 3, 3], the entire array of length 4 has leftmost element 3 <= every element.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestLeftmostMin",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        st: List[int] = []
        best = 1
        for i, x in enumerate(nums):
            while st and nums[st[-1]] > x:
                idx = st.pop()
                length = i - idx
                if length > best:
                    best = length
            st.append(i)
        for idx in st:
            length = n - idx
            if length > best:
                best = length
        return best""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 1;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && nums[st[top - 1]] > x) {
                int idx = st[--top];
                int len = i - idx;
                if (len > best) {
                    best = len;
                }
            }
            st[top++] = i;
        }
        while (top > 0) {
            int idx = st[--top];
            int len = n - idx;
            if (len > best) {
                best = len;
            }
        }
        return best;""",
        "brute": """        n = len(nums)
        best = 1
        for l in range(n):
            first = nums[l]
            r = l
            while r < n and nums[r] >= first:
                r += 1
            best = max(best, r - l)
        return best""",
        "visible": [
            {"nums": [4, 2, 5, 3, 4, 1]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [3, 3, 3, 3]},
        ],
        "hidden": [
            {"nums": [9]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [10, 9, 8, 1, 2, 3, 4]},
            {"nums": [-1000000000, 1000000000, -999999999, 0]},
            {"nums": [2, 2, 1, 1, 1, 2, 2]},
            {"nums": [5, 3, 4, 2, 3, 1, 2]},
            {"nums": [0, -1, -2, -2, -2, -3]},
            {"nums": _rng_ints(4601, 400, -100, 100)},
            {"nums": _rng_ints(4602, 550, -1000000000, 1000000000)},
        ],
    },
    # 47
    {
        "slug": "47-longest-subarray-rightmost-max",
        "title": "Longest Subarray Where Last Element Is Maximum",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Amazon", "Google", "Uber", "Oracle"],
        "desc": (
            "Given an integer array `nums` of length `n`, return the maximum length `r - l + 1` of a "
            "contiguous subarray `[l, r]` (`0 <= l <= r < n`) whose rightmost element is greater than or "
            "equal to every element in the subarray (that is, `nums[r] >= nums[m]` for all `l <= m <= r`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Ending at index `r`, the longest valid subarray extends back to `prevGreater[r] + 1`, where `prevGreater[r]` is the nearest index `< r` with `nums[p] > nums[r]`.",
            "Maintain a strictly decreasing monotonic stack of indices: pop while `nums[st[-1]] <= nums[r]`, then candidate length is `r - (st[-1] if st else -1)`.",
        ],
        "explanations": [
            "Ending at index 4 (value 5), [1, 3, 2, 5] has length 4 with 5 >= every element in the subarray.",
            "In strictly decreasing [9, 7, 5, 3], every valid subarray has length 1.",
            "In [4, 4, 4, 4], the entire array of length 4 qualifies.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestRightmostMax",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        st: List[int] = []
        best = 1
        for r, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                st.pop()
            left = st[-1] if st else -1
            length = r - left
            if length > best:
                best = length
            st.append(r)
        return best""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 1;
        for (int r = 0; r < n; r++) {
            int x = nums[r];
            while (top > 0 && nums[st[top - 1]] <= x) {
                top--;
            }
            int left = (top > 0) ? st[top - 1] : -1;
            int len = r - left;
            if (len > best) {
                best = len;
            }
            st[top++] = r;
        }
        return best;""",
        "brute": """        n = len(nums)
        best = 1
        for r in range(n):
            last = nums[r]
            l = r
            while l >= 0 and nums[l] <= last:
                l -= 1
            best = max(best, r - l)
        return best""",
        "visible": [
            {"nums": [6, 1, 3, 2, 5, 4]},
            {"nums": [9, 7, 5, 3]},
            {"nums": [4, 4, 4, 4]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [10, 1, 2, 3, 4, 10]},
            {"nums": [-1000000000, -999999999, 1000000000, 0]},
            {"nums": [5, 5, 6, 4, 4, 4, 5]},
            {"nums": [8, 7, 6, 7, 5, 6, 4]},
            {"nums": [-5, -4, -3, -3, -2, -10]},
            {"nums": _rng_ints(4701, 400, -100, 100)},
            {"nums": _rng_ints(4702, 550, -1000000000, 1000000000)},
        ],
    },
    # 48
    {
        "slug": "48-beautiful-towers-max-sum",
        "title": "Beautiful Towers Maximum Sum",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Goldman Sachs"],
        "desc": (
            "You are given an integer array `maxHeights` of length `n` consisting of positive integers. "
            "You must build `n` towers with integer heights `heights[0..n-1]` satisfying two conditions: "
            "(1) `1 <= heights[i] <= maxHeights[i]` for every `0 <= i < n`, and "
            "(2) `heights` is a mountain array, meaning there exists a peak index `p` (`0 <= p < n`) such "
            "that `heights[0] <= heights[1] <= ... <= heights[p]` and `heights[p] >= heights[p + 1] >= ... >= heights[n - 1]`. "
            "Return the maximum possible sum of `heights` as a 64-bit integer."
        ),
        "cons": [
            "1 <= maxHeights.length <= 10^5",
            "1 <= maxHeights[i] <= 10^9",
        ],
        "hints": [
            "For any chosen peak `p`, the optimal left prefix ends at `maxHeights[p]` and caps every earlier tower by the suffix minimum up to `p`; symmetrically for the right suffix.",
            "Use a monotonic increasing stack from left to right to compute `pref[i]` (best non-decreasing prefix sum ending with height `maxHeights[i]`) in `O(n)` total time, and a second stack right to left for `suff[i]`; answer is `max(pref[i] + suff[i] - maxHeights[i])`.",
        ],
        "explanations": [
            "Choosing peak at index 0 gives mountain heights [5, 3, 3, 1, 1], summing to 13 (higher than peak at index 2 which gives [3, 3, 4, 1, 1] = 12).",
            "Choosing peak at index 3 gives mountain heights [3, 3, 3, 9, 2, 2], summing to 22.",
            "Choosing peak at index 2 (or 3) gives mountain heights [2, 2, 5, 5, 2, 2], summing to 18.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maximumSumOfHeights",
        "params": [("maxHeights", "int[]")],
        "ret": "long",
        "py": """        n = len(maxHeights)
        pref = [0] * n
        st: List[int] = []
        for i, h in enumerate(maxHeights):
            while st and maxHeights[st[-1]] >= h:
                st.pop()
            if st:
                prev = st[-1]
                pref[i] = pref[prev] + (i - prev) * h
            else:
                pref[i] = (i + 1) * h
            st.append(i)

        suff = [0] * n
        st.clear()
        for i in range(n - 1, -1, -1):
            h = maxHeights[i]
            while st and maxHeights[st[-1]] >= h:
                st.pop()
            if st:
                nxt = st[-1]
                suff[i] = suff[nxt] + (nxt - i) * h
            else:
                suff[i] = (n - i) * h
            st.append(i)

        best = 0
        for i in range(n):
            total = pref[i] + suff[i] - maxHeights[i]
            if total > best:
                best = total
        return best""",
        "java": """        int n = maxHeights.length;
        long[] pref = new long[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            long h = maxHeights[i];
            while (top > 0 && maxHeights[st[top - 1]] >= h) {
                top--;
            }
            if (top > 0) {
                int prev = st[top - 1];
                pref[i] = pref[prev] + (long) (i - prev) * h;
            } else {
                pref[i] = (long) (i + 1) * h;
            }
            st[top++] = i;
        }
        long[] suff = new long[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            long h = maxHeights[i];
            while (top > 0 && maxHeights[st[top - 1]] >= h) {
                top--;
            }
            if (top > 0) {
                int nxt = st[top - 1];
                suff[i] = suff[nxt] + (long) (nxt - i) * h;
            } else {
                suff[i] = (long) (n - i) * h;
            }
            st[top++] = i;
        }
        long best = 0;
        for (int i = 0; i < n; i++) {
            long total = pref[i] + suff[i] - maxHeights[i];
            if (total > best) {
                best = total;
            }
        }
        return best;""",
        "brute": """        n = len(maxHeights)
        best = 0
        for p in range(n):
            total = maxHeights[p]
            cur = maxHeights[p]
            for i in range(p - 1, -1, -1):
                if maxHeights[i] < cur:
                    cur = maxHeights[i]
                total += cur
            cur = maxHeights[p]
            for i in range(p + 1, n):
                if maxHeights[i] < cur:
                    cur = maxHeights[i]
                total += cur
            if total > best:
                best = total
        return best""",
        "visible": [
            {"maxHeights": [5, 3, 4, 1, 1]},
            {"maxHeights": [6, 5, 3, 9, 2, 7]},
            {"maxHeights": [3, 2, 5, 5, 2, 3]},
        ],
        "hidden": [
            {"maxHeights": [1000000000]},
            {"maxHeights": [1000000000, 1000000000, 1000000000, 1000000000]},
            {"maxHeights": [1, 2, 3, 4, 5, 6]},
            {"maxHeights": [6, 5, 4, 3, 2, 1]},
            {"maxHeights": [1, 10, 1, 10, 1, 10]},
            {"maxHeights": [10, 1, 1, 1, 10]},
            {"maxHeights": [4, 4, 2, 8, 8, 2, 4, 4]},
            {"maxHeights": _rng_ints(4801, 400, 1, 100000)},
            {"maxHeights": _rng_ints(4802, 550, 1, 1000000000)},
        ],
    },
    # 49
    {
        "slug": "49-largest-uniform-value-rectangle",
        "title": "Largest Uniform-Value Rectangle in Matrix",
        "difficulty": "Hard",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Meta", "Amazon", "Apple", "Microsoft"],
        "desc": (
            "Given an `m x n` integer matrix `matrix`, return the area (number of cells) of the largest "
            "axis-aligned contiguous submatrix whose cells all contain the exact same integer value."
        ),
        "cons": [
            "1 <= matrix.length <= 200",
            "1 <= matrix[0].length <= 200",
            "-10^9 <= matrix[r][c] <= 10^9",
        ],
        "hints": [
            "Maintain `heights[c]`, the length of the contiguous vertical run of identical values ending at `(r, c)`: increment `heights[c]` if `matrix[r][c] == matrix[r - 1][c]`, otherwise reset it to `1`.",
            "Within each row `r`, split columns into maximal contiguous horizontal segments of equal `matrix[r][c]` values and run the `O(segment_len)` monotonic-stack Largest Rectangle in Histogram on each segment.",
        ],
        "explanations": [
            "The 2x3 block of 2s in rows 0..1 and columns 1..3 has area 6.",
            "Every cell has a distinct value, so the largest uniform-value rectangle is any 1x1 cell with area 1.",
            "All 3x3 cells contain -5, so the entire matrix forms a uniform rectangle of area 9.",
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "method": "largestUniformRectangle",
        "params": [("matrix", "int[][]")],
        "ret": "int",
        "py": """        m = len(matrix)
        n = len(matrix[0])
        heights = [0] * n
        best = 1
        for r in range(m):
            row = matrix[r]
            prev_row = matrix[r - 1] if r > 0 else None
            for c in range(n):
                if prev_row is not None and row[c] == prev_row[c]:
                    heights[c] += 1
                else:
                    heights[c] = 1
            c = 0
            while c < n:
                seg_l = c
                val = row[c]
                while c < n and row[c] == val:
                    c += 1
                seg_r = c
                st: List[int] = []
                for idx in range(seg_l, seg_r + 1):
                    cur_h = heights[idx] if idx < seg_r else 0
                    while st and heights[st[-1]] > cur_h:
                        h = heights[st.pop()]
                        left_bound = st[-1] if st else seg_l - 1
                        area = h * (idx - left_bound - 1)
                        if area > best:
                            best = area
                    st.append(idx)
        return best""",
        "java": """        int m = matrix.length;
        int n = matrix[0].length;
        int[] heights = new int[n];
        int[] st = new int[n + 1];
        int best = 1;
        for (int r = 0; r < m; r++) {
            int[] row = matrix[r];
            for (int c = 0; c < n; c++) {
                if (r > 0 && row[c] == matrix[r - 1][c]) {
                    heights[c]++;
                } else {
                    heights[c] = 1;
                }
            }
            int c = 0;
            while (c < n) {
                int segL = c;
                int val = row[c];
                while (c < n && row[c] == val) {
                    c++;
                }
                int segR = c;
                int top = 0;
                for (int idx = segL; idx <= segR; idx++) {
                    int curH = (idx < segR) ? heights[idx] : 0;
                    while (top > 0 && heights[st[top - 1]] > curH) {
                        int h = heights[st[--top]];
                        int leftBound = (top > 0) ? st[top - 1] : segL - 1;
                        int area = h * (idx - leftBound - 1);
                        if (area > best) {
                            best = area;
                        }
                    }
                    st[top++] = idx;
                }
            }
        }
        return best;""",
        "brute": """        m = len(matrix)
        n = len(matrix[0])
        right_run = [[1] * n for _ in range(m)]
        for r in range(m):
            for c in range(n - 2, -1, -1):
                if matrix[r][c] == matrix[r][c + 1]:
                    right_run[r][c] = right_run[r][c + 1] + 1
        best = 1
        for r1 in range(m):
            for c1 in range(n):
                val = matrix[r1][c1]
                min_w = n
                for r2 in range(r1, m):
                    if matrix[r2][c1] != val:
                        break
                    if right_run[r2][c1] < min_w:
                        min_w = right_run[r2][c1]
                    area = (r2 - r1 + 1) * min_w
                    if area > best:
                        best = area
        return best""",
        "visible": [
            {"matrix": [[1, 2, 2, 2], [3, 2, 2, 2], [3, 1, 2, 4]]},
            {"matrix": [[1, 2, 3], [4, 5, 6]]},
            {"matrix": [[-5, -5, -5], [-5, -5, -5], [-5, -5, -5]]},
        ],
        "hidden": [
            {"matrix": [[7]]},
            {"matrix": [[1, 1, 1, 2, 2, 2, 2]]},
            {"matrix": [[4], [4], [4], [5], [5]]},
            {"matrix": [[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]},
            {"matrix": [[1000000000, -1000000000], [1000000000, -1000000000], [1000000000, 1000000000]]},
            {"matrix": [[2, 2, 2, 1], [2, 2, 1, 1], [2, 2, 1, 1], [2, 1, 1, 1]]},
            {"matrix": [[0, 0, 0, 0, 0], [0, 1, 1, 1, 0], [0, 1, 1, 1, 0], [0, 0, 0, 0, 0]]},
            {"matrix": _rng_matrix(4901, 30, 30, 0, 2)},
            {"matrix": _rng_matrix(4902, 45, 45, 0, 1)},
        ],
    },
    # 50
    {
        "slug": "50-largest-checkerboard-rectangle",
        "title": "Largest Checkerboard Rectangle in Binary Matrix",
        "difficulty": "Hard",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg", "Netflix"],
        "desc": (
            "Given an `m x n` binary matrix `matrix` containing only `0`s and `1`s, return the area "
            "(number of cells) of the largest axis-aligned contiguous submatrix that forms a valid "
            "checkerboard pattern, meaning no two orthogonally adjacent cells (sharing a horizontal or "
            "vertical edge) inside the submatrix have the same value."
        ),
        "cons": [
            "1 <= matrix.length <= 200",
            "1 <= matrix[0].length <= 200",
            "matrix[r][c] is either 0 or 1.",
        ],
        "hints": [
            "A submatrix is a valid checkerboard if and only if `matrix[r][c] ^ ((r + c) & 1)` is identical (either all `0` or all `1`) at every cell `(r, c)` of the submatrix.",
            "Transform each cell into `parity = matrix[r][c] ^ ((r + c) & 1)` and run Maximal Rectangle (histogram heights + monotonic stack) twice: once treating `parity == 0` as valid and once treating `parity == 1` as valid.",
        ],
        "explanations": [
            "The entire 3x3 matrix alternates 0 and 1 in both directions, giving area 9.",
            "All cells are 1, so no two adjacent cells differ; the largest valid checkerboard rectangle is any 1x1 cell with area 1.",
            "Rows 0..2 and columns 1..3 form a 3x3 checkerboard ([0,1,0], [1,0,1], [0,1,0]), giving area 9.",
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "method": "largestCheckerboardRectangle",
        "params": [("matrix", "int[][]")],
        "ret": "int",
        "py": """        m = len(matrix)
        n = len(matrix[0])
        h0 = [0] * n
        h1 = [0] * n
        best = 1

        def max_hist(heights: List[int]) -> int:
            st: List[int] = []
            res = 0
            for i in range(n + 1):
                cur = heights[i] if i < n else 0
                while st and heights[st[-1]] > cur:
                    h = heights[st.pop()]
                    left = st[-1] if st else -1
                    area = h * (i - left - 1)
                    if area > res:
                        res = area
                st.append(i)
            return res

        for r in range(m):
            row = matrix[r]
            for c in range(n):
                if (row[c] ^ ((r + c) & 1)) == 0:
                    h0[c] += 1
                    h1[c] = 0
                else:
                    h1[c] += 1
                    h0[c] = 0
            a0 = max_hist(h0)
            a1 = max_hist(h1)
            if a0 > best:
                best = a0
            if a1 > best:
                best = a1
        return best""",
        "java": """        int m = matrix.length;
        int n = matrix[0].length;
        int[] h0 = new int[n];
        int[] h1 = new int[n];
        int[] st = new int[n + 1];
        int best = 1;
        for (int r = 0; r < m; r++) {
            int[] row = matrix[r];
            for (int c = 0; c < n; c++) {
                if ((row[c] ^ ((r + c) & 1)) == 0) {
                    h0[c]++;
                    h1[c] = 0;
                } else {
                    h1[c]++;
                    h0[c] = 0;
                }
            }
            best = Math.max(best, maxHist(h0, st));
            best = Math.max(best, maxHist(h1, st));
        }
        return best;""",
        "java_helpers": """    private int maxHist(int[] heights, int[] st) {
        int n = heights.length;
        int top = 0;
        int res = 0;
        for (int i = 0; i <= n; i++) {
            int cur = (i < n) ? heights[i] : 0;
            while (top > 0 && heights[st[top - 1]] > cur) {
                int h = heights[st[--top]];
                int left = (top > 0) ? st[top - 1] : -1;
                int area = h * (i - left - 1);
                if (area > res) {
                    res = area;
                }
            }
            st[top++] = i;
        }
        return res;
    }""",
        "brute": """        m = len(matrix)
        n = len(matrix[0])
        alt_run = [[1] * n for _ in range(m)]
        for r in range(m):
            for c in range(n - 2, -1, -1):
                if matrix[r][c] != matrix[r][c + 1]:
                    alt_run[r][c] = alt_run[r][c + 1] + 1
        best = 1
        for r1 in range(m):
            for c1 in range(n):
                start = matrix[r1][c1]
                min_w = n
                for r2 in range(r1, m):
                    expected = start ^ ((r2 - r1) & 1)
                    if matrix[r2][c1] != expected:
                        break
                    if alt_run[r2][c1] < min_w:
                        min_w = alt_run[r2][c1]
                    area = (r2 - r1 + 1) * min_w
                    if area > best:
                        best = area
        return best""",
        "visible": [
            {"matrix": [[0, 1, 0], [1, 0, 1], [0, 1, 0]]},
            {"matrix": [[1, 1, 1], [1, 1, 1]]},
            {"matrix": [[0, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]},
        ],
        "hidden": [
            {"matrix": [[0]]},
            {"matrix": [[1, 0, 1, 0, 1, 0]]},
            {"matrix": [[0], [1], [0], [0], [1]]},
            {"matrix": [[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 0, 1], [0, 1, 1, 0]]},
            {"matrix": [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]},
            {"matrix": [[1, 0, 0, 1, 0], [0, 1, 1, 0, 1], [1, 0, 0, 1, 0], [0, 1, 1, 0, 1]]},
            {"matrix": [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [0, 1, 0, 1]]},
            {"matrix": _rng_checkerboard_matrix(5001, 30, 30, 0.12)},
            {"matrix": _rng_checkerboard_matrix(5002, 45, 45, 0.06)},
        ],
    },
    # 51
    {
        "slug": "51-maximum-water-in-single-valley",
        "title": "Maximum Water in a Single Valley",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs", "Bloomberg"],
        "desc": (
            "You are given an elevation map represented by an array `height` of `n` non-negative integers "
            "where each bar has width `1`. After raining, the amount of water trapped above bar `i` is "
            "`w[i] = max(0, min(leftMax[i], rightMax[i]) - height[i])`, where `leftMax[i] = max(height[0..i])` "
            "and `rightMax[i] = max(height[i..n-1])`. A single valley is a maximal contiguous segment of "
            "indices where `w[i] > 0`. Return the maximum total trapped water `sum(w[i])` over any single "
            "valley as a 64-bit integer, or `0` if no water is trapped anywhere."
        ),
        "cons": [
            "1 <= height.length <= 10^5",
            "0 <= height[i] <= 10^9",
        ],
        "hints": [
            "First compute `w[i] = max(0, min(leftMax[i], rightMax[i]) - height[i])` for every bar `i` in `O(n)` time using suffix maxima and a running prefix maximum.",
            "Scan `w[0..n-1]`: accumulate the running sum while `w[i] > 0`, and reset the running sum to `0` whenever `w[i] == 0` (which marks a boundary wall between valleys).",
        ],
        "explanations": [
            "Trapped water per bar is [0, 0, 1, 0, 1, 2, 1, 0, 0, 1, 0, 0]. Valleys have sums 1, 4 (1+2+1), and 1; max is 4.",
            "Trapped water per bar is [0, 5, 0, 5, 0]. The middle bar of height 5 splits it into two valleys of 5 each, so max is 5.",
            "No water can be trapped on a strictly increasing ramp, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxWaterSingleValley",
        "params": [("height", "int[]")],
        "ret": "long",
        "py": """        n = len(height)
        if n < 3:
            return 0
        right_max = [0] * n
        right_max[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            right_max[i] = height[i] if height[i] > right_max[i + 1] else right_max[i + 1]
        left_max = 0
        best = 0
        cur = 0
        for i in range(n):
            h = height[i]
            if h > left_max:
                left_max = h
            bound = left_max if left_max < right_max[i] else right_max[i]
            w = bound - h
            if w > 0:
                cur += w
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best""",
        "java": """        int n = height.length;
        if (n < 3) {
            return 0L;
        }
        int[] rightMax = new int[n];
        rightMax[n - 1] = height[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            rightMax[i] = Math.max(height[i], rightMax[i + 1]);
        }
        int leftMax = 0;
        long best = 0;
        long cur = 0;
        for (int i = 0; i < n; i++) {
            int h = height[i];
            if (h > leftMax) {
                leftMax = h;
            }
            int bound = Math.min(leftMax, rightMax[i]);
            int w = bound - h;
            if (w > 0) {
                cur += w;
                if (cur > best) {
                    best = cur;
                }
            } else {
                cur = 0;
            }
        }
        return best;""",
        "brute": """        n = len(height)
        best = 0
        cur = 0
        for i in range(n):
            lmax = max(height[: i + 1])
            rmax = max(height[i:])
            w = min(lmax, rmax) - height[i]
            if w > 0:
                cur += w
                if cur > best:
                    best = cur
            else:
                cur = 0
        return best""",
        "visible": [
            {"height": [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]},
            {"height": [5, 0, 5, 0, 5]},
            {"height": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"height": [0]},
            {"height": [5, 2]},
            {"height": [5, 5, 5, 5]},
            {"height": [5, 0, 2, 0, 5]},
            {"height": [4, 0, 3, 0, 2]},
            {"height": [1000000000, 0, 0, 0, 1000000000]},
            {"height": [6, 0, 5, 0, 5, 6]},
            {"height": _rng_ints(5101, 400, 0, 1000)},
            {"height": _rng_ints(5102, 550, 0, 1000000000)},
        ],
    },
    # 52
    {
        "slug": "52-bar-dominance-width-in-histogram",
        "title": "Maximum Width per Bar in Histogram",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Amazon", "Google", "Microsoft", "Meta", "LinkedIn"],
        "desc": (
            "Given an integer array `heights` of length `n` representing bar heights in a histogram, "
            "return an integer array `res` of length `n` where `res[i]` is the maximum width `r - l + 1` "
            "of a contiguous subarray `[l, r]` containing index `i` (`0 <= l <= i <= r < n`) in which "
            "every bar has height greater than or equal to `heights[i]`."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "-10^9 <= heights[i] <= 10^9",
        ],
        "hints": [
            "For bar `i`, the maximal subarray where `heights[i]` is a minimum stretches from `prevSmaller[i] + 1` to `nextSmaller[i] - 1`.",
            "Run two strictly increasing monotonic stack passes — one left-to-right for `prevSmaller` and one right-to-left for `nextSmaller` — and set `res[i] = nextSmaller[i] - prevSmaller[i] - 1`.",
        ],
        "explanations": [
            "For [2, 1, 5, 6, 2, 3], bar 1 (height 1) spans all 6 bars; bar 2 (height 5) spans [5, 6] of width 2; bar 4 (height 2) spans [5, 6, 2, 3] of width 4.",
            "All bars have equal height 4, so every bar spans the entire array of width 4.",
            "In [1, 2, 3, 4], bar i extends from i to the end, giving widths [4, 3, 2, 1].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxBarWidths",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        left = [-1] * n
        st: List[int] = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            left[i] = st[-1] if st else -1
            st.append(i)

        res = [0] * n
        st.clear()
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            right = st[-1] if st else n
            res[i] = right - left[i] - 1
            st.append(i)
        return res""",
        "java": """        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            left[i] = (top > 0) ? st[top - 1] : -1;
            st[top++] = i;
        }
        int[] res = new int[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int right = (top > 0) ? st[top - 1] : n;
            res[i] = right - left[i] - 1;
            st[top++] = i;
        }
        return res;""",
        "brute": """        n = len(heights)
        res = [0] * n
        for i in range(n):
            h = heights[i]
            l = i
            while l >= 0 and heights[l] >= h:
                l -= 1
            r = i
            while r < n and heights[r] >= h:
                r += 1
            res[i] = r - l - 1
        return res""",
        "visible": [
            {"heights": [2, 1, 5, 6, 2, 3]},
            {"heights": [4, 4, 4, 4]},
            {"heights": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"heights": [10]},
            {"heights": [5, 4, 3, 2, 1]},
            {"heights": [2, 2, 1, 2, 2]},
            {"heights": [-1000000000, 0, 1000000000, 0, -1000000000]},
            {"heights": [3, 1, 3, 1, 3, 1]},
            {"heights": [1, 5, 2, 5, 1]},
            {"heights": [0, 0, 0, 1, 0, 0]},
            {"heights": _rng_ints(5201, 400, -20, 20)},
            {"heights": _rng_ints(5202, 550, -1000000000, 1000000000)},
        ],
    },
    # 53
    {
        "slug": "53-largest-histogram-rectangle-height-cap",
        "title": "Largest Histogram Rectangle With Height Limit",
        "difficulty": "Easy",
        "subtopic": "Histogram Area",
        "companies": ["Amazon", "Google", "Meta", "Adobe", "Salesforce"],
        "desc": (
            "Given an array `heights` of `n` non-negative integers representing histogram bar heights "
            "(each of width `1`) and a non-negative integer `maxHeight`, return the area of the largest "
            "axis-aligned rectangle fitting completely inside the histogram whose height is at most "
            "`maxHeight`, as a 64-bit integer."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "0 <= heights[i] <= 10^9",
            "0 <= maxHeight <= 10^9",
        ],
        "hints": [
            "Any valid rectangle of height `H <= maxHeight` fits in `heights` if and only if it fits in the capped histogram `capped[i] = min(heights[i], maxHeight)`.",
            "Apply the standard monotonic increasing stack algorithm for Largest Rectangle in Histogram to the capped heights using 64-bit arithmetic.",
        ],
        "explanations": [
            "Capping [2, 1, 5, 6, 2, 3] at maxHeight = 3 yields [2, 1, 3, 3, 2, 3]; the best rectangle spans indices 2..5 with height 2 (area 8).",
            "With maxHeight = 10 >= all bars, the standard largest rectangle in [2, 1, 5, 6, 2, 3] has height 5 and width 2 (area 10).",
            "With maxHeight = 0, no rectangle can have positive height, so area is 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "largestRectangleWithCap",
        "params": [("heights", "int[]"), ("maxHeight", "int")],
        "ret": "long",
        "py": """        n = len(heights)
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = min(heights[i], maxHeight) if i < n else 0
            while st and min(heights[st[-1]], maxHeight) > cur:
                h = min(heights[st.pop()], maxHeight)
                left = st[-1] if st else -1
                area = h * (i - left - 1)
                if area > best:
                    best = area
            st.append(i)
        return best""",
        "java": """        int n = heights.length;
        int[] st = new int[n + 1];
        int top = 0;
        long best = 0;
        for (int i = 0; i <= n; i++) {
            int cur = (i < n) ? Math.min(heights[i], maxHeight) : 0;
            while (top > 0 && Math.min(heights[st[top - 1]], maxHeight) > cur) {
                int h = Math.min(heights[st[--top]], maxHeight);
                int left = (top > 0) ? st[top - 1] : -1;
                long area = (long) h * (i - left - 1);
                if (area > best) {
                    best = area;
                }
            }
            st[top++] = i;
        }
        return best;""",
        "brute": """        n = len(heights)
        best = 0
        for l in range(n):
            mn = maxHeight
            for r in range(l, n):
                if heights[r] < mn:
                    mn = heights[r]
                if mn == 0:
                    break
                area = mn * (r - l + 1)
                if area > best:
                    best = area
        return best""",
        "visible": [
            {"heights": [2, 1, 5, 6, 2, 3], "maxHeight": 3},
            {"heights": [2, 1, 5, 6, 2, 3], "maxHeight": 10},
            {"heights": [5, 5, 5], "maxHeight": 0},
        ],
        "hidden": [
            {"heights": [0], "maxHeight": 10},
            {"heights": [1000000000, 1000000000, 1000000000], "maxHeight": 1000000000},
            {"heights": [1000000000, 1000000000, 1000000000], "maxHeight": 500000000},
            {"heights": [1, 2, 3, 4, 5], "maxHeight": 2},
            {"heights": [5, 4, 3, 2, 1], "maxHeight": 3},
            {"heights": [4, 0, 4, 4, 0, 4], "maxHeight": 4},
            {"heights": [10, 2, 10, 10, 2, 10], "maxHeight": 5},
            {"heights": _rng_ints(5301, 400, 0, 5000), "maxHeight": 1200},
            {"heights": _rng_ints(5302, 550, 0, 1000000000), "maxHeight": 400000000},
        ],
    },
    # 54
    {
        "slug": "54-longest-subarray-min-area-at-least-k",
        "title": "Longest Subarray With Min-Height Area at Least K",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Meta", "Amazon", "Microsoft", "Uber"],
        "desc": (
            "Given an array `heights` of `n` non-negative integers and a positive 64-bit integer `target`, "
            "find the maximum length `r - l + 1` of a contiguous subarray `[l, r]` (`0 <= l <= r < n`) "
            "such that `min(heights[l..r]) * (r - l + 1) >= target`. Return `0` if no such subarray exists."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "0 <= heights[i] <= 10^9",
            "1 <= target <= 10^14",
        ],
        "hints": [
            "If a subarray `[l, r]` has minimum value `m = heights[i]` and satisfies `m * (r - l + 1) >= target`, then extending `[l, r]` to the maximal interval where every bar is `>= heights[i]` keeps the minimum equal to `m` while only increasing the length.",
            "Use monotonic stacks to find each bar's maximal dominance width `W[i] = nextSmaller[i] - prevSmaller[i] - 1`, and return the maximum `W[i]` over all `i` with `heights[i] * W[i] >= target`.",
        ],
        "explanations": [
            "In [2, 1, 5, 6, 2, 3] with target = 8: subarray [5, 6, 2, 3] has min 2 and length 4 (2 * 4 = 8 >= 8), giving max length 4.",
            "With target = 12, the largest possible min*len in [2, 1, 5, 6, 2, 3] is 10 (< 12), so return 0.",
            "In [3, 3, 3, 3] with target = 10, the full array gives 3 * 4 = 12 >= 10, so max length is 4.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestSubarrayMinArea",
        "params": [("heights", "int[]"), ("target", "long")],
        "ret": "int",
        "py": """        n = len(heights)
        left = [-1] * n
        st: List[int] = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            left[i] = st[-1] if st else -1
            st.append(i)

        best = 0
        st.clear()
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            right = st[-1] if st else n
            width = right - left[i] - 1
            if h * width >= target and width > best:
                best = width
            st.append(i)
        return best""",
        "java": """        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            left[i] = (top > 0) ? st[top - 1] : -1;
            st[top++] = i;
        }
        int best = 0;
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int right = (top > 0) ? st[top - 1] : n;
            int width = right - left[i] - 1;
            if ((long) h * width >= target && width > best) {
                best = width;
            }
            st[top++] = i;
        }
        return best;""",
        "brute": """        n = len(heights)
        best = 0
        for l in range(n):
            mn = heights[l]
            for r in range(l, n):
                if heights[r] < mn:
                    mn = heights[r]
                if mn == 0:
                    break
                length = r - l + 1
                if mn * length >= target and length > best:
                    best = length
        return best""",
        "visible": [
            {"heights": [2, 1, 5, 6, 2, 3], "target": 8},
            {"heights": [2, 1, 5, 6, 2, 3], "target": 12},
            {"heights": [3, 3, 3, 3], "target": 10},
        ],
        "hidden": [
            {"heights": [0], "target": 1},
            {"heights": [1000000000], "target": 1000000000},
            {"heights": [1000000000, 1000000000, 1000000000], "target": 3000000000},
            {"heights": [1000000000, 1000000000, 1000000000], "target": 3000000001},
            {"heights": [1, 2, 3, 4, 5], "target": 6},
            {"heights": [5, 4, 3, 2, 1], "target": 8},
            {"heights": [0, 5, 5, 0, 2, 2, 2, 2, 2], "target": 10},
            {"heights": _rng_ints(5401, 400, 0, 500), "target": 4000},
            {"heights": _rng_ints(5402, 550, 0, 1000000000), "target": 5000000000},
        ],
    },
    # 55
    {
        "slug": "55-sliding-window-minimum",
        "title": "Sliding Window Minimum",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`). "
            "A sliding window of size `k` moves from the very left of the array to the very right, advancing "
            "by one position each step. Return an integer array of length `n - k + 1` containing the minimum "
            "element inside each window."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Whenever a newer element `nums[i]` is less than or equal to an older element inside the same window, the older element can never be the minimum of this or any future window.",
            "Maintain a monotonic increasing deque of indices: evict out-of-window indices from the front and larger-or-equal elements from the back so the front always holds the window minimum.",
        ],
        "explanations": [
            "Window minimums for [1,3,-1], [3,-1,-3], [-1,-3,5], [-3,5,3], [5,3,6], [3,6,7] are [-1, -3, -3, -3, 3, 3].",
            "Single element with k = 1 gives [5].",
            "With k = 4 equal to the array length, there is one window whose minimum is 1.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "minSlidingWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        dq: deque[int] = deque()
        res: List[int] = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] >= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] >= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                res[i - k + 1] = nums[dq[head]];
            }
        }
        return res;""",
        "brute": """        return [min(nums[i : i + k]) for i in range(len(nums) - k + 1)]""",
        "visible": [
            {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3},
            {"nums": [5], "k": 1},
            {"nums": [4, 2, 1, 3], "k": 4},
        ],
        "hidden": [
            {"nums": [7, 7, 7, 7, 7], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 3},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 3},
            {"nums": [-1000000000, 1000000000, -1000000000, 0], "k": 2},
            {"nums": [9, 1, 8, 2, 7, 3], "k": 1},
            {"nums": [2, 2, 1, 2, 2, 1, 2], "k": 3},
            {"nums": [-5, -1, -8, -3, -2, -9], "k": 4},
            {"nums": _rng_ints(5501, 600, -1000, 1000), "k": 50},
            {"nums": _rng_ints(5502, 800, -1000000000, 1000000000), "k": 120},
        ],
    },
    # 56
    {
        "slug": "56-sliding-window-max-minus-min",
        "title": "Sliding Window Range",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Uber", "Goldman Sachs"],
        "desc": (
            "Given an integer array `nums` of length `n` and a window size `k` (`1 <= k <= n`), return an "
            "integer array of length `n - k + 1` where the `i`-th value is the range `max - min` of the "
            "contiguous window `nums[i .. i + k - 1]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Track both the sliding window maximum and sliding window minimum simultaneously in a single pass.",
            "Maintain a decreasing deque for the window maximum and an increasing deque for the window minimum; at each step `i >= k - 1`, record `nums[maxDq[0]] - nums[minDq[0]]`.",
        ],
        "explanations": [
            "Windows [4,2,7], [2,7,1], [7,1,5] have ranges 7-2=5, 7-1=6, 7-1=6.",
            "Every window of size 1 has max == min, so all ranges are 0.",
            "All elements are equal, so every window has range 0.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "slidingWindowRange",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        res: List[int] = []
        for i, x in enumerate(nums):
            while max_dq and max_dq[0] <= i - k:
                max_dq.popleft()
            while min_dq and min_dq[0] <= i - k:
                min_dq.popleft()
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(i)
            min_dq.append(i)
            if i >= k - 1:
                res.append(nums[max_dq[0]] - nums[min_dq[0]])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        for (int i = 0; i < n; i++) {
            while (maxH < maxT && maxDq[maxH] <= i - k) {
                maxH++;
            }
            while (minH < minT && minDq[minH] <= i - k) {
                minH++;
            }
            int x = nums[i];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = i;
            minDq[minT++] = i;
            if (i >= k - 1) {
                res[i - k + 1] = nums[maxDq[maxH]] - nums[minDq[minH]];
            }
        }
        return res;""",
        "brute": """        return [max(nums[i : i + k]) - min(nums[i : i + k]) for i in range(len(nums) - k + 1)]""",
        "visible": [
            {"nums": [4, 2, 7, 1, 5], "k": 3},
            {"nums": [10, -3, 8], "k": 1},
            {"nums": [6, 6, 6, 6], "k": 2},
        ],
        "hidden": [
            {"nums": [42], "k": 1},
            {"nums": [-1000000000, 1000000000], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 4},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 4},
            {"nums": [-10, -2, -15, -1, -8], "k": 3},
            {"nums": [1, 100, 1, 100, 1, 100], "k": 2},
            {"nums": [5, 3, 5, 3, 5], "k": 5},
            {"nums": _rng_ints(5601, 600, -5000, 5000), "k": 45},
            {"nums": _rng_ints(5602, 800, -1000000000, 1000000000), "k": 100},
        ],
    },
    # 57
    {
        "slug": "57-max-of-sliding-window-minimums",
        "title": "Maximum of Sliding Window Minimums",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Microsoft", "Google", "Meta"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "consider every contiguous subarray (window) of length `k`. Return the maximum value among "
            "the minimums of all `n - k + 1` windows."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Compute the minimum of every length-`k` sliding window in `O(1)` amortized time per step using a monotonic increasing deque.",
            "Keep a running maximum over the front of the deque once the window reaches size `k`.",
        ],
        "explanations": [
            "Window minimums of size 3 in [2, 5, 4, 6, 8] are min(2,5,4)=2, min(5,4,6)=4, min(4,6,8)=4; their maximum is 4.",
            "With k = 1, the window minimums are the elements themselves, so the maximum is 9.",
            "With k = n, the only window is the entire array, whose minimum is -10.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "maxOfWindowMinimums",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        dq: deque[int] = deque()
        best = -10**18
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] >= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                val = nums[dq[0]]
                if val > best:
                    best = val
        return best""",
        "java": """        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int best = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] >= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                int val = nums[dq[head]];
                if (val > best) {
                    best = val;
                }
            }
        }
        return best;""",
        "brute": """        return max(min(nums[i : i + k]) for i in range(len(nums) - k + 1))""",
        "visible": [
            {"nums": [2, 5, 4, 6, 8], "k": 3},
            {"nums": [1, 9, 3, 7], "k": 1},
            {"nums": [-2, -10, -5, -1], "k": 4},
        ],
        "hidden": [
            {"nums": [-1000000000], "k": 1},
            {"nums": [3, 3, 3, 3, 3], "k": 3},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 2},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 2},
            {"nums": [10, 1, 10, 10, 10, 1], "k": 3},
            {"nums": [-1000000000, -999999999, -1000000000], "k": 2},
            {"nums": [8, 2, 4, 6, 9, 7, 1, 5], "k": 4},
            {"nums": _rng_ints(5701, 600, -10000, 10000), "k": 60},
            {"nums": _rng_ints(5702, 800, -1000000000, 1000000000), "k": 150},
        ],
    },
    # 58
    {
        "slug": "58-min-of-sliding-window-maximums",
        "title": "Minimum of Sliding Window Maximums",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Oracle"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "consider every contiguous subarray (window) of length `k`. Return the minimum value among "
            "the maximums of all `n - k + 1` windows."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Use a monotonic decreasing deque of indices to obtain the maximum of every length-`k` window in `O(n)` total time.",
            "Update a running minimum with `nums[dq[0]]` whenever `i >= k - 1`.",
        ],
        "explanations": [
            "Window maximums of size 3 in [1, 3, 2, 5, 4] are max(1,3,2)=3, max(3,2,5)=5, max(2,5,4)=5; their minimum is 3.",
            "With k = 1, the window maximums are the elements themselves, so the minimum is -4.",
            "With k = n, the only window is the entire array, whose maximum is 8.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "minOfWindowMaximums",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        dq: deque[int] = deque()
        best = 10**18
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                val = nums[dq[0]]
                if val < best:
                    best = val
        return best""",
        "java": """        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int best = Integer.MAX_VALUE;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] <= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                int val = nums[dq[head]];
                if (val < best) {
                    best = val;
                }
            }
        }
        return best;""",
        "brute": """        return min(max(nums[i : i + k]) for i in range(len(nums) - k + 1))""",
        "visible": [
            {"nums": [1, 3, 2, 5, 4], "k": 3},
            {"nums": [5, -4, 9, 2], "k": 1},
            {"nums": [2, 8, 3, 6], "k": 4},
        ],
        "hidden": [
            {"nums": [1000000000], "k": 1},
            {"nums": [-2, -2, -2, -2], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 3},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 3},
            {"nums": [10, 1, 1, 1, 10], "k": 3},
            {"nums": [1000000000, 999999999, 1000000000], "k": 2},
            {"nums": [-1, -5, -3, -8, -6, -4, -9], "k": 3},
            {"nums": _rng_ints(5801, 600, -10000, 10000), "k": 60},
            {"nums": _rng_ints(5802, 800, -1000000000, 1000000000), "k": 150},
        ],
    },
    # 59
    {
        "slug": "59-sum-of-window-max-and-min",
        "title": "Sum of Sliding Window Maximum and Minimum",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Bloomberg", "Microsoft"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "compute `(windowMax + windowMin)` for every contiguous subarray of length `k`, and return "
            "the sum of these values across all `n - k + 1` windows as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Maintain two monotonic deques simultaneously: a decreasing deque for `windowMax` and an increasing deque for `windowMin`.",
            "For each `i >= k - 1`, add `nums[maxDq[0]] + nums[minDq[0]]` into a 64-bit accumulator.",
        ],
        "explanations": [
            "Windows of size 4 in [2, 5, -1, 7, -3, -1, -2]: (7-1)=6, (7-3)=4, (7-3)=4, (7-3)=4 -> sum = 18.",
            "With k = 1, each element x contributes 2*x: 2*(3 + (-1) + 4) = 12.",
            "Single window [10, 20, 30] has max + min = 30 + 10 = 40.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "sumWindowMaxMin",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        total = 0
        for i, x in enumerate(nums):
            while max_dq and max_dq[0] <= i - k:
                max_dq.popleft()
            while min_dq and min_dq[0] <= i - k:
                min_dq.popleft()
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(i)
            min_dq.append(i)
            if i >= k - 1:
                total += nums[max_dq[0]] + nums[min_dq[0]]
        return total""",
        "java": """        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        long total = 0;
        for (int i = 0; i < n; i++) {
            while (maxH < maxT && maxDq[maxH] <= i - k) {
                maxH++;
            }
            while (minH < minT && minDq[minH] <= i - k) {
                minH++;
            }
            int x = nums[i];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = i;
            minDq[minT++] = i;
            if (i >= k - 1) {
                total += (long) nums[maxDq[maxH]] + (long) nums[minDq[minH]];
            }
        }
        return total;""",
        "brute": """        return sum(max(nums[i : i + k]) + min(nums[i : i + k]) for i in range(len(nums) - k + 1))""",
        "visible": [
            {"nums": [2, 5, -1, 7, -3, -1, -2], "k": 4},
            {"nums": [3, -1, 4], "k": 1},
            {"nums": [10, 20, 30], "k": 3},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000], "k": 2},
            {"nums": [-1000000000, -1000000000, -1000000000], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [-1000000000, 1000000000, -1000000000, 1000000000], "k": 2},
            {"nums": [5, 5, 5, 5, 5], "k": 4},
            {"nums": _rng_ints(5901, 600, -50000, 50000), "k": 55},
            {"nums": _rng_ints(5902, 800, -1000000000, 1000000000), "k": 100},
        ],
    },
    # 60
    {
        "slug": "60-count-subarrays-with-range-at-most-k",
        "title": "Count Subarrays With Range at Most K",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Microsoft"],
        "desc": (
            "Given an integer array `nums` of length `n` and a non-negative integer `k`, return the total "
            "number of non-empty contiguous subarrays `[l, r]` (`0 <= l <= r < n`) whose range satisfies "
            "`max(nums[l..r]) - min(nums[l..r]) <= k`. Return the count as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= 2 * 10^9",
        ],
        "hints": [
            "If `[left, right]` has `max - min <= k`, then every subarray `[l, right]` with `left <= l <= right` also satisfies `max - min <= k`.",
            "Maintain two pointers `[left, right]` along with a decreasing max-deque and increasing min-deque: advance `left` while `nums[maxDq[0]] - nums[minDq[0]] > k`, then add `right - left + 1` to the count.",
        ],
        "explanations": [
            "In [5, 4, 2, 4] with k = 2, valid subarrays are [5],[4],[2],[4],[5,4],[4,2],[2,4],[4,2,4] = 8.",
            "With k = 0, only subarrays of identical values qualify: [1],[2],[2],[2,2],[3] = 5.",
            "With k = 10 >= global range, all 4 * 5 / 2 = 10 non-empty subarrays qualify.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countSubarraysRangeAtMostK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(right)
            min_dq.append(right)
            while nums[max_dq[0]] - nums[min_dq[0]] > k:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
            ans += right - left + 1
        return ans""",
        "java": """        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = right;
            minDq[minT++] = right;
            while ((long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] > k) {
                left++;
                if (maxDq[maxH] < left) {
                    maxH++;
                }
                if (minDq[minH] < left) {
                    minH++;
                }
            }
            ans += right - left + 1;
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for l in range(n):
            mn = mx = nums[l]
            for r in range(l, n):
                v = nums[r]
                if v < mn:
                    mn = v
                if v > mx:
                    mx = v
                if mx - mn > k:
                    break
                ans += 1
        return ans""",
        "visible": [
            {"nums": [5, 4, 2, 4], "k": 2},
            {"nums": [1, 2, 2, 3], "k": 0},
            {"nums": [1, 5, 3, 8], "k": 10},
        ],
        "hidden": [
            {"nums": [42], "k": 0},
            {"nums": [7, 7, 7, 7, 7], "k": 0},
            {"nums": [-1000000000, 1000000000], "k": 2000000000},
            {"nums": [-1000000000, 1000000000], "k": 1999999999},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 2},
            {"nums": [10, 8, 6, 4, 2, 0], "k": 3},
            {"nums": [1, 10, 2, 9, 3, 8], "k": 5},
            {"nums": _rng_ints(6001, 400, -100, 100), "k": 40},
            {"nums": _rng_ints(6002, 550, -1000000000, 1000000000), "k": 500000000},
        ],
    },
    # 61
    {
        "slug": "61-shortest-subarray-with-range-at-least-k",
        "title": "Shortest Subarray With Range at Least K",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg", "Uber"],
        "desc": (
            "Given an integer array `nums` of length `n` and a non-negative integer `k`, return the length "
            "of the shortest non-empty contiguous subarray `[l, r]` (`0 <= l <= r < n`) whose range "
            "satisfies `max(nums[l..r]) - min(nums[l..r]) >= k`. If no such subarray exists, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= 2 * 10^9",
        ],
        "hints": [
            "Expanding a subarray can only keep or increase `max - min`, while shrinking from the left can only keep or decrease `max - min`.",
            "Maintain two pointers `[left, right]` with a max-deque and min-deque: whenever `left <= right` and `nums[maxDq[0]] - nums[minDq[0]] >= k`, update the best length and advance `left`.",
        ],
        "explanations": [
            "Subarray [2, 8] has range 6 >= 5 and length 2, which is the shortest possible.",
            "The maximum range across the entire array [1, 2, 3] is 2 < 5, so return -1.",
            "With k = 0, any single-element subarray has range 0 >= 0, so the shortest length is 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "shortestSubarrayRangeAtLeastK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        left = 0
        best = n + 1
        for right, x in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(right)
            min_dq.append(right)
            while left <= right and nums[max_dq[0]] - nums[min_dq[0]] >= k:
                length = right - left + 1
                if length < best:
                    best = length
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
        return best if best <= n else -1""",
        "java": """        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int left = 0;
        int best = n + 1;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = right;
            minDq[minT++] = right;
            while (left <= right && (long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] >= k) {
                int len = right - left + 1;
                if (len < best) {
                    best = len;
                }
                left++;
                if (maxDq[maxH] < left) {
                    maxH++;
                }
                if (minDq[minH] < left) {
                    minH++;
                }
            }
        }
        return best <= n ? best : -1;""",
        "brute": """        n = len(nums)
        best = n + 1
        for l in range(n):
            mn = mx = nums[l]
            for r in range(l, n):
                v = nums[r]
                if v < mn:
                    mn = v
                if v > mx:
                    mx = v
                if mx - mn >= k:
                    if r - l + 1 < best:
                        best = r - l + 1
                    break
        return best if best <= n else -1""",
        "visible": [
            {"nums": [4, 2, 8, 5, 1], "k": 5},
            {"nums": [1, 2, 3], "k": 5},
            {"nums": [7, 7, 7], "k": 0},
        ],
        "hidden": [
            {"nums": [5], "k": 0},
            {"nums": [5], "k": 1},
            {"nums": [3, 3, 3, 3], "k": 1},
            {"nums": [-1000000000, 0, 1000000000], "k": 2000000000},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 4},
            {"nums": [10, 9, 8, 7, 1, 2], "k": 6},
            {"nums": [5, 5, 10, 10, 3, 10], "k": 7},
            {"nums": _rng_ints(6101, 400, -100, 100), "k": 120},
            {"nums": _rng_ints(6102, 550, -1000000000, 1000000000), "k": 1500000000},
        ],
    },
    # 62
    {
        "slug": "62-minimum-cost-jump-within-k",
        "title": "Minimum Cost Jump Within Distance K",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Atlassian"],
        "desc": (
            "You are given an integer array `cost` of length `n` and a positive integer `k`. You start at "
            "index `0` and must reach index `n - 1`. From index `i`, you may jump to any index `j` satisfying "
            "`i + 1 <= j <= min(n - 1, i + k)`. You pay `cost[i]` for every index you visit, including both "
            "the start index `0` and the destination index `n - 1` (if `n == 1`, you pay `cost[0]` once). "
            "Costs may be negative, zero, or positive. Return the minimum total cost to reach `n - 1` as a "
            "64-bit integer."
        ),
        "cons": [
            "1 <= cost.length <= 10^5",
            "-10^9 <= cost[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Define `dp[i]` as the minimum total cost to reach index `i`: `dp[0] = cost[0]` and `dp[i] = cost[i] + min(dp[j] for max(0, i - k) <= j < i)`.",
            "Maintain a monotonic increasing deque of previous indices `j` ordered by `dp[j]` so each `dp[i]` is computed in `O(1)` amortized time.",
        ],
        "explanations": [
            "Jump 0 -> 1 -> 3 -> 4 (each jump <= 2): total cost = 1 + (-2) + (-1) + 2 = 0.",
            "With k = 3, jump directly from index 0 to index 3: total cost = 10 + 1 = 11.",
            "All costs are negative, so visiting every index 0 -> 1 -> 2 minimizes cost: (-2) + (-3) + (-4) = -9.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minCostJump",
        "params": [("cost", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(cost)
        dp = [0] * n
        dp[0] = cost[0]
        dq: deque[int] = deque([0])
        for i in range(1, n):
            while dq[0] < i - k:
                dq.popleft()
            dp[i] = dp[dq[0]] + cost[i]
            while dq and dp[dq[-1]] >= dp[i]:
                dq.pop()
            dq.append(i)
        return dp[n - 1]""",
        "java": """        int n = cost.length;
        long[] dp = new long[n];
        dp[0] = cost[0];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        dq[tail++] = 0;
        for (int i = 1; i < n; i++) {
            while (dq[head] < i - k) {
                head++;
            }
            dp[i] = dp[dq[head]] + cost[i];
            while (head < tail && dp[dq[tail - 1]] >= dp[i]) {
                tail--;
            }
            dq[tail++] = i;
        }
        return dp[n - 1];""",
        "brute": """        n = len(cost)
        dp = [0] * n
        dp[0] = cost[0]
        for i in range(1, n):
            lo = max(0, i - k)
            dp[i] = cost[i] + min(dp[lo:i])
        return dp[n - 1]""",
        "visible": [
            {"cost": [1, -2, 5, -1, 2], "k": 2},
            {"cost": [10, 100, 100, 1], "k": 3},
            {"cost": [-2, -3, -4], "k": 2},
        ],
        "hidden": [
            {"cost": [7], "k": 1},
            {"cost": [-5], "k": 10},
            {"cost": [1, 2, 3, 4, 5], "k": 1},
            {"cost": [1000000000, 1000000000, 1000000000, 1000000000], "k": 1},
            {"cost": [-1000000000, -1000000000, -1000000000, -1000000000], "k": 2},
            {"cost": [0, 0, 0, 0, 0], "k": 2},
            {"cost": [5, 10, -3, 10, 10, -2, 4], "k": 3},
            {"cost": _rng_ints(6201, 600, -500, 500), "k": 40},
            {"cost": _rng_ints(6202, 800, -1000000000, 1000000000), "k": 80},
        ],
    },
    # 63
    {
        "slug": "63-max-value-of-equation",
        "title": "Max Value of Equation",
        "difficulty": "Hard",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Goldman Sachs"],
        "desc": (
            "You are given an array `points` containing coordinates of `n` points on a 2D plane, where "
            "`points[i] = [xi, yi]` is sorted by `xi` in strictly increasing order (`x0 < x1 < ... < x_{n-1}`), "
            "and a positive integer `k`. Return the maximum value of the equation `yi + yj + |xi - xj|` "
            "over all pairs of indices `0 <= i < j < n` satisfying `|xi - xj| <= k`. It is guaranteed that "
            "at least one such pair exists."
        ),
        "cons": [
            "2 <= points.length <= 10^5",
            "points[i].length == 2",
            "-10^8 <= xi, yi <= 10^8",
            "points[i][0] < points[i + 1][0] for all 0 <= i < n - 1",
            "1 <= k <= 2 * 10^8",
            "At least one pair (i, j) with i < j and xj - xi <= k exists.",
        ],
        "hints": [
            "Since `xi < xj`, rewrite `yi + yj + |xi - xj|` as `(yj + xj) + (yi - xi)`. For a fixed `j`, you want to maximize `yi - xi` over all `i < j` with `xj - xi <= k`.",
            "Maintain a monotonic decreasing deque of `(yi - xi, xi)`: evict from the front while `xj - xi > k`, evaluate `(yj + xj) + front`, and evict from the back while `back <= yj - xj`.",
        ],
        "explanations": [
            "Points [1,3] and [2,0] have x-distance 1 <= 1 and give 3 + 0 + |1 - 2| = 4.",
            "Points [0,0] and [3,0] have x-distance 3 <= 3 and give 0 + 0 + |0 - 3| = 3.",
            "Points [-10,5] and [-8,4] have x-distance 2 <= 3 and give 5 + 4 + 2 = 11.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "findMaxValueOfEquation",
        "params": [("points", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        dq: deque[tuple[int, int]] = deque()
        best = -10**18
        for x, y in points:
            while dq and x - dq[0][1] > k:
                dq.popleft()
            if dq:
                val = y + x + dq[0][0]
                if val > best:
                    best = val
            key = y - x
            while dq and dq[-1][0] <= key:
                dq.pop()
            dq.append((key, x))
        return best""",
        "java": """        int n = points.length;
        int[] dqKey = new int[n];
        int[] dqX = new int[n];
        int head = 0, tail = 0;
        int best = Integer.MIN_VALUE;
        for (int[] pt : points) {
            int x = pt[0];
            int y = pt[1];
            while (head < tail && x - dqX[head] > k) {
                head++;
            }
            if (head < tail) {
                int val = y + x + dqKey[head];
                if (val > best) {
                    best = val;
                }
            }
            int key = y - x;
            while (head < tail && dqKey[tail - 1] <= key) {
                tail--;
            }
            dqKey[tail] = key;
            dqX[tail] = x;
            tail++;
        }
        return best;""",
        "brute": """        n = len(points)
        best = -10**18
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                if xj - xi > k:
                    break
                val = yi + yj + (xj - xi)
                if val > best:
                    best = val
        return best""",
        "visible": [
            {"points": [[1, 3], [2, 0], [5, 10], [6, -10]], "k": 1},
            {"points": [[0, 0], [3, 0], [9, 2]], "k": 3},
            {"points": [[-10, 5], [-8, 4], [-2, 10]], "k": 3},
        ],
        "hidden": [
            {"points": [[-100000000, -100000000], [100000000, -100000000]], "k": 200000000},
            {"points": [[-100000000, 100000000], [100000000, 100000000]], "k": 200000000},
            {"points": [[-19, 9], [-15, -19], [-5, -8]], "k": 10},
            {"points": [[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]], "k": 2},
            {"points": [[1, 10], [2, 8], [3, 6], [4, 4], [5, 2]], "k": 4},
            {"points": [[-5, -10], [-3, -20], [-1, -15], [0, -12]], "k": 2},
            {"points": [[0, 5], [1, 5], [2, 5], [10, 100], [15, 100]], "k": 5},
            {"points": _rng_points(6301, 400, 5, -10000, 10000), "k": 60},
            {"points": _rng_points(6302, 550, 10, -100000000, 100000000), "k": 250},
        ],
    },
    # 64
    {
        "slug": "64-max-subsequence-sum-bounded-gaps",
        "title": "Maximum Subsequence Sum With Bounded Gaps",
        "difficulty": "Hard",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Meta", "Amazon", "Netflix", "Bloomberg"],
        "desc": (
            "You are given an integer array `nums` of length `n` and two integers `minGap` and `maxGap` "
            "satisfying `1 <= minGap <= maxGap <= n`. Choose a non-empty subsequence of indices "
            "`0 <= i_0 < i_1 < ... < i_m < n` such that every consecutive pair of chosen indices satisfies "
            "`minGap <= i_t - i_{t-1} <= maxGap`. Return the maximum possible sum "
            "`nums[i_0] + nums[i_1] + ... + nums[i_m]` as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= minGap <= maxGap <= nums.length",
        ],
        "hints": [
            "Let `dp[i]` be the maximum valid subsequence sum ending at index `i`. Then `dp[i] = nums[i] + max(0, max_{j in [i - maxGap, i - minGap]} dp[j])`.",
            "Maintain a monotonic decreasing deque over the delayed sliding window `[i - maxGap, i - minGap]`: insert index `i - minGap` (when `>= 0`), evict indices `< i - maxGap`, and read `dp[dq[0]]` in `O(1)` amortized time.",
        ],
        "explanations": [
            "In [10, 2, -10, 5, 20] with gaps in [2, 3], picking indices 1 (value 2) and 4 (value 20) has gap 3 and sum 22.",
            "With all negative values [-5, -2, -8, -3], the best non-empty subsequence picks the single largest element -2.",
            "With minGap = 1 and maxGap = 1, consecutive chosen indices must be adjacent, so this reduces to maximum subarray sum: [4, -1, 2, 1] -> 6.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxBoundedGapSubsequence",
        "params": [("nums", "int[]"), ("minGap", "int"), ("maxGap", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        dp = [0] * n
        dq: deque[int] = deque()
        best = -10**30
        for i in range(n):
            add = i - minGap
            if add >= 0:
                while dq and dp[dq[-1]] <= dp[add]:
                    dq.pop()
                dq.append(add)
            while dq and dq[0] < i - maxGap:
                dq.popleft()
            prev_best = dp[dq[0]] if dq and dp[dq[0]] > 0 else 0
            dp[i] = nums[i] + prev_best
            if dp[i] > best:
                best = dp[i]
        return best""",
        "java": """        int n = nums.length;
        long[] dp = new long[n];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            int add = i - minGap;
            if (add >= 0) {
                while (head < tail && dp[dq[tail - 1]] <= dp[add]) {
                    tail--;
                }
                dq[tail++] = add;
            }
            while (head < tail && dq[head] < i - maxGap) {
                head++;
            }
            long prevBest = (head < tail && dp[dq[head]] > 0) ? dp[dq[head]] : 0L;
            dp[i] = nums[i] + prevBest;
            if (dp[i] > best) {
                best = dp[i];
            }
        }
        return best;""",
        "brute": """        n = len(nums)
        dp = [0] * n
        best = -10**30
        for i in range(n):
            lo = max(0, i - maxGap)
            hi = i - minGap
            prev_best = 0
            for j in range(lo, hi + 1):
                if dp[j] > prev_best:
                    prev_best = dp[j]
            dp[i] = nums[i] + prev_best
            if dp[i] > best:
                best = dp[i]
        return best""",
        "visible": [
            {"nums": [10, 2, -10, 5, 20], "minGap": 2, "maxGap": 3},
            {"nums": [-5, -2, -8, -3], "minGap": 1, "maxGap": 2},
            {"nums": [-2, 1, -3, 4, -1, 2, 1, -5, 4], "minGap": 1, "maxGap": 1},
        ],
        "hidden": [
            {"nums": [-1000000000], "minGap": 1, "maxGap": 1},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000], "minGap": 1, "maxGap": 4},
            {"nums": [5, -1, -1, 5, -1, -1, 5], "minGap": 3, "maxGap": 3},
            {"nums": [10, 20, 30, 40], "minGap": 4, "maxGap": 4},
            {"nums": [3, -5, 4, -2, 7, -1, 6], "minGap": 2, "maxGap": 4},
            {"nums": [0, 0, 0, 0, 0], "minGap": 2, "maxGap": 3},
            {"nums": [-1, 10, -2, -3, 10, -4, 10], "minGap": 2, "maxGap": 2},
            {"nums": _rng_ints(6401, 600, -1000, 1000), "minGap": 5, "maxGap": 60},
            {"nums": _rng_ints(6402, 800, -1000000000, 1000000000), "minGap": 10, "maxGap": 100},
        ],
    },
    # 65
    {
        "slug": "65-count-windows-where-first-is-max",
        "title": "Count Fixed Windows Where First Element Is Maximum",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Microsoft", "Adobe"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "return the number of contiguous sliding windows `[l, l + k - 1]` (`0 <= l <= n - k`) "
            "whose first element `nums[l]` is greater than or equal to every element in that window."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "For any window `[l, l + k - 1]`, `nums[l]` is greater than or equal to every element in the window if and only if `nums[l] == max(nums[l .. l + k - 1])`.",
            "Compute the maximum of every length-`k` window using a monotonic decreasing deque and count how many windows satisfy `nums[i - k + 1] == nums[dq[0]]`.",
        ],
        "explanations": [
            "Windows of size 3 in [5, 3, 5, 2, 1]: [5,3,5] (first=5==max), [3,5,2] (3!=5), [5,2,1] (first=5==max) -> 2 windows.",
            "In strictly increasing [1, 2, 3, 4] with k = 2, no window starts with its maximum -> 0.",
            "With k = 1, every window has 1 element so all 4 windows qualify.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "countWindowsFirstIsMax",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        dq: deque[int] = deque()
        ans = 0
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1 and nums[i - k + 1] == nums[dq[0]]:
                ans += 1
        return ans""",
        "java": """        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] <= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1 && nums[i - k + 1] == nums[dq[head]]) {
                ans++;
            }
        }
        return ans;""",
        "brute": """        return sum(1 for l in range(len(nums) - k + 1) if nums[l] == max(nums[l : l + k]))""",
        "visible": [
            {"nums": [5, 3, 5, 2, 1], "k": 3},
            {"nums": [1, 2, 3, 4], "k": 2},
            {"nums": [7, -2, 9, 0], "k": 1},
        ],
        "hidden": [
            {"nums": [10], "k": 1},
            {"nums": [4, 4, 4, 4, 4], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [10, 1, 2, 3, 4], "k": 5},
            {"nums": [1, 2, 3, 4, 10], "k": 5},
            {"nums": [-1000000000, -1000000000, 1000000000, -1000000000], "k": 2},
            {"nums": [8, 8, 7, 8, 6, 5, 8], "k": 3},
            {"nums": _rng_ints(6501, 600, -50, 50), "k": 40},
            {"nums": _rng_ints(6502, 800, -1000000000, 1000000000), "k": 90},
        ],
    },
    # 66
    {
        "slug": "66-maximum-subarray-sum-bounded-length",
        "title": "Maximum Subarray Sum With Bounded Length",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs", "Bloomberg"],
        "desc": (
            "Given an integer array `nums` of length `n` and two integers `minLen` and `maxLen` satisfying "
            "`1 <= minLen <= maxLen <= n`, return the maximum sum of any contiguous subarray whose length "
            "lies in `[minLen, maxLen]` inclusive, as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= minLen <= maxLen <= nums.length",
        ],
        "hints": [
            "Using prefix sums `pref[0..n]`, a subarray ending at index `end - 1` of length in `[minLen, maxLen]` has sum `pref[end] - pref[l]` for `max(0, end - maxLen) <= l <= end - minLen`.",
            "To maximize `pref[end] - pref[l]`, maintain a monotonic increasing deque of prefix indices `l` so `pref[dq[0]]` is always the minimum prefix sum in the valid window.",
        ],
        "explanations": [
            "In [2, -1, 3, -2, 4] with lengths in [2, 3], subarray [3, -2, 4] of length 3 has sum 5 (best possible).",
            "In [-5, -2, -8, -1] with lengths in [2, 3], best is [-5, -2] of sum -7.",
            "With minLen = maxLen = 3, only length-3 subarrays are allowed: [1, 2, 3]=6 and [2, 3, 4]=9 -> 9.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxSubarraySumBoundedLength",
        "params": [("nums", "int[]"), ("minLen", "int"), ("maxLen", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dq: deque[int] = deque()
        best = -10**30
        for end in range(minLen, n + 1):
            add = end - minLen
            while dq and pref[dq[-1]] >= pref[add]:
                dq.pop()
            dq.append(add)
            while dq[0] < end - maxLen:
                dq.popleft()
            val = pref[end] - pref[dq[0]]
            if val > best:
                best = val
        return best""",
        "java": """        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        int[] dq = new int[n + 1];
        int head = 0, tail = 0;
        long best = Long.MIN_VALUE;
        for (int end = minLen; end <= n; end++) {
            int add = end - minLen;
            while (head < tail && pref[dq[tail - 1]] >= pref[add]) {
                tail--;
            }
            dq[tail++] = add;
            while (dq[head] < end - maxLen) {
                head++;
            }
            long val = pref[end] - pref[dq[head]];
            if (val > best) {
                best = val;
            }
        }
        return best;""",
        "brute": """        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        best = -10**30
        for end in range(minLen, n + 1):
            lo = max(0, end - maxLen)
            hi = end - minLen
            for l in range(lo, hi + 1):
                val = pref[end] - pref[l]
                if val > best:
                    best = val
        return best""",
        "visible": [
            {"nums": [2, -1, 3, -2, 4], "minLen": 2, "maxLen": 3},
            {"nums": [-5, -2, -8, -1], "minLen": 2, "maxLen": 3},
            {"nums": [1, 2, 3, 4], "minLen": 3, "maxLen": 3},
        ],
        "hidden": [
            {"nums": [-1000000000], "minLen": 1, "maxLen": 1},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000], "minLen": 2, "maxLen": 4},
            {"nums": [-1000000000, -1000000000, -1000000000], "minLen": 2, "maxLen": 3},
            {"nums": [5, 5, 5, 5, 5], "minLen": 1, "maxLen": 5},
            {"nums": [10, -100, 20, 30, -100, 40], "minLen": 1, "maxLen": 2},
            {"nums": [3, -2, 5, -1, 4, -6, 2], "minLen": 2, "maxLen": 4},
            {"nums": [0, 0, 0, 0], "minLen": 1, "maxLen": 4},
            {"nums": _rng_ints(6601, 600, -1000, 1000), "minLen": 10, "maxLen": 80},
            {"nums": _rng_ints(6602, 800, -1000000000, 1000000000), "minLen": 20, "maxLen": 120},
        ],
    },
    # 67
    {
        "slug": "67-minimum-subarray-sum-bounded-length",
        "title": "Minimum Subarray Sum With Bounded Length",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given an integer array `nums` of length `n` and two integers `minLen` and `maxLen` satisfying "
            "`1 <= minLen <= maxLen <= n`, return the minimum sum of any contiguous subarray whose length "
            "lies in `[minLen, maxLen]` inclusive, as a 64-bit integer."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= minLen <= maxLen <= nums.length",
        ],
        "hints": [
            "Express the sum of subarray `[l, end - 1]` as `pref[end] - pref[l]`, where `max(0, end - maxLen) <= l <= end - minLen`.",
            "To minimize `pref[end] - pref[l]`, maintain a monotonic decreasing deque of prefix indices `l` so `pref[dq[0]]` always holds the maximum prefix sum in the valid window.",
        ],
        "explanations": [
            "In [3, -4, 2, -5, 1] with lengths in [2, 3], subarray [-4, 2, -5] has length 3 and minimum sum -7.",
            "In [4, 2, 7, 1, 5] with lengths in [2, 3], both [4, 2] and [1, 5] have length 2 and sum 6, which is the minimum.",
            "With minLen = maxLen = 2, length-2 subarrays are [10, -2] = 8 and [-2, 3] = 1, so the minimum is 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minSubarraySumBoundedLength",
        "params": [("nums", "int[]"), ("minLen", "int"), ("maxLen", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dq: deque[int] = deque()
        best = 10**30
        for end in range(minLen, n + 1):
            add = end - minLen
            while dq and pref[dq[-1]] <= pref[add]:
                dq.pop()
            dq.append(add)
            while dq[0] < end - maxLen:
                dq.popleft()
            val = pref[end] - pref[dq[0]]
            if val < best:
                best = val
        return best""",
        "java": """        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        int[] dq = new int[n + 1];
        int head = 0, tail = 0;
        long best = Long.MAX_VALUE;
        for (int end = minLen; end <= n; end++) {
            int add = end - minLen;
            while (head < tail && pref[dq[tail - 1]] <= pref[add]) {
                tail--;
            }
            dq[tail++] = add;
            while (dq[head] < end - maxLen) {
                head++;
            }
            long val = pref[end] - pref[dq[head]];
            if (val < best) {
                best = val;
            }
        }
        return best;""",
        "brute": """        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        best = 10**30
        for end in range(minLen, n + 1):
            lo = max(0, end - maxLen)
            hi = end - minLen
            for l in range(lo, hi + 1):
                val = pref[end] - pref[l]
                if val < best:
                    best = val
        return best""",
        "visible": [
            {"nums": [3, -4, 2, -5, 1], "minLen": 2, "maxLen": 3},
            {"nums": [4, 2, 7, 1, 5], "minLen": 2, "maxLen": 3},
            {"nums": [10, -2, 3], "minLen": 2, "maxLen": 2},
        ],
        "hidden": [
            {"nums": [1000000000], "minLen": 1, "maxLen": 1},
            {"nums": [-1000000000, -1000000000, -1000000000, -1000000000], "minLen": 2, "maxLen": 4},
            {"nums": [1000000000, 1000000000, 1000000000], "minLen": 2, "maxLen": 3},
            {"nums": [-5, -5, -5, -5], "minLen": 1, "maxLen": 4},
            {"nums": [-10, 100, -20, -30, 100, -40], "minLen": 1, "maxLen": 2},
            {"nums": [-3, 2, -5, 1, -4, 6, -2], "minLen": 2, "maxLen": 4},
            {"nums": [0, 0, 0, 0], "minLen": 1, "maxLen": 4},
            {"nums": _rng_ints(6701, 600, -1000, 1000), "minLen": 10, "maxLen": 80},
            {"nums": _rng_ints(6702, 800, -1000000000, 1000000000), "minLen": 20, "maxLen": 120},
        ],
    },
    # 68
    {
        "slug": "68-sliding-window-maximum-index",
        "title": "Sliding Window Maximum Index",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Meta", "Uber"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "return an integer array of length `n - k + 1` containing the 0-based index of the maximum "
            "element in each contiguous sliding window of size `k`. If multiple indices in a window tie "
            "for the maximum value, return the rightmost (largest) such index."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Maintain a strictly decreasing monotonic deque of indices: pop from the back whenever `nums[dq[-1]] <= nums[i]`.",
            "Because equal values evict earlier indices from the back, the front of the deque is guaranteed to be the rightmost index achieving the window maximum.",
        ],
        "explanations": [
            "Windows in [5, 3, 5, 2, 5] with k = 3: [5,3,5]->idx 2 (rightmost 5), [3,5,2]->idx 2, [5,2,5]->idx 4 (rightmost 5).",
            "In [4, 4, 4, 4] with k = 2, the rightmost index in each window is [1, 2, 3].",
            "With k = 1, every window [i..i] returns its own index [0, 1, 2].",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "slidingWindowMaxIndex",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        dq: deque[int] = deque()
        res: List[int] = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(dq[0])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] <= x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                res[i - k + 1] = dq[head];
            }
        }
        return res;""",
        "brute": """        res = []
        for l in range(len(nums) - k + 1):
            best = l
            for j in range(l + 1, l + k):
                if nums[j] >= nums[best]:
                    best = j
            res.append(best)
        return res""",
        "visible": [
            {"nums": [5, 3, 5, 2, 5], "k": 3},
            {"nums": [4, 4, 4, 4], "k": 2},
            {"nums": [9, 1, 5], "k": 1},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [7, 7, 1, 7, 7], "k": 5},
            {"nums": [-1000000000, -1000000000, -1000000000], "k": 2},
            {"nums": [2, 8, 8, 3, 8, 1], "k": 3},
            {"nums": [-5, -1, -1, -2, -1], "k": 4},
            {"nums": _rng_ints(6801, 600, -15, 15), "k": 45},
            {"nums": _rng_ints(6802, 800, -1000000000, 1000000000), "k": 100},
        ],
    },
    # 69
    {
        "slug": "69-sliding-window-minimum-index",
        "title": "Sliding Window Minimum Index",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Microsoft", "Salesforce"],
        "desc": (
            "Given an integer array `nums` of length `n` and a positive integer `k` (`1 <= k <= n`), "
            "return an integer array of length `n - k + 1` containing the 0-based index of the minimum "
            "element in each contiguous sliding window of size `k`. If multiple indices in a window tie "
            "for the minimum value, return the leftmost (smallest) such index."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Maintain a non-decreasing monotonic deque of indices: pop from the back only when `nums[dq[-1]] > nums[i]` (strict inequality).",
            "Keeping earlier equal values ahead of later ones ensures the front of the deque is always the leftmost index achieving the window minimum.",
        ],
        "explanations": [
            "Windows in [2, 5, 2, 4, 2] with k = 3: [2,5,2]->idx 0 (leftmost 2), [5,2,4]->idx 2, [2,4,2]->idx 2 (leftmost 2).",
            "In [4, 4, 4, 4] with k = 2, the leftmost index in each window is [0, 1, 2].",
            "With k = 1, every window returns its own index [0, 1, 2].",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "slidingWindowMinIndex",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        dq: deque[int] = deque()
        res: List[int] = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] > x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(dq[0])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        int[] dq = new int[n];
        int head = 0, tail = 0;
        for (int i = 0; i < n; i++) {
            while (head < tail && dq[head] <= i - k) {
                head++;
            }
            int x = nums[i];
            while (head < tail && nums[dq[tail - 1]] > x) {
                tail--;
            }
            dq[tail++] = i;
            if (i >= k - 1) {
                res[i - k + 1] = dq[head];
            }
        }
        return res;""",
        "brute": """        res = []
        for l in range(len(nums) - k + 1):
            best = l
            for j in range(l + 1, l + k):
                if nums[j] < nums[best]:
                    best = j
            res.append(best)
        return res""",
        "visible": [
            {"nums": [2, 5, 2, 4, 2], "k": 3},
            {"nums": [4, 4, 4, 4], "k": 2},
            {"nums": [9, 1, 5], "k": 1},
        ],
        "hidden": [
            {"nums": [-7], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [1, 1, 7, 1, 1], "k": 5},
            {"nums": [1000000000, 1000000000, 1000000000], "k": 2},
            {"nums": [8, 2, 2, 6, 2, 9], "k": 3},
            {"nums": [-1, -5, -5, -2, -5], "k": 4},
            {"nums": _rng_ints(6901, 600, -15, 15), "k": 45},
            {"nums": _rng_ints(6902, 800, -1000000000, 1000000000), "k": 100},
        ],
    },
    # 70
    {
        "slug": "70-count-windows-with-range-at-most-limit",
        "title": "Count Fixed Windows With Range at Most Limit",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Bloomberg", "Atlassian"],
        "desc": (
            "Given an integer array `nums` of length `n`, a window size `k` (`1 <= k <= n`), and a "
            "non-negative integer `limit`, return the number of contiguous length-`k` sliding windows "
            "`nums[l .. l + k - 1]` (`0 <= l <= n - k`) whose range satisfies `max - min <= limit`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
            "0 <= limit <= 2 * 10^9",
        ],
        "hints": [
            "Track both the window maximum and window minimum over fixed-size length-`k` windows using two monotonic deques.",
            "For each `i >= k - 1`, increment the answer whenever `nums[maxDq[0]] - nums[minDq[0]] <= limit` (using 64-bit subtraction to avoid overflow).",
        ],
        "explanations": [
            "Windows of size 3 in [1, 3, 2, 8, 7, 6]: [1,3,2] (range 2 <= 2), [3,2,8] (6), [2,8,7] (6), [8,7,6] (range 2 <= 2) -> 2 windows.",
            "With limit = 0, only windows whose elements are all identical qualify: [2,2] and [2,2] -> 2.",
            "With k = 1, every window has range 0 <= limit, so all 4 windows qualify.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "countFixedWindowsWithinLimit",
        "params": [("nums", "int[]"), ("k", "int"), ("limit", "int")],
        "ret": "int",
        "py": """        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        ans = 0
        for i, x in enumerate(nums):
            while max_dq and max_dq[0] <= i - k:
                max_dq.popleft()
            while min_dq and min_dq[0] <= i - k:
                min_dq.popleft()
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(i)
            min_dq.append(i)
            if i >= k - 1 and nums[max_dq[0]] - nums[min_dq[0]] <= limit:
                ans += 1
        return ans""",
        "java": """        int n = nums.length;
        int[] maxDq = new int[n];
        int[] minDq = new int[n];
        int maxH = 0, maxT = 0, minH = 0, minT = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            while (maxH < maxT && maxDq[maxH] <= i - k) {
                maxH++;
            }
            while (minH < minT && minDq[minH] <= i - k) {
                minH++;
            }
            int x = nums[i];
            while (maxH < maxT && nums[maxDq[maxT - 1]] <= x) {
                maxT--;
            }
            while (minH < minT && nums[minDq[minT - 1]] >= x) {
                minT--;
            }
            maxDq[maxT++] = i;
            minDq[minT++] = i;
            if (i >= k - 1 && (long) nums[maxDq[maxH]] - (long) nums[minDq[minH]] <= limit) {
                ans++;
            }
        }
        return ans;""",
        "brute": """        return sum(
            1
            for l in range(len(nums) - k + 1)
            if max(nums[l : l + k]) - min(nums[l : l + k]) <= limit
        )""",
        "visible": [
            {"nums": [1, 3, 2, 8, 7, 6], "k": 3, "limit": 2},
            {"nums": [1, 2, 2, 2, 3], "k": 2, "limit": 0},
            {"nums": [10, -5, 20, 3], "k": 1, "limit": 0},
        ],
        "hidden": [
            {"nums": [5], "k": 1, "limit": 0},
            {"nums": [-1000000000, 1000000000], "k": 2, "limit": 2000000000},
            {"nums": [-1000000000, 1000000000], "k": 2, "limit": 1999999999},
            {"nums": [4, 4, 4, 4, 4], "k": 3, "limit": 0},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 4, "limit": 3},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 4, "limit": 2},
            {"nums": [10, 1, 9, 2, 8, 3], "k": 3, "limit": 7},
            {"nums": _rng_ints(7001, 600, -100, 100), "k": 30, "limit": 170},
            {"nums": _rng_ints(7002, 800, -1000000000, 1000000000), "k": 50, "limit": 1900000000},
        ],
    },
    # 71
    {
        "slug": "71-max-profit-within-k-days",
        "title": "Maximum Profit Within K Days",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Goldman Sachs", "Amazon", "Google", "Meta", "Bloomberg"],
        "desc": (
            "You are given an integer array `prices` of length `n`, where `prices[i]` is the price of a "
            "stock on day `i`, and a positive integer `k`. You may complete at most one transaction by "
            "buying on day `i` and selling on day `j` such that `1 <= j - i <= k`. Return the maximum "
            "profit `prices[j] - prices[i]` you can achieve, or `0` if no profitable transaction exists."
        ),
        "cons": [
            "1 <= prices.length <= 10^5",
            "0 <= prices[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "For a fixed selling day `j`, the optimal buying day `i` in `[max(0, j - k), j - 1]` is the one with the minimum `prices[i]`.",
            "Maintain a monotonic increasing deque of candidate buying days: expire indices `< j - k` from the front, update `best = max(best, prices[j] - prices[dq[0]])`, then push `j` while popping prices `>= prices[j]` from the back.",
        ],
        "explanations": [
            "Buy on day 1 (price 1) and sell on day 2 (price 5) for profit 4; buying day 1 and selling day 4 (price 6) is invalid since 4 - 1 = 3 > k = 2.",
            "Prices strictly decrease [7, 6, 4, 3, 1], so no profitable transaction exists; return 0.",
            "With k = 4, buy on day 1 (price 1) and sell on day 4 (price 6) for profit 5.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "maxProfitWithinKDays",
        "params": [("prices", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        dq: deque[int] = deque()
        best = 0
        for j, p in enumerate(prices):
            while dq and dq[0] < j - k:
                dq.popleft()
            if dq:
                profit = p - prices[dq[0]]
                if profit > best:
                    best = profit
            while dq and prices[dq[-1]] >= p:
                dq.pop()
            dq.append(j)
        return best""",
        "java": """        int n = prices.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int best = 0;
        for (int j = 0; j < n; j++) {
            while (head < tail && dq[head] < j - k) {
                head++;
            }
            int p = prices[j];
            if (head < tail) {
                int profit = p - prices[dq[head]];
                if (profit > best) {
                    best = profit;
                }
            }
            while (head < tail && prices[dq[tail - 1]] >= p) {
                tail--;
            }
            dq[tail++] = j;
        }
        return best;""",
        "brute": """        n = len(prices)
        best = 0
        for j in range(1, n):
            lo = max(0, j - k)
            for i in range(lo, j):
                profit = prices[j] - prices[i]
                if profit > best:
                    best = profit
        return best""",
        "visible": [
            {"prices": [7, 1, 5, 3, 6, 4], "k": 2},
            {"prices": [7, 6, 4, 3, 1], "k": 3},
            {"prices": [7, 1, 5, 3, 6, 4], "k": 4},
        ],
        "hidden": [
            {"prices": [10], "k": 1},
            {"prices": [5, 5, 5, 5], "k": 2},
            {"prices": [0, 1000000000], "k": 1},
            {"prices": [1, 2, 3, 4, 5, 6], "k": 1},
            {"prices": [1, 2, 3, 4, 5, 6], "k": 100},
            {"prices": [10, 2, 8, 1, 3, 9], "k": 2},
            {"prices": [100, 1, 2, 3, 4, 100], "k": 3},
            {"prices": _rng_ints(7101, 600, 0, 10000), "k": 35},
            {"prices": _rng_ints(7102, 800, 0, 1000000000), "k": 90},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(42, 72))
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
        helpers = p.get("java_helpers", "")
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }"
            + (f"\n{helpers}\n" if helpers else "\n")
            + "}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} monotonic-stack problems (42-71) cleanly.")


if __name__ == "__main__":
    main()
