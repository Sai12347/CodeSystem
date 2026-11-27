#!/usr/bin/env python3
"""Generate prefix-sums problems 15-43 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "prefix-sums"

ALLOWED_SUBTOPICS = {
    "1D Prefix Sum",
    "2D Submatrix Sum",
    "Difference Array",
    "Hash + Prefix",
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


def _rng_str(seed: int, n: int, alphabet: str) -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


def _rng_queries(seed: int, n: int, q: int) -> list[list[int]]:
    r = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        a = r.randint(0, n - 1)
        b = r.randint(0, n - 1)
        if a > b:
            a, b = b, a
        res.append([a, b])
    return res


def _rng_words(seed: int, n: int) -> list[str]:
    r = random.Random(seed)
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    alpha = vowels + consonants
    out: list[str] = []
    for _ in range(n):
        length = r.randint(1, 6)
        if r.random() < 0.45:
            if length == 1:
                out.append(r.choice(vowels))
            else:
                mid = "".join(r.choice(alpha) for _ in range(length - 2))
                out.append(r.choice(vowels) + mid + r.choice(vowels))
        else:
            out.append("".join(r.choice(alpha) for _ in range(length)))
    return out


def _rng_garbage(seed: int, n: int) -> list[str]:
    r = random.Random(seed)
    chars = "MPG"
    return ["".join(r.choice(chars) for _ in range(r.randint(1, 5))) for _ in range(n)]


def _rng_special_arr(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    arr = [r.randint(1, 100000)]
    for _ in range(n - 1):
        want_diff = r.random() < 0.88
        val = r.randint(1, 99999)
        if want_diff and (val & 1) == (arr[-1] & 1):
            val += 1
        elif not want_diff and (val & 1) != (arr[-1] & 1):
            val += 1
        arr.append(val)
    return arr


def _rng_security(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    arr = [r.randint(10, 50)]
    mode = -1
    for i in range(1, n):
        if i % 17 == 0:
            mode = -mode
        step = r.randint(0, 4)
        nxt = max(0, min(100000, arr[-1] + mode * step))
        arr.append(nxt)
    return arr


def _rng_grid(seed: int, m: int, n: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(lo, hi) for _ in range(n)] for _ in range(m)]


def _rng_binary_grid(seed: int, m: int, n: int, p_one: float = 0.82) -> list[list[int]]:
    r = random.Random(seed)
    return [[1 if r.random() < p_one else 0 for _ in range(n)] for _ in range(m)]


def _rng_xy_grid(seed: int, m: int, n: int) -> list[str]:
    r = random.Random(seed)
    chars = ["X", "Y", ".", "."]
    return ["".join(r.choice(chars) for _ in range(n)) for _ in range(m)]


TASKS = [
    {
        "slug": "15-find-the-highest-altitude",
        "title": "Find the Highest Altitude",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "A biker goes on a road trip consisting of `n + 1` points at different altitudes. The biker starts the trip at point `0` with altitude equal to `0`. You are given an integer array `gain` of length `n` where `gain[i]` is the net gain in altitude between points `i` and `i + 1` for all `0 <= i < n`. Return the highest altitude reached at any point during the trip.",
        "cons": [
            "1 <= gain.length <= 10^5",
            "-100 <= gain[i] <= 100",
        ],
        "hints": [
            "The altitude at point `i + 1` is simply the running prefix sum of `gain[0..i]`.",
            "Remember that the biker starts at altitude `0`, so initialize your maximum altitude to `0` before scanning `gain`.",
        ],
        "explanations": [
            "The altitudes along the trip are [0, -5, -4, 1, 1, -6], so the highest altitude is 1.",
            "The altitudes are [0, -4, -7, -9, -10, -6, -3, -1]; the highest point is the starting altitude 0.",
            "The altitudes are [0, 10, 30, 25, 40], reaching a maximum of 40 at the final point.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "largestAltitude",
        "params": [("gain", "int[]")],
        "ret": "int",
        "py": """        alt = 0
        best = 0
        for g in gain:
            alt += g
            if alt > best:
                best = alt
        return best""",
        "java": """        int alt = 0;
        int best = 0;
        for (int g : gain) {
            alt += g;
            if (alt > best) {
                best = alt;
            }
        }
        return best;""",
        "visible": [
            {"gain": [-5, 1, 5, 0, -7]},
            {"gain": [-4, -3, -2, -1, 4, 3, 2]},
            {"gain": [10, 20, -5, 15]},
        ],
        "hidden": [
            {"gain": [0]},
            {"gain": [-100]},
            {"gain": [100]},
            {"gain": [0, 0, 0, 0]},
            {"gain": [-10, -20, -30, -40]},
            {"gain": [50, -60, 10, -5]},
            {"gain": [1, -1, 2, -2, 3, -3, 2]},
            {"gain": _rng_ints(1501, 2000, -100, 100)},
            {"gain": _rng_ints(1502, 3000, -100, 100)},
        ],
    },
    {
        "slug": "16-minimum-value-to-get-positive-step-by-step-sum",
        "title": "Minimum Value to Get Positive Step by Step Sum",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": "Given an array of integers `nums`, you start with an initial positive integer `startValue`. In each iteration, you calculate the step-by-step sum of `startValue` plus elements in `nums` from left to right. Return the minimum positive integer `startValue` such that the running step-by-step sum is never less than `1`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-100 <= nums[i] <= 100",
        ],
        "hints": [
            "If the running prefix sum of `nums` reaches a minimum value `minPref` (including `0` before the first element), then `startValue + minPref` must be at least `1`.",
            "Track the running prefix sum and its minimum in a single pass, then return `1 - minPref`.",
        ],
        "explanations": [
            "Prefix sums are [-3, -1, -4, 0, 2] with minimum -4, so startValue = 1 - (-4) = 5 keeps every step >= 1.",
            "All prefix sums [1, 3] are positive, so the minimum positive startValue is 1.",
            "Prefix sums are [1, -1, -4] with minimum -4, requiring startValue = 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minStartValue",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        running = 0
        min_pref = 0
        for x in nums:
            running += x
            if running < min_pref:
                min_pref = running
        return 1 - min_pref""",
        "java": """        int running = 0;
        int minPref = 0;
        for (int x : nums) {
            running += x;
            if (running < minPref) {
                minPref = running;
            }
        }
        return 1 - minPref;""",
        "visible": [
            {"nums": [-3, 2, -3, 4, 2]},
            {"nums": [1, 2]},
            {"nums": [1, -2, -3]},
        ],
        "hidden": [
            {"nums": [-100]},
            {"nums": [100]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [-1, -1, -1, -1, -1]},
            {"nums": [5, -5, -1, 10]},
            {"nums": [10, -20, 5, -15, 30]},
            {"nums": [-5, 5, -5, 5, -5]},
            {"nums": _rng_ints(1601, 2000, -100, 100)},
            {"nums": _rng_ints(1602, 3000, -100, 100)},
        ],
    },
    {
        "slug": "17-number-of-ways-to-split-array",
        "title": "Number of Ways to Split Array",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Meta", "Apple"],
        "desc": "You are given a 0-indexed integer array `nums` of length `n`. An index `i` (`0 <= i < n - 1`) forms a valid split if the sum of the first `i + 1` elements `nums[0..i]` is greater than or equal to the sum of the last `n - i - 1` elements `nums[i+1..n-1]`, and there is at least one element to the right of `i`. Return the total number of valid splits in `nums`.",
        "cons": [
            "2 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Precompute the total sum of the array first so that for any prefix sum `left`, the suffix sum is `total - left`.",
            "Be careful of 32-bit integer overflow when summing up to 10^5 values up to 10^9; use 64-bit integers (`long` in Java).",
        ],
        "explanations": [
            "Total sum is 13. Valid splits are i = 0 (10 >= 3) and i = 1 (14 >= -1); i = 2 fails (6 < 7), giving 2.",
            "Total sum is 6. Splits at i = 1 (5 >= 1) and i = 2 (6 >= 0) are valid, giving 2.",
            "With only one split i = 0, left sum -5 equals right sum -5, so the answer is 1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "waysToSplitArray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        total = sum(nums)
        left = 0
        ans = 0
        for i in range(len(nums) - 1):
            left += nums[i]
            if left >= total - left:
                ans += 1
        return ans""",
        "java": """        long total = 0;
        for (int x : nums) {
            total += x;
        }
        long left = 0;
        int ans = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            left += nums[i];
            if (left >= total - left) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [10, 4, -8, 7]},
            {"nums": [2, 3, 1, 0]},
            {"nums": [-5, -5]},
        ],
        "hidden": [
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 100]},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000]},
            {"nums": [-1000000000, -1000000000, -1000000000]},
            {"nums": [5, -10, 5, -10, 5]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [6, 5, 4, 3, 2, 1]},
            {"nums": _rng_ints(1701, 2000, -1000000, 1000000)},
            {"nums": _rng_ints(1702, 3000, -1000000000, 1000000000)},
        ],
    },
    {
        "slug": "18-left-and-right-sum-differences",
        "title": "Left and Right Sum Differences",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Oracle", "Adobe"],
        "desc": "Given a 0-indexed non-negative integer array `nums` of length `n`, return a 0-indexed integer array `answer` of length `n` where `answer[i] = |leftSum[i] - rightSum[i]|`. Here `leftSum[i]` is the sum of elements strictly to the left of index `i` (or `0` if none exist), and `rightSum[i]` is the sum of elements strictly to the right of index `i` (or `0` if none exist).",
        "cons": [
            "1 <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Compute the total sum `rightSum` first, and maintain `leftSum` starting at `0`.",
            "At each index `i`, subtract `nums[i]` from `rightSum`, record `|leftSum - rightSum|`, and then add `nums[i]` to `leftSum`.",
        ],
        "explanations": [
            "leftSum is [0, 10, 14, 22] and rightSum is [15, 11, 3, 0], producing absolute differences [15, 1, 11, 22].",
            "With a single element, both leftSum[0] and rightSum[0] are 0, so the result is [0].",
            "All elements are 0, so every leftSum and rightSum is 0, giving [0, 0, 0].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "leftRightDifference",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        right = sum(nums)
        left = 0
        ans = [0] * len(nums)
        for i, x in enumerate(nums):
            right -= x
            ans[i] = abs(left - right)
            left += x
        return ans""",
        "java": """        long right = 0;
        for (int x : nums) {
            right += x;
        }
        long left = 0;
        int[] ans = new int[nums.length];
        for (int i = 0; i < nums.length; i++) {
            right -= nums[i];
            ans[i] = (int) Math.abs(left - right);
            left += nums[i];
        }
        return ans;""",
        "visible": [
            {"nums": [10, 4, 8, 3]},
            {"nums": [1]},
            {"nums": [0, 0, 0]},
        ],
        "hidden": [
            {"nums": [5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [100000, 0, 100000]},
            {"nums": [0, 5, 0, 5, 0]},
            {"nums": [10, 10, 10, 10]},
            {"nums": [1, 100, 1]},
            {"nums": [7, 3, 1, 9, 2, 8]},
            {"nums": _rng_ints(1801, 1500, 0, 100000)},
            {"nums": _rng_ints(1802, 2500, 0, 100000)},
        ],
    },
    {
        "slug": "19-minimum-operations-to-make-all-array-elements-equal",
        "title": "Minimum Operations to Make All Array Elements Equal",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "You are given an array `nums` consisting of `n` positive integers and an integer array `queries` of length `q`. In one operation, you can increase or decrease any element of `nums` by `1`. For each query `queries[i]`, determine the minimum number of operations needed to make every element of `nums` equal to `queries[i]` (i.e., `sum_j |nums[j] - queries[i]|`). Queries are independent and do not modify `nums`. Return the answers as a list of 64-bit integers.",
        "cons": [
            "1 <= nums.length, queries.length <= 10^5",
            "1 <= nums[i], queries[i] <= 10^9",
        ],
        "hints": [
            "Sort `nums` and build a prefix sum array so you can quickly sum all elements smaller than `q` and all elements greater than or equal to `q`.",
            "Use binary search to find the split index `idx` where `nums[idx] >= q`. Then the cost is `(q * idx - prefix[idx]) + ((prefix[n] - prefix[idx]) - q * (n - idx))`.",
        ],
        "explanations": [
            "For query 1: |3-1| + |1-1| + |6-1| + |8-1| = 14. For query 5: |3-5| + |1-5| + |6-5| + |8-5| = 10.",
            "For query 10: |2-10| + |9-10| + |6-10| + |3-10| = 8 + 1 + 4 + 7 = 20.",
            "With nums = [5], distances to 5, 1, and 9 are 0, 4, and 4 respectively.",
        ],
        "time": "O((n + q) log n)",
        "space": "O(n)",
        "method": "minOperations",
        "params": [("nums", "int[]"), ("queries", "int[]")],
        "ret": "List<Long>",
        "py": """        arr = sorted(nums)
        n = len(arr)
        pref = [0] * (n + 1)
        for i, v in enumerate(arr):
            pref[i + 1] = pref[i] + v
        total = pref[n]
        ans = []
        for q in queries:
            idx = bisect.bisect_left(arr, q)
            left_cost = q * idx - pref[idx]
            right_cost = (total - pref[idx]) - q * (n - idx)
            ans.append(left_cost + right_cost)
        return ans""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + arr[i];
        }
        long total = pref[n];
        List<Long> ans = new ArrayList<>(queries.length);
        for (int q : queries) {
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (arr[mid] < q) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            long leftCost = (long) q * lo - pref[lo];
            long rightCost = (total - pref[lo]) - (long) q * (n - lo);
            ans.add(leftCost + rightCost);
        }
        return ans;""",
        "visible": [
            {"nums": [3, 1, 6, 8], "queries": [1, 5]},
            {"nums": [2, 9, 6, 3], "queries": [10]},
            {"nums": [5], "queries": [5, 1, 9]},
        ],
        "hidden": [
            {"nums": [7, 7, 7, 7], "queries": [7, 1, 15]},
            {"nums": [10, 20, 30], "queries": [1, 10, 20, 30, 100]},
            {"nums": [1000000000, 1000000000, 1, 1], "queries": [1, 500000000, 1000000000]},
            {"nums": [5, 2, 2, 8, 8, 1], "queries": [2, 5, 8]},
            {"nums": [100, 80, 60, 40, 20], "queries": [60, 50, 1]},
            {"nums": [1, 1000000000], "queries": [1, 1000000000, 500000000]},
            {"nums": [4, 4, 4, 4, 4], "queries": [4]},
            {"nums": _rng_ints(1901, 2000, 1, 1000000), "queries": _rng_ints(1902, 1000, 1, 1000000)},
            {"nums": _rng_ints(1903, 2500, 1, 1000000000), "queries": _rng_ints(1904, 1500, 1, 1000000000)},
        ],
    },
    {
        "slug": "20-minimum-average-difference",
        "title": "Minimum Average Difference",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given a 0-indexed non-negative integer array `nums` of length `n`. The average difference of index `i` is the absolute difference between the floor-averaged first `i + 1` elements `floor(sum(nums[0..i]) / (i + 1))` and the floor-averaged remaining `n - i - 1` elements `floor(sum(nums[i+1..n-1]) / (n - i - 1))`. If there are no elements to the right (`i == n - 1`), the right average is defined as `0`. Return the smallest index `i` with the minimum average difference.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Compute the total sum first using 64-bit integers (`long`), then maintain a running prefix sum `left` as you iterate `i` from `0` to `n - 1`.",
            "Handle `i == n - 1` carefully by setting the right average to `0`, and only update the best index on strict `<` to break ties toward the smallest index.",
        ],
        "explanations": [
            "At i = 3, floor((2+5+3+9)/4) = 4 and floor((5+3)/2) = 4, giving average difference |4 - 4| = 0.",
            "With a single element 0, the only valid index is 0 with difference |0 - 0| = 0.",
            "Differences for i = 0, 1, 2 are |4 - 1| = 3, |3 - 0| = 3, and |2 - 0| = 2, so index 2 is optimal.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumAverageDifference",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        total = sum(nums)
        left = 0
        best_diff = 10**30
        best_idx = 0
        for i, x in enumerate(nums):
            left += x
            left_avg = left // (i + 1)
            right_cnt = n - i - 1
            right_avg = (total - left) // right_cnt if right_cnt > 0 else 0
            diff = abs(left_avg - right_avg)
            if diff < best_diff:
                best_diff = diff
                best_idx = i
        return best_idx""",
        "java": """        int n = nums.length;
        long total = 0;
        for (int x : nums) {
            total += x;
        }
        long left = 0;
        long bestDiff = Long.MAX_VALUE;
        int bestIdx = 0;
        for (int i = 0; i < n; i++) {
            left += nums[i];
            long leftAvg = left / (i + 1);
            int rightCnt = n - i - 1;
            long rightAvg = rightCnt > 0 ? (total - left) / rightCnt : 0;
            long diff = Math.abs(leftAvg - rightAvg);
            if (diff < bestDiff) {
                bestDiff = diff;
                bestIdx = i;
            }
        }
        return bestIdx;""",
        "visible": [
            {"nums": [2, 5, 3, 9, 5, 3]},
            {"nums": [0]},
            {"nums": [4, 2, 0]},
        ],
        "hidden": [
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 1, 1, 1]},
            {"nums": [1000000000, 1000000000, 1000000000, 0]},
            {"nums": [0, 1000000000, 1000000000, 1000000000]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [10, 0, 0, 0, 10]},
            {"nums": _rng_ints(2001, 2000, 0, 100000)},
            {"nums": _rng_ints(2002, 3000, 0, 1000000000)},
        ],
    },
    {
        "slug": "21-minimum-penalty-for-a-shop",
        "title": "Minimum Penalty for a Shop",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Salesforce"],
        "desc": "You are given the customer visit log of a shop represented by a 0-indexed string `customers` of length `n` consisting only of characters `'Y'` and `'N'`, where `'Y'` means customers arrive at hour `i` and `'N'` means no customers arrive. If the shop closes at hour `j` (`0 <= j <= n`), it incurs a penalty of `1` for every open hour `i < j` with `'N'` and `1` for every closed hour `i >= j` with `'Y'`. Return the earliest closing hour `j` that achieves the minimum penalty.",
        "cons": [
            "1 <= customers.length <= 10^5",
            "customers[i] is either 'Y' or 'N'.",
        ],
        "hints": [
            "Moving the closing time from `j` to `j + 1` decreases the penalty by `1` if `customers[j] == 'Y'` and increases it by `1` if `customers[j] == 'N'`.",
            "Track the relative change in penalty in a single pass from left to right and update the answer only when you find a strictly smaller penalty.",
        ],
        "explanations": [
            "Closing at hour 2 incurs penalty 1 (only the 'Y' at index 3); hour 4 also has penalty 1, so the earliest is 2.",
            "No customers ever arrive, so closing immediately at hour 0 yields penalty 0.",
            "Customers arrive every hour, so staying open through all 4 hours and closing at hour 4 yields penalty 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "bestClosingTime",
        "params": [("customers", "String")],
        "ret": "int",
        "py": """        score = 0
        best_score = 0
        best_hour = 0
        for i, ch in enumerate(customers):
            score += -1 if ch == "Y" else 1
            if score < best_score:
                best_score = score
                best_hour = i + 1
        return best_hour""",
        "java": """        int score = 0;
        int bestScore = 0;
        int bestHour = 0;
        for (int i = 0; i < customers.length(); i++) {
            score += customers.charAt(i) == 'Y' ? -1 : 1;
            if (score < bestScore) {
                bestScore = score;
                bestHour = i + 1;
            }
        }
        return bestHour;""",
        "visible": [
            {"customers": "YYNY"},
            {"customers": "NNNNN"},
            {"customers": "YYYY"},
        ],
        "hidden": [
            {"customers": "Y"},
            {"customers": "N"},
            {"customers": "NYNYNY"},
            {"customers": "YNYNYN"},
            {"customers": "NNNYYY"},
            {"customers": "YYYNNN"},
            {"customers": "YNYYNNYYN"},
            {"customers": _rng_str(2101, 3000, "YN")},
            {"customers": _rng_str(2102, 5000, "YYN")},
        ],
    },
    {
        "slug": "22-plates-between-candles",
        "title": "Plates Between Candles",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "There is a long table with a line of plates and candles given as a 0-indexed string `s` consisting only of `'*'` (a plate) and `'|'` (a candle). You are also given a 0-indexed 2D integer array `queries` where `queries[i] = [left, right]` represents the substring `s[left..right]` inclusive. A plate is considered between candles if there is at least one candle to its left and at least one candle to its right within that substring. Return an integer array where entry `i` is the number of plates between candles for `queries[i]`.",
        "cons": [
            "3 <= s.length <= 10^5",
            "s[i] is either '*' or '|'.",
            "1 <= queries.length <= 10^5",
            "0 <= queries[i][0] <= queries[i][1] < s.length",
        ],
        "hints": [
            "Within a query `[left, right]`, all counted plates lie between the first candle at or after `left` (`nextCandle[left]`) and the last candle at or before `right` (`prevCandle[right]`).",
            "Precompute `nextCandle`, `prevCandle`, and a prefix sum of plate counts so each query is answered in O(1) time.",
        ],
        "explanations": [
            "For [2, 5] ('|**|'), there are 2 plates between candles. For [5, 9] ('|***|'), there are 3 plates between candles.",
            "In [1, 17] the outermost candles are at indices 3 and 15 with 9 plates between them; the remaining queries contain fewer than two candles.",
            "There are no candles in '*****', so every query returns 0.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "platesBetweenCandles",
        "params": [("s", "String"), ("queries", "int[][]")],
        "ret": "int[]",
        "py": """        n = len(s)
        pref = [0] * (n + 1)
        prev_c = [-1] * n
        last = -1
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i] + (1 if ch == "*" else 0)
            if ch == "|":
                last = i
            prev_c[i] = last
        next_c = [-1] * n
        nxt = -1
        for i in range(n - 1, -1, -1):
            if s[i] == "|":
                nxt = i
            next_c[i] = nxt
        ans = []
        for l, r in queries:
            lc = next_c[l]
            rc = prev_c[r]
            if lc != -1 and rc != -1 and lc < rc:
                ans.append(pref[rc] - pref[lc])
            else:
                ans.append(0)
        return ans""",
        "java": """        int n = s.length();
        int[] pref = new int[n + 1];
        int[] prevC = new int[n];
        int last = -1;
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            pref[i + 1] = pref[i] + (ch == '*' ? 1 : 0);
            if (ch == '|') {
                last = i;
            }
            prevC[i] = last;
        }
        int[] nextC = new int[n];
        int nxt = -1;
        for (int i = n - 1; i >= 0; i--) {
            if (s.charAt(i) == '|') {
                nxt = i;
            }
            nextC[i] = nxt;
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int lc = nextC[queries[i][0]];
            int rc = prevC[queries[i][1]];
            if (lc != -1 && rc != -1 && lc < rc) {
                ans[i] = pref[rc] - pref[lc];
            }
        }
        return ans;""",
        "visible": [
            {"s": "**|**|***|", "queries": [[2, 5], [5, 9]]},
            {"s": "***|**|*****|**||**|*", "queries": [[1, 17], [4, 5], [14, 17], [5, 11], [15, 16]]},
            {"s": "*****", "queries": [[0, 4], [1, 3]]},
        ],
        "hidden": [
            {"s": "|||||", "queries": [[0, 4], [1, 3], [2, 2]]},
            {"s": "***|***", "queries": [[0, 6], [3, 3], [0, 3], [3, 6]]},
            {"s": "||*||", "queries": [[0, 4], [1, 3], [0, 1], [3, 4]]},
            {"s": "|*****|", "queries": [[0, 6], [1, 6], [0, 5], [1, 5]]},
            {"s": "|*|*|*|", "queries": [[0, 6], [1, 5], [2, 4], [0, 2]]},
            {"s": "**|***|**|*|**", "queries": [[0, 13], [2, 9], [3, 8], [6, 11]]},
            {"s": "*|*", "queries": [[0, 2], [0, 1], [1, 2]]},
            {"s": _rng_str(2201, 3000, "***|"), "queries": _rng_queries(2202, 3000, 1500)},
            {"s": _rng_str(2203, 5000, "****|"), "queries": _rng_queries(2204, 5000, 2000)},
        ],
    },
    {
        "slug": "23-vowels-in-ranges-queries",
        "title": "Count Vowel Strings in Ranges",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Bloomberg", "Adobe"],
        "desc": "You are given a 0-indexed array of lowercase strings `words` and a 2D array of integers `queries`, where `queries[i] = [l, r]`. For each query, count how many strings `words[j]` with `l <= j <= r` both start and end with a vowel (`'a'`, `'e'`, `'i'`, `'o'`, or `'u'`). Return an integer array containing the answer to each query.",
        "cons": [
            "1 <= words.length <= 10^5",
            "1 <= words[i].length <= 40",
            "words[i] consists only of lowercase English letters.",
            "1 <= queries.length <= 10^5",
            "0 <= queries[i][0] <= queries[i][1] < words.length",
        ],
        "hints": [
            "Map each word to `1` if its first and last characters are both vowels, and `0` otherwise.",
            "Build a prefix sum array over these `0`/`1` indicators so each query `[l, r]` is answered in O(1) via `pref[r + 1] - pref[l]`.",
        ],
        "explanations": [
            "Vowel strings are 'aba' (0), 'ece' (2), 'aa' (3), and 'e' (4). Ranges [0, 2], [1, 4], and [1, 1] contain 2, 3, and 0 of them.",
            "All three words are single vowels, so ranges [0, 2], [0, 1], and [2, 2] have counts 3, 2, and 1.",
            "None of 'bc', 'ab', or 'ba' both starts and ends with a vowel, so all queries return 0.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "vowelStrings",
        "params": [("words", "String[]"), ("queries", "int[][]")],
        "ret": "int[]",
        "py": """        vowels = set("aeiou")
        pref = [0] * (len(words) + 1)
        for i, w in enumerate(words):
            pref[i + 1] = pref[i] + (1 if w[0] in vowels and w[-1] in vowels else 0)
        return [pref[r + 1] - pref[l] for l, r in queries]""",
        "java": """        int n = words.length;
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) {
            String w = words[i];
            char a = w.charAt(0);
            char b = w.charAt(w.length() - 1);
            boolean ok = (a == 'a' || a == 'e' || a == 'i' || a == 'o' || a == 'u')
                    && (b == 'a' || b == 'e' || b == 'i' || b == 'o' || b == 'u');
            pref[i + 1] = pref[i] + (ok ? 1 : 0);
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1] + 1] - pref[queries[i][0]];
        }
        return ans;""",
        "visible": [
            {"words": ["aba", "bcb", "ece", "aa", "e"], "queries": [[0, 2], [1, 4], [1, 1]]},
            {"words": ["a", "e", "i"], "queries": [[0, 2], [0, 1], [2, 2]]},
            {"words": ["bc", "ab", "ba"], "queries": [[0, 2], [0, 0]]},
        ],
        "hidden": [
            {"words": ["u"], "queries": [[0, 0]]},
            {"words": ["z"], "queries": [[0, 0]]},
            {"words": ["apple", "orange", "banana", "igloo", "umbrella"], "queries": [[0, 4], [1, 3], [2, 2]]},
            {"words": ["a", "b", "e", "c", "i", "d", "o", "f", "u"], "queries": [[0, 8], [1, 7], [0, 0], [8, 8]]},
            {"words": ["ab", "ba", "ae", "ea", "zz"], "queries": [[0, 4], [0, 1], [2, 3], [3, 4]]},
            {"words": ["ooo", "iii", "uuu"], "queries": [[0, 2], [0, 2], [1, 2]]},
            {"words": ["cat", "dog", "owl", "emu", "ant", "ape"], "queries": [[0, 5], [2, 5], [3, 5]]},
            {"words": _rng_words(2301, 1500), "queries": _rng_queries(2302, 1500, 1500)},
            {"words": _rng_words(2303, 2500), "queries": _rng_queries(2304, 2500, 2000)},
        ],
    },
    {
        "slug": "24-special-array-ii",
        "title": "Special Array II",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "An array is considered special if every pair of adjacent elements has different parity (one is even and the other is odd). You are given an integer array `nums` and a 2D integer array `queries`, where `queries[i] = [from, to]`. For each query, determine whether the contiguous subarray `nums[from..to]` is special. Return a boolean array `answer` of the same length as `queries`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
            "1 <= queries.length <= 10^5",
            "0 <= queries[i][0] <= queries[i][1] < nums.length",
        ],
        "hints": [
            "Mark each adjacent transition `(i, i + 1)` with `1` if `nums[i]` and `nums[i + 1]` share the same parity (a violation), and `0` otherwise.",
            "Build a prefix sum of violation counts. A subarray `[from, to]` is special if and only if there are zero violations between `from` and `to` (`pref[to] - pref[from] == 0`).",
        ],
        "explanations": [
            "The subarray [3, 4, 1, 2, 6] has adjacent even numbers 2 and 6, so it is not special (false).",
            "Subarray [4, 3, 1] has adjacent odds 3 and 1 (false), whereas [1, 6] alternates parity (true).",
            "A single-element subarray [7] has no adjacent pairs, so it is trivially special (true).",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "isArraySpecial",
        "params": [("nums", "int[]"), ("queries", "int[][]")],
        "ret": "boolean[]",
        "py": """        n = len(nums)
        pref = [0] * n
        for i in range(n - 1):
            pref[i + 1] = pref[i] + (1 if (nums[i] & 1) == (nums[i + 1] & 1) else 0)
        return [pref[r] == pref[l] for l, r in queries]""",
        "java": """        int n = nums.length;
        int[] pref = new int[n];
        for (int i = 0; i < n - 1; i++) {
            pref[i + 1] = pref[i] + (((nums[i] & 1) == (nums[i + 1] & 1)) ? 1 : 0);
        }
        boolean[] ans = new boolean[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1]] == pref[queries[i][0]];
        }
        return ans;""",
        "visible": [
            {"nums": [3, 4, 1, 2, 6], "queries": [[0, 4]]},
            {"nums": [4, 3, 1, 6], "queries": [[0, 2], [2, 3]]},
            {"nums": [7], "queries": [[0, 0]]},
        ],
        "hidden": [
            {"nums": [2, 4, 6, 8], "queries": [[0, 0], [0, 1], [1, 3], [3, 3]]},
            {"nums": [1, 3, 5, 7], "queries": [[0, 3], [1, 2], [2, 2]]},
            {"nums": [1, 2, 3, 4, 5, 6], "queries": [[0, 5], [1, 4], [2, 3]]},
            {"nums": [1, 2, 3, 3, 4, 5], "queries": [[0, 2], [3, 5], [2, 3], [0, 5]]},
            {"nums": [10, 11], "queries": [[0, 1], [0, 0], [1, 1]]},
            {"nums": [10, 12], "queries": [[0, 1], [0, 0], [1, 1]]},
            {"nums": [2, 1, 4, 3, 5, 6, 7, 8, 8, 9], "queries": [[0, 3], [3, 4], [4, 7], [7, 8], [8, 9]]},
            {"nums": _rng_special_arr(2401, 2000), "queries": _rng_queries(2402, 2000, 1500)},
            {"nums": _rng_special_arr(2403, 3000), "queries": _rng_queries(2404, 3000, 2000)},
        ],
    },
    {
        "slug": "25-batch-1d-range-sum-queries",
        "title": "Batch 1D Range Sum Queries",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "You are given an integer array `nums` of length `n` and a 2D integer array `queries` of length `q`, where each query `queries[i] = [l, r]` asks for the inclusive subarray sum `nums[l] + nums[l + 1] + ... + nums[r]`. Return a 64-bit integer array containing the sum for each query in `O(n + q)` time.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= queries.length <= 10^5",
            "0 <= queries[i][0] <= queries[i][1] < nums.length",
        ],
        "hints": [
            "Build a 1-indexed prefix sum array `pref` of length `n + 1` with `pref[0] = 0` and `pref[i + 1] = pref[i] + nums[i]` using 64-bit integers.",
            "Each inclusive range sum `[l, r]` is then computed in O(1) as `pref[r + 1] - pref[l]`.",
        ],
        "explanations": [
            "Sums of [-2, 0, 3], [3, -5, 2, -1], and the full array are 1, -1, and -3.",
            "The only query [0, 0] covers the single element 5.",
            "Summing three and two copies of 10^9 produces 3000000000 and 2000000000, requiring 64-bit integers.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "rangeSumQueries",
        "params": [("nums", "int[]"), ("queries", "int[][]")],
        "ret": "long[]",
        "py": """        pref = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        return [pref[r + 1] - pref[l] for l, r in queries]""",
        "java": """        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        long[] ans = new long[queries.length];
        for (int i = 0; i < queries.length; i++) {
            ans[i] = pref[queries[i][1] + 1] - pref[queries[i][0]];
        }
        return ans;""",
        "visible": [
            {"nums": [-2, 0, 3, -5, 2, -1], "queries": [[0, 2], [2, 5], [0, 5]]},
            {"nums": [5], "queries": [[0, 0]]},
            {"nums": [1000000000, 1000000000, 1000000000], "queries": [[0, 2], [1, 2]]},
        ],
        "hidden": [
            {"nums": [-1000000000, -1000000000, -1000000000], "queries": [[0, 2], [0, 1], [2, 2]]},
            {"nums": [0, 0, 0, 0, 0], "queries": [[0, 4], [1, 3], [2, 2]]},
            {"nums": [1, -1, 1, -1, 1, -1], "queries": [[0, 5], [0, 4], [1, 4], [2, 5]]},
            {"nums": [10, 20, 30, 40], "queries": [[0, 0], [1, 1], [2, 2], [3, 3]]},
            {"nums": [7, -3, 4, -8, 2], "queries": [[0, 4], [0, 4], [1, 3]]},
            {"nums": [-5, -10, -15], "queries": [[0, 2], [1, 2], [0, 1]]},
            {"nums": [100, -100, 200, -200, 300], "queries": [[0, 1], [0, 3], [0, 4], [2, 4]]},
            {"nums": _rng_ints(2501, 2000, -1000000, 1000000), "queries": _rng_queries(2502, 2000, 1500)},
            {"nums": _rng_ints(2503, 3000, -1000000000, 1000000000), "queries": _rng_queries(2504, 3000, 2000)},
        ],
    },
    {
        "slug": "26-count-prefix-equals-suffix-splits",
        "title": "Count Balanced Prefix-Suffix Splits",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs", "Oracle"],
        "desc": "Given an integer array `nums` of length `n`, count the number of split indices `i` (`0 <= i < n - 1`) such that the prefix sum `nums[0] + ... + nums[i]` is strictly equal to the suffix sum `nums[i + 1] + ... + nums[n - 1]`. Both parts must be non-empty.",
        "cons": [
            "2 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Compute the total sum `total` in 64-bit arithmetic; if `total` is odd, no balanced split can exist.",
            "Otherwise, iterate `i` from `0` to `n - 2` maintaining the running prefix sum `left` and count every position where `2 * left == total`.",
        ],
        "explanations": [
            "Only i = 1 splits [1, 2, 3] into [1, 2] (sum 3) and [3] (sum 3), so the count is 1.",
            "Every split i = 0, 1, 2 divides [0, 0, 0, 0] into two zero-sum parts, giving 3.",
            "The total sum is 7 (odd), so no split can make prefix and suffix sums equal.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countBalancedSplits",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        total = sum(nums)
        if total % 2 != 0:
            return 0
        target = total // 2
        left = 0
        ans = 0
        for i in range(len(nums) - 1):
            left += nums[i]
            if left == target:
                ans += 1
        return ans""",
        "java": """        long total = 0;
        for (int x : nums) {
            total += x;
        }
        if ((total & 1L) != 0) {
            return 0;
        }
        long target = total / 2;
        long left = 0;
        int ans = 0;
        for (int i = 0; i < nums.length - 1; i++) {
            left += nums[i];
            if (left == target) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 3]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 2, 4]},
        ],
        "hidden": [
            {"nums": [5, 5]},
            {"nums": [-5, -5]},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000, 1000000000, 1000000000]},
            {"nums": [1, -1, 1, -1, 1, -1]},
            {"nums": [3, -3, 0, 0]},
            {"nums": [10, 20, -10, -20]},
            {"nums": [2, 0, 0, 2]},
            {"nums": _rng_ints(2601, 2000, -5, 5)},
            {"nums": _rng_ints(2602, 3000, -10, 10)},
        ],
    },
    {
        "slug": "27-ways-to-make-a-fair-array",
        "title": "Ways to Make a Fair Array",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "You are given an integer array `nums`. You can choose exactly one index `i` (`0 <= i < nums.length`) and remove the element `nums[i]`, shifting all subsequent elements one position to the left. An array is called fair if the sum of elements at even indices equals the sum of elements at odd indices. Return the number of indices `i` you could choose so that after removing `nums[i]`, the remaining array is fair.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Removing index `i` leaves elements before `i` at their original parity, while every element after `i` flips between even and odd index parity.",
            "Maintain prefix sums (`leftEven`, `leftOdd`) and suffix sums (`rightEven`, `rightOdd`) so you can test `leftEven + rightOdd == leftOdd + rightEven` in O(1) per index.",
        ],
        "explanations": [
            "Removing index 1 gives [2, 6, 4], where even-indexed sum 2 + 4 equals odd-indexed sum 6; no other removal works.",
            "Removing any of the three elements leaves [1, 1], which has equal even and odd sums (1 == 1), giving 3.",
            "Removing index 0, 1, or 2 yields [2, 3], [1, 3], or [1, 2], none of which is fair.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "waysToMakeFair",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        right_even = 0
        right_odd = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                right_even += x
            else:
                right_odd += x
        left_even = 0
        left_odd = 0
        ans = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                right_even -= x
            else:
                right_odd -= x
            if left_even + right_odd == left_odd + right_even:
                ans += 1
            if i % 2 == 0:
                left_even += x
            else:
                left_odd += x
        return ans""",
        "java": """        long rightEven = 0, rightOdd = 0;
        for (int i = 0; i < nums.length; i++) {
            if ((i & 1) == 0) {
                rightEven += nums[i];
            } else {
                rightOdd += nums[i];
            }
        }
        long leftEven = 0, leftOdd = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            if ((i & 1) == 0) {
                rightEven -= nums[i];
            } else {
                rightOdd -= nums[i];
            }
            if (leftEven + rightOdd == leftOdd + rightEven) {
                ans++;
            }
            if ((i & 1) == 0) {
                leftEven += nums[i];
            } else {
                leftOdd += nums[i];
            }
        }
        return ans;""",
        "visible": [
            {"nums": [2, 1, 6, 4]},
            {"nums": [1, 1, 1]},
            {"nums": [1, 2, 3]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [4, 4]},
            {"nums": [1, 1, 1, 1]},
            {"nums": [6, 1, 7, 4, 1]},
            {"nums": [10000, 10000, 10000]},
            {"nums": [1, 2, 1, 2, 1]},
            {"nums": [3, 5, 2, 6, 1, 4]},
            {"nums": _rng_ints(2701, 2000, 1, 10)},
            {"nums": _rng_ints(2702, 3000, 1, 10000)},
        ],
    },
    {
        "slug": "28-sum-of-all-odd-length-subarrays",
        "title": "Sum of All Odd Length Subarrays",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Apple", "Adobe"],
        "desc": "Given an array of positive integers `arr`, return the sum of all possible odd-length contiguous subarrays of `arr`. A subarray is a contiguous subsequence of the array.",
        "cons": [
            "1 <= arr.length <= 100",
            "1 <= arr[i] <= 1000",
        ],
        "hints": [
            "Instead of enumerating every odd-length subarray, count how many odd-length subarrays include index `i`.",
            "Index `i` appears in `(i + 1) * (n - i)` total subarrays, and exactly `((i + 1) * (n - i) + 1) // 2` of them have odd length.",
        ],
        "explanations": [
            "Subarrays of lengths 1, 3, and 5 sum to 15 + 28 + 15 = 58.",
            "Only length-1 subarrays [1] and [2] have odd length, summing to 3.",
            "Odd-length subarrays are [10], [11], [12], and [10, 11, 12], whose total sum is 66.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "sumOddLengthSubarrays",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        n = len(arr)
        total = 0
        for i, x in enumerate(arr):
            count = ((i + 1) * (n - i) + 1) // 2
            total += x * count
        return total""",
        "java": """        int n = arr.length;
        int total = 0;
        for (int i = 0; i < n; i++) {
            int count = ((i + 1) * (n - i) + 1) / 2;
            total += arr[i] * count;
        }
        return total;""",
        "visible": [
            {"arr": [1, 4, 2, 5, 3]},
            {"arr": [1, 2]},
            {"arr": [10, 11, 12]},
        ],
        "hidden": [
            {"arr": [7]},
            {"arr": [1, 1, 1, 1]},
            {"arr": [1000, 1000, 1000]},
            {"arr": [1, 2, 3, 4]},
            {"arr": [5, 4, 3, 2, 1]},
            {"arr": [1000] * 10},
            {"arr": [1, 1000, 1, 1000, 1]},
            {"arr": _rng_ints(2801, 50, 1, 1000)},
            {"arr": _rng_ints(2802, 100, 1, 1000)},
        ],
    },
    {
        "slug": "29-minimum-amount-of-time-to-collect-garbage",
        "title": "Minimum Amount of Time to Collect Garbage",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "desc": "You are given a 0-indexed array of strings `garbage` where `garbage[i]` represents the assortment of garbage at house `i` consisting only of `'M'` (metal), `'P'` (paper), and `'G'` (glass). Picking up one unit of any garbage takes `1` minute. You are also given an integer array `travel` of length `garbage.length - 1` where `travel[i]` is the minutes needed to drive from house `i` to house `i + 1`. Three dedicated trucks (`'M'`, `'P'`, `'G'`) start at house `0` and operate one at a time, visiting only up to the last house containing their garbage type. Return the minimum total minutes needed to collect all garbage.",
        "cons": [
            "2 <= garbage.length <= 10^5",
            "garbage[i] consists only of 'M', 'P', and 'G'.",
            "1 <= garbage[i].length <= 10",
            "travel.length == garbage.length - 1",
            "1 <= travel[i] <= 100",
        ],
        "hints": [
            "Every character across all strings in `garbage` must be picked up once, contributing `sum(len(g))` pickup minutes.",
            "Each truck only needs to drive up to the last house containing its garbage type; use prefix sums of `travel` to look up each truck's travel time in O(1).",
        ],
        "explanations": [
            "Pickup takes 6 minutes. Glass goes to house 3 (travel 2+4+3=9), Paper to house 2 (2+4=6), and Metal stays at house 0 (0), totaling 21.",
            "Pickup takes 8 minutes. Metal goes to house 1 (3), while Paper and Glass both go to house 2 (13 each), totaling 8 + 3 + 13 + 13 = 37.",
            "Only Metal garbage exists up to house 1: 2 minutes pickup + 5 minutes travel = 7.",
        ],
        "time": "O(n + L)",
        "space": "O(1)",
        "method": "garbageCollection",
        "params": [("garbage", "String[]"), ("travel", "int[]")],
        "ret": "int",
        "py": """        last_m = last_p = last_g = 0
        pickup = 0
        for i, g in enumerate(garbage):
            pickup += len(g)
            if "M" in g:
                last_m = i
            if "P" in g:
                last_p = i
            if "G" in g:
                last_g = i
        total = pickup
        pref = 0
        for i, t in enumerate(travel, 1):
            pref += t
            if i == last_m:
                total += pref
            if i == last_p:
                total += pref
            if i == last_g:
                total += pref
        return total""",
        "java": """        int lastM = 0, lastP = 0, lastG = 0;
        int pickup = 0;
        for (int i = 0; i < garbage.length; i++) {
            String g = garbage[i];
            pickup += g.length();
            for (int j = 0; j < g.length(); j++) {
                char c = g.charAt(j);
                if (c == 'M') lastM = i;
                else if (c == 'P') lastP = i;
                else lastG = i;
            }
        }
        int total = pickup;
        int pref = 0;
        for (int i = 1; i <= travel.length; i++) {
            pref += travel[i - 1];
            if (i == lastM) total += pref;
            if (i == lastP) total += pref;
            if (i == lastG) total += pref;
        }
        return total;""",
        "visible": [
            {"garbage": ["G", "P", "GP", "GG"], "travel": [2, 4, 3]},
            {"garbage": ["MMM", "PGM", "GP"], "travel": [3, 10]},
            {"garbage": ["M", "M"], "travel": [5]},
        ],
        "hidden": [
            {"garbage": ["MPG", "M"], "travel": [10]},
            {"garbage": ["P", "P", "P", "P"], "travel": [1, 2, 3]},
            {"garbage": ["M", "P", "G"], "travel": [100, 100]},
            {"garbage": ["G", "G", "MPG"], "travel": [50, 50]},
            {"garbage": ["MMMMMMMMMM", "PPPPPPPPPP", "GGGGGGGGGG"], "travel": [7, 8]},
            {"garbage": ["GP", "M", "P", "M", "G"], "travel": [4, 1, 9, 2]},
            {"garbage": ["P", "G"], "travel": [1]},
            {"garbage": _rng_garbage(2901, 1500), "travel": _rng_ints(2902, 1499, 1, 100)},
            {"garbage": _rng_garbage(2903, 2500), "travel": _rng_ints(2904, 2499, 1, 100)},
        ],
    },
    {
        "slug": "30-find-the-score-of-all-prefixes-of-an-array",
        "title": "Find the Score of All Prefixes of an Array",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Bloomberg", "Microsoft"],
        "desc": "We define the conversion array `conver` of an integer array `nums` as `conver[i] = nums[i] + max(nums[0..i])`, where `max(nums[0..i])` is the maximum value among the first `i + 1` elements. The score of the prefix `nums[0..i]` is the sum of all elements in `conver[0..i]`. Return a 64-bit integer array `ans` of length `n` where `ans[i]` is the score of the prefix `nums[0..i]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Track the running maximum `maxSoFar` and the running prefix score `running` in a single pass.",
            "At each index `i`, update `maxSoFar = max(maxSoFar, nums[i])`, add `nums[i] + maxSoFar` to `running`, and store `running` in `ans[i]` using 64-bit integers.",
        ],
        "explanations": [
            "Conversion array is [4, 6, 14, 12, 20], whose prefix sums are [4, 10, 24, 36, 56].",
            "Conversion array is [2, 2, 4, 8, 16, 32], yielding prefix scores [2, 4, 8, 16, 32, 64].",
            "With a single element [5], conver[0] = 5 + 5 = 10, so the answer is [10].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "findPrefixScore",
        "params": [("nums", "int[]")],
        "ret": "long[]",
        "py": """        n = len(nums)
        ans = [0] * n
        mx = 0
        running = 0
        for i, x in enumerate(nums):
            if x > mx:
                mx = x
            running += x + mx
            ans[i] = running
        return ans""",
        "java": """        int n = nums.length;
        long[] ans = new long[n];
        long mx = 0;
        long running = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] > mx) {
                mx = nums[i];
            }
            running += nums[i] + mx;
            ans[i] = running;
        }
        return ans;""",
        "visible": [
            {"nums": [2, 3, 7, 5, 10]},
            {"nums": [1, 1, 2, 4, 8, 16]},
            {"nums": [5]},
        ],
        "hidden": [
            {"nums": [10, 8, 6, 4, 2]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [1000000000, 1000000000, 1000000000]},
            {"nums": [100, 1, 1, 1, 1]},
            {"nums": [1, 1, 1, 1, 100]},
            {"nums": [3, 9, 2, 12, 1, 15]},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
            {"nums": _rng_ints(3001, 2000, 1, 1000000)},
            {"nums": _rng_ints(3002, 3000, 1, 1000000000)},
        ],
    },
    {
        "slug": "31-minimum-number-of-operations-to-move-all-balls-to-each-box",
        "title": "Minimum Number of Operations to Move All Balls to Each Box",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You have `n` boxes represented by a binary string `boxes` of length `n`, where `boxes[i] == '0'` means box `i` is empty and `boxes[i] == '1'` means box `i` contains one ball. In one operation, you can move one ball to an adjacent box. Return an integer array `answer` of length `n` where `answer[i]` is the minimum number of operations needed to move all balls to box `i` (i.e., `sum |i - j|` over all `j` with `boxes[j] == '1'`). Solve this in `O(n)` time.",
        "cons": [
            "1 <= boxes.length <= 10^4",
            "boxes[i] is either '0' or '1'.",
        ],
        "hints": [
            "Split the total distance to box `i` into balls coming from the left and balls coming from the right.",
            "In a left-to-right pass, track how many balls have been seen (`balls`) and the cumulative moves (`ops`) to bring them to the current index; advancing one step adds `balls` to `ops`. Repeat from right to left.",
        ],
        "explanations": [
            "For '110': moving to box 0 takes 1, to box 1 takes 1, and to box 2 takes 2 + 1 = 3.",
            "Balls are at indices 2, 4, and 5; distances to each box are [11, 8, 5, 4, 3, 4].",
            "There are no balls in '0', so 0 operations are needed.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minOperations",
        "params": [("boxes", "String")],
        "ret": "int[]",
        "py": """        n = len(boxes)
        ans = [0] * n
        balls = 0
        ops = 0
        for i in range(n):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls
        balls = 0
        ops = 0
        for i in range(n - 1, -1, -1):
            ans[i] += ops
            if boxes[i] == "1":
                balls += 1
            ops += balls
        return ans""",
        "java": """        int n = boxes.length();
        int[] ans = new int[n];
        int balls = 0, ops = 0;
        for (int i = 0; i < n; i++) {
            ans[i] += ops;
            if (boxes.charAt(i) == '1') {
                balls++;
            }
            ops += balls;
        }
        balls = 0;
        ops = 0;
        for (int i = n - 1; i >= 0; i--) {
            ans[i] += ops;
            if (boxes.charAt(i) == '1') {
                balls++;
            }
            ops += balls;
        }
        return ans;""",
        "visible": [
            {"boxes": "110"},
            {"boxes": "001011"},
            {"boxes": "0"},
        ],
        "hidden": [
            {"boxes": "1"},
            {"boxes": "00000"},
            {"boxes": "11111"},
            {"boxes": "1000001"},
            {"boxes": "0001000"},
            {"boxes": "1010101"},
            {"boxes": "1100011"},
            {"boxes": _rng_str(3101, 2000, "01")},
            {"boxes": _rng_str(3102, 4000, "001")},
        ],
    },
    {
        "slug": "32-longest-subsequence-with-limited-sum",
        "title": "Longest Subsequence With Limited Sum",
        "difficulty": "Easy",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Apple", "Bloomberg"],
        "desc": "You are given a positive integer array `nums` of length `n` and an integer array `queries` of length `m`. Return an integer array `answer` of length `m` where `answer[i]` is the maximum size of a subsequence of `nums` whose sum of elements is less than or equal to `queries[i]`. A subsequence is formed by deleting some or no elements without changing the relative order of the remaining elements.",
        "cons": [
            "1 <= nums.length, queries.length <= 10^4",
            "1 <= nums[i] <= 10^6",
            "1 <= queries[i] <= 10^9",
        ],
        "hints": [
            "To maximize the number of elements chosen without exceeding a sum limit, greedily pick the smallest elements first.",
            "Sort `nums`, build its prefix sum array, and use binary search (`upper_bound`) to find how many smallest elements sum to at most `queries[i]`.",
        ],
        "explanations": [
            "Sorted nums is [1, 2, 4, 5] with prefix sums [1, 3, 7, 12], so queries [3, 10, 21] allow lengths [2, 3, 4].",
            "The smallest element is 2 > 1, so no non-empty subsequence has sum <= 1, giving [0].",
            "Sorted prefix sums are [1, 2, 3], allowing lengths [1, 2, 3, 3] for queries [1, 2, 3, 4].",
        ],
        "time": "O((n + m) log n)",
        "space": "O(n)",
        "method": "answerQueries",
        "params": [("nums", "int[]"), ("queries", "int[]")],
        "ret": "int[]",
        "py": """        arr = sorted(nums)
        pref = []
        s = 0
        for x in arr:
            s += x
            pref.append(s)
        return [bisect.bisect_right(pref, q) for q in queries]""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long[] pref = new long[n];
        long s = 0;
        for (int i = 0; i < n; i++) {
            s += arr[i];
            pref[i] = s;
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int lo = 0, hi = n;
            long q = queries[i];
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (pref[mid] <= q) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            ans[i] = lo;
        }
        return ans;""",
        "visible": [
            {"nums": [4, 5, 2, 1], "queries": [3, 10, 21]},
            {"nums": [2, 3, 4, 5], "queries": [1]},
            {"nums": [1, 1, 1], "queries": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"nums": [5], "queries": [4, 5, 6]},
            {"nums": [10, 20, 30], "queries": [10, 30, 60, 59, 61]},
            {"nums": [1000000, 1000000, 1000000], "queries": [999999, 1000000, 2000000, 3000000]},
            {"nums": [3, 3, 3, 3, 3], "queries": [2, 3, 8, 9, 15, 20]},
            {"nums": [9, 7, 5, 3, 1], "queries": [1, 4, 9, 16, 25]},
            {"nums": [100, 1, 100, 1, 100], "queries": [1, 2, 101, 102, 302]},
            {"nums": [1000000] * 2500, "queries": [1000000, 1000000000]},
            {"nums": _rng_ints(3201, 1500, 1, 1000), "queries": _rng_ints(3202, 1500, 1, 1000000)},
            {"nums": _rng_ints(3203, 2500, 1, 100000), "queries": _rng_ints(3204, 2000, 1, 1000000)},
        ],
    },
    {
        "slug": "33-find-good-days-to-rob-the-bank",
        "title": "Find Good Days to Rob the Bank",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Amazon", "Google", "Meta", "Salesforce"],
        "desc": "You are given a 0-indexed integer array `security`, where `security[i]` is the number of guards on duty on day `i`, and an integer `time`. Day `i` is a good day if there are at least `time` days before and after day `i`, the number of guards is non-increasing for the `time` days before day `i` (`security[i - time] >= ... >= security[i]`), and non-decreasing for the `time` days after day `i` (`security[i] <= ... <= security[i + time]`). Return a list of all good days in ascending order.",
        "cons": [
            "1 <= security.length <= 10^5",
            "0 <= security[i], time <= 10^5",
        ],
        "hints": [
            "Precompute `nonInc[i]`: the number of consecutive days immediately before `i` where `security` stayed non-increasing.",
            "Precompute `nonDec[i]`: the number of consecutive days immediately after `i` where `security` stayed non-decreasing. Day `i` is good iff both counts are `>= time`.",
        ],
        "explanations": [
            "Day 2 has [5, 3, 3] before and [3, 3, 5] after; day 3 has [3, 3, 3] before and [3, 5, 6] after, so [2, 3] are good.",
            "When time is 0, every day satisfies the condition vacuously, returning [0, 1, 2, 3, 4].",
            "Strictly increasing security values never have 2 non-increasing days before any index, so the result is [].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "goodDaysToRobBank",
        "params": [("security", "int[]"), ("time", "int")],
        "ret": "List<Integer>",
        "py": """        n = len(security)
        if time == 0:
            return list(range(n))
        if 2 * time >= n:
            return []
        non_inc = [0] * n
        for i in range(1, n):
            if security[i] <= security[i - 1]:
                non_inc[i] = non_inc[i - 1] + 1
        non_dec = [0] * n
        for i in range(n - 2, -1, -1):
            if security[i] <= security[i + 1]:
                non_dec[i] = non_dec[i + 1] + 1
        return [i for i in range(time, n - time) if non_inc[i] >= time and non_dec[i] >= time]""",
        "java": """        int n = security.length;
        List<Integer> ans = new ArrayList<>();
        if (time == 0) {
            for (int i = 0; i < n; i++) ans.add(i);
            return ans;
        }
        if (2 * time >= n) {
            return ans;
        }
        int[] nonInc = new int[n];
        for (int i = 1; i < n; i++) {
            if (security[i] <= security[i - 1]) {
                nonInc[i] = nonInc[i - 1] + 1;
            }
        }
        int[] nonDec = new int[n];
        for (int i = n - 2; i >= 0; i--) {
            if (security[i] <= security[i + 1]) {
                nonDec[i] = nonDec[i + 1] + 1;
            }
        }
        for (int i = time; i < n - time; i++) {
            if (nonInc[i] >= time && nonDec[i] >= time) {
                ans.add(i);
            }
        }
        return ans;""",
        "visible": [
            {"security": [5, 3, 3, 3, 5, 6, 2], "time": 2},
            {"security": [1, 1, 1, 1, 1], "time": 0},
            {"security": [1, 2, 3, 4, 5, 6], "time": 2},
        ],
        "hidden": [
            {"security": [4], "time": 0},
            {"security": [4], "time": 1},
            {"security": [5, 4, 3, 2, 1], "time": 1},
            {"security": [5, 4, 3, 2, 3, 4, 5], "time": 3},
            {"security": [2, 2, 2, 2, 2, 2], "time": 2},
            {"security": [1, 2, 3], "time": 10},
            {"security": [9, 6, 4, 4, 7, 3, 2, 2, 5, 8], "time": 2},
            {"security": _rng_security(3301, 2000), "time": 4},
            {"security": _rng_security(3302, 3000), "time": 6},
        ],
    },
    {
        "slug": "34-maximum-absolute-sum-of-any-subarray",
        "title": "Maximum Absolute Sum of Any Subarray",
        "difficulty": "Medium",
        "subtopic": "1D Prefix Sum",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "You are given an integer array `nums`. The absolute sum of a contiguous subarray `[nums[l], ..., nums[r]]` is `|nums[l] + nums[l + 1] + ... + nums[r]|`. Return the maximum absolute sum of any (possibly empty) subarray of `nums`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Every subarray sum equals the difference `pref[r] - pref[l]` between two prefix sums (including `pref[0] = 0`).",
            "Therefore, the maximum absolute difference between any two prefix sums is simply `max(pref) - min(pref)`.",
        ],
        "explanations": [
            "The subarray [2, 3] has sum 5, matching maxPrefix(3) - minPrefix(-2) = 5.",
            "The subarray [-5, 1, -4] has sum -8, giving maximum absolute sum |-8| = 8.",
            "With a single element -7, the maximum absolute sum is |-7| = 7.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxAbsoluteSum",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        pref = 0
        min_p = 0
        max_p = 0
        for x in nums:
            pref += x
            if pref < min_p:
                min_p = pref
            if pref > max_p:
                max_p = pref
        return max_p - min_p""",
        "java": """        int pref = 0;
        int minP = 0;
        int maxP = 0;
        for (int x : nums) {
            pref += x;
            if (pref < minP) minP = pref;
            if (pref > maxP) maxP = pref;
        }
        return maxP - minP;""",
        "visible": [
            {"nums": [1, -3, 2, 3, -4]},
            {"nums": [2, -5, 1, -4, 3, -2]},
            {"nums": [-7]},
        ],
        "hidden": [
            {"nums": [0, 0, 0, 0]},
            {"nums": [5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-1, -2, -3, -4, -5]},
            {"nums": [10, -10, 10, -10, 10]},
            {"nums": [-100, 50, 60, -200, 30]},
            {"nums": [10000, 10000, -10000, -10000, -10000]},
            {"nums": _rng_ints(3401, 2000, -10000, 10000)},
            {"nums": _rng_ints(3402, 3000, -10000, 10000)},
        ],
    },
    {
        "slug": "35-build-2d-prefix-sum-matrix",
        "title": "Build 2D Prefix Sum Matrix",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Microsoft", "Apple"],
        "desc": "Given an `m x n` integer matrix `grid`, return an `m x n` integer matrix `res` where each entry `res[i][j]` equals the sum of all elements `grid[r][c]` satisfying `0 <= r <= i` and `0 <= c <= j`.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 200",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Use the 2D inclusion-exclusion recurrence: `res[i][j] = grid[i][j] + res[i-1][j] + res[i][j-1] - res[i-1][j-1]`.",
            "Treat out-of-bounds indices (`i == 0` or `j == 0`) as `0` when filling row by row.",
        ],
        "explanations": [
            "Row 0 prefix sums are [1, 3, 6]; row 1 accumulates both rows to produce [5, 12, 21].",
            "Submatrix sums anchored at (0, 0) are -1, 1, 2, and (-1 + 2 + 3 - 4) = 0.",
            "A 1x1 matrix returns itself: [[7]].",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "buildPrefixMatrix",
        "params": [("grid", "int[][]")],
        "ret": "int[][]",
        "py": """        m, n = len(grid), len(grid[0])
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                val = grid[i][j]
                if i > 0:
                    val += res[i - 1][j]
                if j > 0:
                    val += res[i][j - 1]
                if i > 0 and j > 0:
                    val -= res[i - 1][j - 1]
                res[i][j] = val
        return res""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] res = new int[m][n];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                int val = grid[i][j];
                if (i > 0) val += res[i - 1][j];
                if (j > 0) val += res[i][j - 1];
                if (i > 0 && j > 0) val -= res[i - 1][j - 1];
                res[i][j] = val;
            }
        }
        return res;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6]]},
            {"grid": [[-1, 2], [3, -4]]},
            {"grid": [[7]]},
        ],
        "hidden": [
            {"grid": [[1, 2, 3, 4, 5]]},
            {"grid": [[1], [2], [3], [4], [5]]},
            {"grid": [[0, 0, 0], [0, 0, 0]]},
            {"grid": [[-5, -5], [-5, -5]]},
            {"grid": [[1, -1, 1], [-1, 1, -1], [1, -1, 1]]},
            {"grid": [[1, 0, 0], [0, 1, 0], [0, 0, 1]]},
            {"grid": [[10000, -10000], [-10000, 10000]]},
            {"grid": _rng_grid(3501, 35, 35, -10000, 10000)},
            {"grid": _rng_grid(3502, 45, 45, -10000, 10000)},
        ],
    },
    {
        "slug": "36-maximum-side-length-of-square-with-sum-lte-threshold",
        "title": "Maximum Side Length of a Square with Sum Less than or Equal to Threshold",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "Given an `m x n` non-negative integer matrix `mat` and an integer `threshold`, return the maximum side length of a square submatrix whose sum of elements is less than or equal to `threshold`, or return `0` if no such square exists.",
        "cons": [
            "1 <= mat.length, mat[0].length <= 300",
            "0 <= mat[i][j] <= 10^4",
            "0 <= threshold <= 10^5",
        ],
        "hints": [
            "Precompute the 2D prefix sum matrix `pref` so any square submatrix sum can be queried in O(1).",
            "Because all values are non-negative, while scanning `(i, j)` in row-major order you only need to test whether a square of size `best + 1` ending at `(i, j)` has sum `<= threshold`, yielding O(m * n) time.",
        ],
        "explanations": [
            "The 2x2 square of all 1s in the top-left has sum 4 <= 4, while no 3x3 square has sum <= 4, so the answer is 2.",
            "Every cell is 2 > threshold 1, so even a 1x1 square exceeds the threshold, returning 0.",
            "All four entries are 0, so the entire 2x2 matrix has sum 0 <= 0, giving side length 2.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxSideLength",
        "params": [("mat", "int[][]"), ("threshold", "int")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        best = 0
        for i in range(1, m + 1):
            row = mat[i - 1]
            pi = pref[i]
            pi_prev = pref[i - 1]
            for j in range(1, n + 1):
                pi[j] = row[j - 1] + pi_prev[j] + pi[j - 1] - pi_prev[j - 1]
                cand = best + 1
                if i >= cand and j >= cand:
                    sq = pi[j] - pref[i - cand][j] - pi[j - cand] + pref[i - cand][j - cand]
                    if sq <= threshold:
                        best = cand
        return best""",
        "java": """        int m = mat.length, n = mat[0].length;
        int[][] pref = new int[m + 1][n + 1];
        int best = 0;
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = mat[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
                int cand = best + 1;
                if (i >= cand && j >= cand) {
                    int sq = pref[i][j] - pref[i - cand][j] - pref[i][j - cand] + pref[i - cand][j - cand];
                    if (sq <= threshold) {
                        best = cand;
                    }
                }
            }
        }
        return best;""",
        "visible": [
            {
                "mat": [
                    [1, 1, 3, 2, 4, 3, 2],
                    [1, 1, 3, 2, 4, 3, 2],
                    [1, 1, 3, 2, 4, 3, 2],
                ],
                "threshold": 4,
            },
            {
                "mat": [
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                    [2, 2, 2, 2, 2],
                ],
                "threshold": 1,
            },
            {"mat": [[0, 0], [0, 0]], "threshold": 0},
        ],
        "hidden": [
            {"mat": [[5]], "threshold": 5},
            {"mat": [[5]], "threshold": 4},
            {"mat": [[3, 1, 4, 1, 5]], "threshold": 1},
            {"mat": [[10], [0], [10]], "threshold": 0},
            {"mat": [[1, 1, 1], [1, 1, 1], [1, 1, 1]], "threshold": 9},
            {"mat": [[5, 5, 5], [5, 0, 5], [5, 5, 5]], "threshold": 0},
            {"mat": [[1, 2, 3, 4], [2, 3, 4, 1], [3, 4, 1, 2], [4, 1, 2, 3]], "threshold": 12},
            {"mat": _rng_grid(3601, 35, 35, 0, 50), "threshold": 600},
            {"mat": _rng_grid(3602, 45, 45, 0, 100), "threshold": 5000},
        ],
    },
    {
        "slug": "37-count-squares-with-sum-equal-to-k",
        "title": "Count Square Submatrices With Sum Equal to K",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": "Given an `m x n` integer matrix `grid` and an integer `k`, return the total number of square submatrices (of any side length `s >= 1`) whose element sum is equal to `k`.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 40",
            "-10^5 <= grid[i][j] <= 10^5",
            "-10^9 <= k <= 10^9",
        ],
        "hints": [
            "Precompute the 2D prefix sum matrix `pref` of size `(m + 1) x (n + 1)` so any square submatrix sum takes O(1) time.",
            "Iterate over every top-left corner `(r, c)` and every valid side length `s` from `1` to `min(m - r, n - c)`, counting how many squares have sum equal to `k`.",
        ],
        "explanations": [
            "Each of the four 1x1 squares sums to 1, while the 2x2 square sums to 4, giving 4.",
            "None of the 1x1 squares equals 0, while the full 2x2 square sums to 1 - 1 - 1 + 1 = 0, giving 1.",
            "The two 2x2 squares each sum to 8, and no 1x1 square equals 8, so the count is 2.",
        ],
        "time": "O(m * n * min(m, n))",
        "space": "O(m * n)",
        "method": "countSquaresWithSumK",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        ans = 0
        for r in range(m):
            for c in range(n):
                max_s = min(m - r, n - c)
                for s in range(1, max_s + 1):
                    sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c]
                    if sq == k:
                        ans += 1
        return ans""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int maxS = Math.min(m - r, n - c);
                for (int s = 1; s <= maxS; s++) {
                    long sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c];
                    if (sq == k) {
                        ans++;
                    }
                }
            }
        }
        return ans;""",
        "visible": [
            {"grid": [[1, 1], [1, 1]], "k": 1},
            {"grid": [[1, -1], [-1, 1]], "k": 0},
            {"grid": [[2, 2, 2], [2, 2, 2]], "k": 8},
        ],
        "hidden": [
            {"grid": [[5]], "k": 5},
            {"grid": [[5]], "k": 3},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]], "k": 0},
            {"grid": [[-2, -1], [-1, -2]], "k": -6},
            {"grid": [[1, 2, 1, 2, 1, 2]], "k": 2},
            {"grid": [[3], [-3], [3], [-3]], "k": -3},
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 1000000000},
            {"grid": _rng_grid(3701, 25, 25, -3, 3), "k": 0},
            {"grid": _rng_grid(3702, 40, 40, -5, 5), "k": 5},
        ],
    },
    {
        "slug": "38-max-sum-square-no-larger-than-k",
        "title": "Maximum Sum Square Submatrix No Larger Than K",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Bloomberg", "Uber"],
        "desc": "Given an `m x n` integer matrix `grid` and an integer `k`, return the maximum sum of any square submatrix (side length `>= 1`) whose sum is no larger than `k`. It is guaranteed that at least one square submatrix has a sum less than or equal to `k`.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 40",
            "-10^4 <= grid[i][j] <= 10^4",
            "-10^9 <= k <= 10^9",
            "There is guaranteed to be at least one square submatrix with sum <= k.",
        ],
        "hints": [
            "Build a 2D prefix sum table `pref` so the sum of any square `[r..r+s-1] x [c..c+s-1]` is computed in O(1).",
            "Check all squares `(r, c, s)` and maintain the maximum sum that does not exceed `k`, initializing your best value to negative infinity.",
        ],
        "explanations": [
            "The 2x2 square [[0, 1], [-2, 3]] sums to 2, which equals k = 2.",
            "Only the 1x1 square [-1] has sum <= 0, so the maximum valid sum is -1.",
            "The 1x1 square [5] achieves sum 5 <= 6, whereas larger squares have sums 4, -2, 2, 8, or 7, so 5 is optimal.",
        ],
        "time": "O(m * n * min(m, n))",
        "space": "O(m * n)",
        "method": "maxSumSquareSubmatrix",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        best = -(10**18)
        for r in range(m):
            for c in range(n):
                max_s = min(m - r, n - c)
                for s in range(1, max_s + 1):
                    sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c]
                    if sq <= k and sq > best:
                        best = sq
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int best = Integer.MIN_VALUE;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int maxS = Math.min(m - r, n - c);
                for (int s = 1; s <= maxS; s++) {
                    int sq = pref[r + s][c + s] - pref[r][c + s] - pref[r + s][c] + pref[r][c];
                    if (sq <= k && sq > best) {
                        best = sq;
                    }
                }
            }
        }
        return best;""",
        "visible": [
            {"grid": [[1, 0, 1], [0, -2, 3]], "k": 2},
            {"grid": [[2, 2, -1]], "k": 0},
            {"grid": [[5, -4, -3], [1, 2, 3], [0, -1, 4]], "k": 6},
        ],
        "hidden": [
            {"grid": [[-7]], "k": -7},
            {"grid": [[-5, -3], [-4, -2]], "k": -1},
            {"grid": [[3, 3], [3, 3]], "k": 12},
            {"grid": [[0, 0], [0, 0]], "k": 0},
            {"grid": [[10, -20, 15, -5, 8]], "k": 10},
            {"grid": [[4], [-10], [7], [-2]], "k": 5},
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 20},
            {"grid": _rng_grid(3801, 25, 25, -50, 50), "k": 150},
            {"grid": _rng_grid(3802, 40, 40, -100, 100), "k": 500},
        ],
    },
    {
        "slug": "39-count-submatrices-with-top-left-element-and-sum-lte-k",
        "title": "Count Submatrices with Top-Left Element and Sum Less Than k",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": "You are given a 0-indexed non-negative integer matrix `grid` and an integer `k`. Return the number of submatrices that contain the top-left element `grid[0][0]` and have a sum of elements less than or equal to `k`.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 1000",
            "0 <= grid[i][j] <= 1000",
            "0 <= k <= 10^9",
        ],
        "hints": [
            "Every submatrix containing `(0, 0)` is uniquely determined by its bottom-right corner `(i, j)`.",
            "The sum of the submatrix from `(0, 0)` to `(i, j)` is simply the 2D prefix sum `pref[i][j]`; count all cells with `pref[i][j] <= k`.",
        ],
        "explanations": [
            "The 2D prefix sums are [[7, 13, 16], [13, 25, 29]]; exactly 4 entries are <= 18.",
            "The 2D prefix sums are [[7, 9, 18], [8, 15, 24], [10, 23, 38]]; 6 entries are <= 20.",
            "Even the top-left cell 5 exceeds k = 4, so 0 submatrices qualify.",
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "method": "countSubmatrices",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(grid[0])
        col_sum = [0] * n
        ans = 0
        for row in grid:
            running = 0
            for j, val in enumerate(row):
                col_sum[j] += val
                running += col_sum[j]
                if running <= k:
                    ans += 1
        return ans""",
        "java": """        int n = grid[0].length;
        long[] colSum = new long[n];
        int ans = 0;
        for (int[] row : grid) {
            long running = 0;
            for (int j = 0; j < n; j++) {
                colSum[j] += row[j];
                running += colSum[j];
                if (running <= k) {
                    ans++;
                }
            }
        }
        return ans;""",
        "visible": [
            {"grid": [[7, 6, 3], [6, 6, 1]], "k": 18},
            {"grid": [[7, 2, 9], [1, 5, 0], [2, 6, 6]], "k": 20},
            {"grid": [[5, 1], [2, 3]], "k": 4},
        ],
        "hidden": [
            {"grid": [[0]], "k": 0},
            {"grid": [[0, 0, 0], [0, 0, 0]], "k": 0},
            {"grid": [[1, 2, 3, 4, 5]], "k": 6},
            {"grid": [[1], [2], [3], [4], [5]], "k": 10},
            {"grid": [[10, 0, 0], [0, 0, 0]], "k": 10},
            {"grid": [[1000, 1000], [1000, 1000]], "k": 1000000000},
            {"grid": [[3, 0, 4], [0, 1, 2], [2, 2, 1]], "k": 8},
            {"grid": _rng_grid(3901, 35, 35, 0, 100), "k": 15000},
            {"grid": _rng_grid(3902, 45, 45, 0, 1000), "k": 250000},
        ],
    },
    {
        "slug": "40-count-submatrices-with-equal-frequency-of-x-and-y",
        "title": "Count Submatrices With Equal Frequency of X and Y",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "You are given a 2D character grid represented as an array of equal-length strings `grid`, where each character is `'X'`, `'Y'`, or `'.'`. Return the number of submatrices that contain the top-left cell `(0, 0)`, have an equal number of `'X'` and `'Y'` characters, and contain at least one `'X'`.",
        "cons": [
            "1 <= grid.length, grid[i].length <= 1000",
            "All strings in grid have the same length.",
            "grid[i][j] is either 'X', 'Y', or '.'.",
        ],
        "hints": [
            "Maintain two 2D prefix sums (or rolling column sums): one counting `'X'` and one counting `'Y'` for every submatrix anchored at `(0, 0)`.",
            "Increment the answer for each bottom-right corner `(i, j)` where `countX == countY` and `countX > 0`.",
        ],
        "explanations": [
            "Submatrices ending at (0, 1), (0, 2), and (1, 0) each contain one 'X' and one 'Y', giving 3.",
            "Every submatrix anchored at (0, 0) has strictly more 'X' than 'Y', so the count is 0.",
            "There are no 'X' characters anywhere in the grid, so 0 submatrices satisfy the requirement.",
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "method": "numberOfSubmatrices",
        "params": [("grid", "String[]")],
        "ret": "int",
        "py": """        n = len(grid[0])
        col_x = [0] * n
        col_y = [0] * n
        ans = 0
        for row in grid:
            rx = 0
            ry = 0
            for j, ch in enumerate(row):
                if ch == "X":
                    col_x[j] += 1
                elif ch == "Y":
                    col_y[j] += 1
                rx += col_x[j]
                ry += col_y[j]
                if rx > 0 and rx == ry:
                    ans += 1
        return ans""",
        "java": """        int n = grid[0].length();
        int[] colX = new int[n];
        int[] colY = new int[n];
        int ans = 0;
        for (String row : grid) {
            int rx = 0, ry = 0;
            for (int j = 0; j < n; j++) {
                char ch = row.charAt(j);
                if (ch == 'X') colX[j]++;
                else if (ch == 'Y') colY[j]++;
                rx += colX[j];
                ry += colY[j];
                if (rx > 0 && rx == ry) {
                    ans++;
                }
            }
        }
        return ans;""",
        "visible": [
            {"grid": ["XY.", "Y.."]},
            {"grid": ["XX", "XY"]},
            {"grid": [".", "."]},
        ],
        "hidden": [
            {"grid": ["X"]},
            {"grid": ["Y"]},
            {"grid": ["XY"]},
            {"grid": ["YX"]},
            {"grid": ["..X", "..Y"]},
            {"grid": ["....", "....", "...."]},
            {"grid": ["XYXY", "YXYX", "XYXY"]},
            {"grid": _rng_xy_grid(4001, 40, 40)},
            {"grid": _rng_xy_grid(4002, 60, 60)},
        ],
    },
    {
        "slug": "41-maximum-row-plus-column-sum",
        "title": "Maximum Sum of Row Plus Column Intersection",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs", "Adobe"],
        "desc": "Given an `m x n` integer matrix `grid`, for each cell `(r, c)` define its cross sum as the sum of all elements in row `r` plus the sum of all elements in column `c`, counting the intersection cell `grid[r][c]` only once: `rowSum[r] + colSum[c] - grid[r][c]`. Return the maximum cross sum over all cells `(r, c)` in the matrix.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 200",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Precompute the sum of each row in `rowSum[m]` and the sum of each column in `colSum[n]` in O(m * n) time.",
            "Evaluate `rowSum[r] + colSum[c] - grid[r][c]` for every cell `(r, c)` and return the maximum.",
        ],
        "explanations": [
            "Row sums are [6, 15] and column sums are [5, 7, 9]; cell (1, 2) gives 15 + 9 - 6 = 18.",
            "Row sums are [-7, -4] and column sums are [-8, -3]; cell (1, 1) gives -4 + (-3) - (-1) = -6.",
            "With a single cell [[42]], rowSum[0] + colSum[0] - grid[0][0] = 42 + 42 - 42 = 42.",
        ],
        "time": "O(m * n)",
        "space": "O(m + n)",
        "method": "maxRowPlusColSum",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        row_sum = [sum(row) for row in grid]
        col_sum = [0] * n
        for r in range(m):
            for c in range(n):
                col_sum[c] += grid[r][c]
        best = -(10**18)
        for r in range(m):
            rs = row_sum[r]
            row = grid[r]
            for c in range(n):
                val = rs + col_sum[c] - row[c]
                if val > best:
                    best = val
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[] rowSum = new int[m];
        int[] colSum = new int[n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                rowSum[r] += grid[r][c];
                colSum[c] += grid[r][c];
            }
        }
        int best = Integer.MIN_VALUE;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int val = rowSum[r] + colSum[c] - grid[r][c];
                if (val > best) {
                    best = val;
                }
            }
        }
        return best;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6]]},
            {"grid": [[-5, -2], [-3, -1]]},
            {"grid": [[42]]},
        ],
        "hidden": [
            {"grid": [[1, -2, 3, -4, 5]]},
            {"grid": [[1], [-2], [3], [-4], [5]]},
            {"grid": [[0, 0, 0], [0, 0, 0]]},
            {"grid": [[10, 10], [10, -100]]},
            {"grid": [[5, 5, 5], [5, -100, 5], [5, 5, 5]]},
            {"grid": [[-10, -10], [-10, -10]]},
            {"grid": [[10, 0, 0], [0, 20, 0], [0, 0, 30]]},
            {"grid": _rng_grid(4101, 35, 35, -10000, 10000)},
            {"grid": _rng_grid(4102, 45, 45, -10000, 10000)},
        ],
    },
    {
        "slug": "42-maximum-average-k-by-k-submatrix",
        "title": "Maximum Average of a K by K Submatrix",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Apple", "Oracle"],
        "compare": "float",
        "desc": "Given an `m x n` integer matrix `grid` and an integer `k` (`1 <= k <= min(m, n)`), find the contiguous `k x k` submatrix that has the maximum average value and return this average as a floating-point number. Answers within `10^-5` of the true value are accepted.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 200",
            "1 <= k <= min(grid.length, grid[0].length)",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Maximizing the average of a fixed-size `k x k` submatrix is equivalent to maximizing its sum.",
            "Build a 2D prefix sum table `pref`, find the maximum `k x k` submatrix sum in O(m * n) time, and divide by `k * k`.",
        ],
        "explanations": [
            "The bottom-right 2x2 submatrix [[5, 6], [8, 9]] has sum 28, giving average 28 / 4 = 7.0.",
            "With k = 1, the maximum 1x1 submatrix is [-1], yielding average -1.0.",
            "The right 2x2 submatrix [[3, -1], [4, 5]] has sum 11, giving maximum average 11 / 4 = 2.75.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxAverageSubmatrix",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "double",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        best = -(10**18)
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]
                if s > best:
                    best = s
        return best / (k * k)""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        long best = Long.MIN_VALUE;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (s > best) {
                    best = s;
                }
            }
        }
        return (double) best / ((long) k * k);""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[-1, -2], [-3, -4]], "k": 1},
            {"grid": [[1, 3, -1], [2, 4, 5]], "k": 2},
        ],
        "hidden": [
            {"grid": [[5]], "k": 1},
            {"grid": [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], "k": 2},
            {"grid": [[10, 20], [30, 40]], "k": 2},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]], "k": 2},
            {"grid": [[-10, -2, -5], [-3, -1, -4], [-8, -6, -7]], "k": 2},
            {"grid": [[1, 1, 1], [1, 2, 1], [1, 1, 1]], "k": 3},
            {"grid": [[100, 100, -50], [100, 100, -50], [-50, -50, -50]], "k": 2},
            {"grid": _rng_grid(4201, 35, 35, -10000, 10000), "k": 7},
            {"grid": _rng_grid(4202, 45, 45, -10000, 10000), "k": 12},
        ],
    },
    {
        "slug": "43-count-k-by-k-submatrices-with-all-ones",
        "title": "Count K-by-K Submatrices With All Ones",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given an `m x n` binary matrix `grid` containing only `0`s and `1`s and an integer `k` (`1 <= k <= min(m, n)`), return the number of contiguous `k x k` submatrices consisting entirely of `1`s.",
        "cons": [
            "1 <= grid.length, grid[0].length <= 200",
            "grid[i][j] is either 0 or 1.",
            "1 <= k <= min(grid.length, grid[0].length)",
        ],
        "hints": [
            "A `k x k` submatrix of a binary grid contains all `1`s if and only if the sum of its elements equals `k * k`.",
            "Build a 2D prefix sum table `pref` and check every `k x k` window in O(1) each for a total time of O(m * n).",
        ],
        "explanations": [
            "Three 2x2 submatrices (top-left, top-right, and bottom-left) have sum 4 = 2 * 2; only the bottom-right includes the 0 at (2, 2).",
            "Both 2x2 submatrices in the 2x3 all-ones grid consist entirely of 1s, giving 2.",
            "The only 2x2 submatrix contains two 0s, so the count is 0.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "countAllOnesSubmatrices",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1]
        target = k * k
        ans = 0
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                if pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] == target:
                    ans += 1
        return ans""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int i = 1; i <= m; i++) {
            for (int j = 1; j <= n; j++) {
                pref[i][j] = grid[i - 1][j - 1] + pref[i - 1][j] + pref[i][j - 1] - pref[i - 1][j - 1];
            }
        }
        int target = k * k;
        int ans = 0;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                if (pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] == target) {
                    ans++;
                }
            }
        }
        return ans;""",
        "visible": [
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 0]], "k": 2},
            {"grid": [[1, 1, 1], [1, 1, 1]], "k": 2},
            {"grid": [[1, 0], [0, 1]], "k": 2},
        ],
        "hidden": [
            {"grid": [[1]], "k": 1},
            {"grid": [[0]], "k": 1},
            {"grid": [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1]], "k": 3},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]], "k": 2},
            {"grid": [[1, 0, 1], [0, 1, 0], [1, 0, 1]], "k": 1},
            {"grid": [[1, 1, 1], [1, 0, 1], [1, 1, 1]], "k": 2},
            {"grid": [[1, 1, 0, 1, 1], [1, 1, 0, 1, 1], [0, 0, 0, 1, 1]], "k": 2},
            {"grid": _rng_binary_grid(4301, 35, 35, 0.85), "k": 4},
            {"grid": _rng_binary_grid(4302, 45, 45, 0.90), "k": 5},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(15, 44))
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

        jparams = ", ".join(f"{t} {n}" for n, t in p["params"])
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }\n}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} prefix-sums problems (15-43) cleanly.")


if __name__ == "__main__":
    main()
