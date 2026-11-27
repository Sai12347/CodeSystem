#!/usr/bin/env python3
"""Generate two-pointers problems 17-44 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "two-pointers"

ALLOWED_SUBTOPICS = {
    "Converging Pointers",
    "Fast & Slow",
    "Trailing Pointers",
    "Partition Pointers",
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
        "double": "float",
        "boolean": "bool",
        "char": "str",
        "String": "str",
    }[t]


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_nonzero_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    res = []
    while len(res) < n:
        v = r.randint(lo, hi)
        if v != 0:
            res.append(v)
    return res


def _rng_str(seed: int, n: int, alphabet: str) -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


def _make_lr_pair(seed: int, n: int, blank: str, valid: bool) -> tuple[str, str]:
    r = random.Random(seed)
    start = [blank] * n
    target = [blank] * n
    positions = sorted(r.sample(range(n), n // 3))
    chars = [r.choice("LR") for _ in positions]
    for p, ch in zip(positions, chars):
        start[p] = ch
    # Shift L left and R right within non-crossing bounds
    new_pos = list(positions)
    for idx, ch in enumerate(chars):
        lo = (new_pos[idx - 1] + 1) if idx > 0 else 0
        hi = (positions[idx + 1] - 1) if idx + 1 < len(positions) else n - 1
        if ch == "L":
            hi = min(hi, positions[idx])
        else:
            lo = max(lo, positions[idx])
        if lo <= hi:
            new_pos[idx] = r.randint(lo, hi)
    for p, ch in zip(new_pos, chars):
        target[p] = ch
    if not valid:
        # Break validity by moving one R slightly left or flipping a pair
        for idx, ch in enumerate(chars):
            if ch == "L" and new_pos[idx] < n - 1 and target[new_pos[idx] + 1] == blank:
                # Place it to the right of its start position if possible
                if positions[idx] + 1 < n and target[positions[idx] + 1] == blank:
                    target[new_pos[idx]] = blank
                    target[positions[idx] + 1] = "L"
                    break
        else:
            # Guaranteed fallback: swap first L and R if both exist
            li = next((i for i, c in enumerate(target) if c == "L"), -1)
            ri = next((i for i, c in enumerate(target) if c == "R"), -1)
            if li != -1 and ri != -1:
                target[li], target[ri] = target[ri], target[li]
    return "".join(start), "".join(target)


def _make_equal_teams(seed: int, half_n: int, pair_sum: int) -> list[int]:
    r = random.Random(seed)
    arr = []
    lo = max(1, pair_sum - 1000)
    hi = min(1000, pair_sum - 1)
    for _ in range(half_n):
        a = r.randint(lo, hi)
        arr.append(a)
        arr.append(pair_sum - a)
    r.shuffle(arr)
    return arr


def _make_subseq_pair(seed: int, s_len: int, t_len: int, alphabet: str) -> tuple[str, str]:
    r = random.Random(seed)
    s = [r.choice(alphabet) for _ in range(s_len)]
    t = [r.choice(alphabet) for _ in range(t_len)]
    return "".join(s), "".join(t)


def _make_cyclic_true(seed: int, n: int, m: int) -> tuple[str, str]:
    r = random.Random(seed)
    s1 = [r.choice("abcdefghijklmnopqrstuvwxyz") for _ in range(n)]
    idxs = sorted(r.sample(range(n), m))
    s2 = []
    for idx in idxs:
        ch = ord(s1[idx]) - ord("a")
        if r.random() < 0.5:
            ch = (ch + 1) % 26
        s2.append(chr(ord("a") + ch))
    return "".join(s1), "".join(s2)


_lr_valid_2000 = _make_lr_pair(3701, 2000, "X", True)
_lr_invalid_3000 = _make_lr_pair(3702, 3000, "X", False)
_mp_valid_2500 = _make_lr_pair(3801, 2500, "_", True)
_mp_invalid_4000 = _make_lr_pair(3802, 4000, "_", False)
_cyc_true_3000 = _make_cyclic_true(4201, 3000, 1500)


TASKS = [
    # ------------------------------------------------------------------
    # 17-32: Converging Pointers
    # ------------------------------------------------------------------
    {
        "slug": "17-three-sum-smaller",
        "title": "3Sum Smaller",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": "Given an integer array `nums` of length `n` and an integer `target`, return the number of index triplets `(i, j, k)` with `0 <= i < j < k < n` that satisfy the condition `nums[i] + nums[j] + nums[k] < target`.",
        "cons": [
            "0 <= nums.length <= 1500",
            "-10^4 <= nums[i] <= 10^4",
            "-10^4 <= target <= 10^4",
        ],
        "hints": [
            "Sorting `nums` does not change the count of unordered index triplets `(i, j, k)` because every sorted triplet maps uniquely back to an original index triplet.",
            "Fix the first element `nums[i]` and use two converging pointers `left = i + 1` and `right = n - 1`: whenever `nums[i] + nums[left] + nums[right] < target`, every index `k` in `[left + 1, right]` also forms a valid triplet with `(i, left)`, adding `right - left` in O(1) time.",
        ],
        "explanations": [
            "The two valid triplets with sum < 2 are [-2, 0, 1] (sum -1) and [-2, 0, 3] (sum 1).",
            "An empty array cannot form any triplet, so the count is 0.",
            "A single-element array cannot form a triplet, so the count is 0.",
        ],
        "time": "O(n^2)",
        "space": "O(1)",
        "method": "threeSumSmaller",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        nums.sort()
        n = len(nums)
        ans = 0
        for i in range(n - 2):
            left, right = i + 1, n - 1
            while left < right:
                if nums[i] + nums[left] + nums[right] < target:
                    ans += right - left
                    left += 1
                else:
                    right -= 1
        return ans""",
        "java": """        Arrays.sort(nums);
        int n = nums.length;
        int ans = 0;
        for (int i = 0; i < n - 2; i++) {
            int left = i + 1, right = n - 1;
            while (left < right) {
                if (nums[i] + nums[left] + nums[right] < target) {
                    ans += right - left;
                    left++;
                } else {
                    right--;
                }
            }
        }
        return ans;""",
        "visible": [
            {"nums": [-2, 0, 1, 3], "target": 2},
            {"nums": [], "target": 0},
            {"nums": [0], "target": 0},
        ],
        "hidden": [
            {"nums": [1, 2], "target": 10},
            {"nums": [1, 1, 1], "target": 3},
            {"nums": [1, 1, 1], "target": 4},
            {"nums": [-5, -4, -3, -2, -1], "target": -8},
            {"nums": [3, 1, 0, -2], "target": 4},
            {"nums": [0, 0, 0, 0, 0], "target": 1},
            {"nums": [5, 4, 3, 2, 1, 0, -1, -2], "target": 5},
            {"nums": _rng_ints(1701, 200, -500, 500), "target": 120},
            {"nums": _rng_ints(1702, 400, -2000, 2000), "target": -300},
        ],
    },
    {
        "slug": "18-valid-triangle-number",
        "title": "Valid Triangle Number",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "LinkedIn", "Meta"],
        "desc": "Given an integer array `nums`, return the number of triplets chosen from the array that can form the side lengths of a valid non-degenerate triangle. Three sides `a <= b <= c` form a valid triangle if and only if `a + b > c`.",
        "cons": [
            "1 <= nums.length <= 1000",
            "0 <= nums[i] <= 1000",
        ],
        "hints": [
            "After sorting `nums`, if you fix the largest side `c = nums[k]`, you only need to check `nums[i] + nums[j] > nums[k]` for `0 <= i < j < k`.",
            "For each fixed `k` from `n - 1` down to `2`, use converging pointers `left = 0` and `right = k - 1`: if `nums[left] + nums[right] > nums[k]`, all indices from `left` to `right - 1` paired with `right` are valid, so add `right - left` and decrement `right`.",
        ],
        "explanations": [
            "Valid triplets are (2, 3, 4) using the first 2, (2, 3, 4) using the second 2, and (2, 2, 3), giving 3 triangles.",
            "Valid triplets are (2, 3, 4) twice, (2, 4, 4), and (3, 4, 4), giving 4 triangles.",
            "Zero-length sides cannot form a non-degenerate triangle, so the answer is 0.",
        ],
        "time": "O(n^2)",
        "space": "O(1)",
        "method": "triangleNumber",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        nums.sort()
        n = len(nums)
        ans = 0
        for k in range(n - 1, 1, -1):
            left, right = 0, k - 1
            while left < right:
                if nums[left] + nums[right] > nums[k]:
                    ans += right - left
                    right -= 1
                else:
                    left += 1
        return ans""",
        "java": """        Arrays.sort(nums);
        int n = nums.length;
        int ans = 0;
        for (int k = n - 1; k >= 2; k--) {
            int left = 0, right = k - 1;
            while (left < right) {
                if (nums[left] + nums[right] > nums[k]) {
                    ans += right - left;
                    right--;
                } else {
                    left++;
                }
            }
        }
        return ans;""",
        "visible": [
            {"nums": [2, 2, 3, 4]},
            {"nums": [4, 2, 3, 4]},
            {"nums": [0, 0, 0]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [3, 4]},
            {"nums": [1, 2, 3]},
            {"nums": [0, 1, 1, 1]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [1, 1, 10, 10, 10]},
            {"nums": [1000, 1000, 1000, 999, 1, 0]},
            {"nums": _rng_ints(1801, 200, 0, 500)},
            {"nums": _rng_ints(1802, 500, 1, 1000)},
        ],
    },
    {
        "slug": "19-two-sum-less-than-k",
        "title": "Two Sum Less Than K",
        "difficulty": "Easy",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": "Given an array of positive integers `nums` and an integer `k`, return the maximum sum `s` such that there exist indices `i < j` with `nums[i] + nums[j] == s` and `s < k`. If no such pair exists, return `-1`.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "1 <= nums[i] <= 10^4",
            "1 <= k <= 2 * 10^4",
        ],
        "hints": [
            "Sort the array in non-decreasing order and place one pointer at the start and one at the end.",
            "If `nums[left] + nums[right] < k`, update the best sum and move `left` right to try a larger sum; otherwise move `right` left to reduce the sum.",
        ],
        "explanations": [
            "Pairing 34 and 24 yields 58, which is strictly less than 60 and maximal.",
            "The smallest pair sum is 10 + 20 = 30 >= 15, so no valid pair exists and we return -1.",
            "Pairing 3 and 5 gives 8 < 9, which is the largest possible sum below 9.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "twoSumLessThanK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        nums.sort()
        left, right = 0, len(nums) - 1
        best = -1
        while left < right:
            s = nums[left] + nums[right]
            if s < k:
                if s > best:
                    best = s
                left += 1
            else:
                right -= 1
        return best""",
        "java": """        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int best = -1;
        while (left < right) {
            int s = nums[left] + nums[right];
            if (s < k) {
                if (s > best) best = s;
                left++;
            } else {
                right--;
            }
        }
        return best;""",
        "visible": [
            {"nums": [34, 23, 1, 24, 75, 33, 54, 8], "k": 60},
            {"nums": [10, 20, 30], "k": 15},
            {"nums": [1, 2, 3, 4, 5], "k": 9},
        ],
        "hidden": [
            {"nums": [5], "k": 10},
            {"nums": [5, 5], "k": 10},
            {"nums": [5, 5], "k": 11},
            {"nums": [7, 7, 7, 7], "k": 15},
            {"nums": [7, 7, 7, 7], "k": 14},
            {"nums": [10000, 9999, 1, 2], "k": 20000},
            {"nums": [100, 90, 80, 70, 60, 50], "k": 145},
            {"nums": _rng_ints(1901, 1000, 1, 10000), "k": 12345},
            {"nums": _rng_ints(1902, 2500, 1, 10000), "k": 19999},
        ],
    },
    {
        "slug": "20-max-number-of-k-sum-pairs",
        "title": "Max Number of K-Sum Pairs",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": "You are given an integer array `nums` and an integer `k`. In one operation, you can pick two numbers from the array whose sum equals `k` and remove both of them from the array. Return the maximum number of operations you can perform on the array.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "Sort `nums` and maintain converging pointers `left = 0` and `right = n - 1`.",
            "If `nums[left] + nums[right] == k`, record one pair and move both pointers inward; if the sum is smaller than `k`, advance `left`; otherwise decrement `right`.",
        ],
        "explanations": [
            "Remove (1, 4) and then (2, 3) for a total of 2 operations.",
            "Remove one pair of (3, 3); the remaining [1, 4, 3] has no pair summing to 6, giving 1 operation.",
            "Two disjoint pairs of (2, 2) can be removed, yielding 2 operations.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maxOperations",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        nums.sort()
        left, right = 0, len(nums) - 1
        ops = 0
        while left < right:
            s = nums[left] + nums[right]
            if s == k:
                ops += 1
                left += 1
                right -= 1
            elif s < k:
                left += 1
            else:
                right -= 1
        return ops""",
        "java": """        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int ops = 0;
        while (left < right) {
            long s = (long) nums[left] + nums[right];
            if (s == k) {
                ops++;
                left++;
                right--;
            } else if (s < k) {
                left++;
            } else {
                right--;
            }
        }
        return ops;""",
        "visible": [
            {"nums": [1, 2, 3, 4], "k": 5},
            {"nums": [3, 1, 3, 4, 3], "k": 6},
            {"nums": [2, 2, 2, 2], "k": 4},
        ],
        "hidden": [
            {"nums": [5], "k": 10},
            {"nums": [3, 3, 3, 3, 3], "k": 6},
            {"nums": [10, 20, 30, 40], "k": 5},
            {"nums": [1, 2, 3, 4, 5], "k": 100},
            {"nums": [1000000000, 1000000000, 500000000, 500000000], "k": 1000000000},
            {"nums": [4, 4, 1, 3, 1, 3, 2, 2, 5, 5, 1, 5, 2, 1, 2, 3, 5, 4], "k": 2},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2, 1], "k": 10},
            {"nums": _rng_ints(2001, 2000, 1, 500), "k": 501},
            {"nums": _rng_ints(2002, 4000, 1, 1000), "k": 1000},
        ],
    },
    {
        "slug": "21-minimize-maximum-pair-sum-in-array",
        "title": "Minimize Maximum Pair Sum in Array",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": "The pair sum of a pair `(a, b)` is equal to `a + b`. Given an array `nums` of even length `n`, pair up all elements of `nums` into `n / 2` pairs such that each element is in exactly one pair and the maximum pair sum is minimized. Return the minimized maximum pair sum.",
        "cons": [
            "2 <= nums.length <= 10^5",
            "nums.length is even.",
            "1 <= nums[i] <= 10^5",
        ],
        "hints": [
            "To avoid creating an unnecessarily large pair sum, pair the largest remaining number with the smallest remaining number.",
            "Sort `nums`, then use converging pointers `left` and `right` to compute `max(nums[left] + nums[right])` across all `n / 2` pairs.",
        ],
        "explanations": [
            "Optimal pairing is (3, 3) and (5, 2), with pair sums 6 and 7, so the maximum pair sum is 7.",
            "Optimal pairing is (3, 5), (4, 4), and (6, 2), all summing to 8, so the answer is 8.",
            "With only two elements, the single pair (1, 10) has sum 11.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "minPairSum",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        nums.sort()
        left, right = 0, len(nums) - 1
        best = 0
        while left < right:
            s = nums[left] + nums[right]
            if s > best:
                best = s
            left += 1
            right -= 1
        return best""",
        "java": """        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int best = 0;
        while (left < right) {
            int s = nums[left] + nums[right];
            if (s > best) best = s;
            left++;
            right--;
        }
        return best;""",
        "visible": [
            {"nums": [3, 5, 2, 3]},
            {"nums": [3, 5, 4, 2, 4, 6]},
            {"nums": [1, 10]},
        ],
        "hidden": [
            {"nums": [5, 5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8]},
            {"nums": [8, 7, 6, 5, 4, 3, 2, 1]},
            {"nums": [1, 1, 1, 100000]},
            {"nums": [100000, 100000, 100000, 100000]},
            {"nums": [1, 100, 2, 99, 50, 51]},
            {"nums": [4, 1, 5, 1, 2, 5, 1, 5, 5, 4]},
            {"nums": _rng_ints(2101, 2000, 1, 100000)},
            {"nums": _rng_ints(2102, 4000, 1, 100000)},
        ],
    },
    {
        "slug": "22-bag-of-tokens",
        "title": "Bag of Tokens",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "You start with an initial `power`, an initial score of `0`, and a bag of tokens given as an integer array `tokens`, where each `tokens[i]` denotes the value of token `i`. Each token may be played at most once in any order: play it face-up if your current power is at least `tokens[i]` (lose `tokens[i]` power and gain `1` score), or play it face-down if your current score is at least `1` (gain `tokens[i]` power and lose `1` score). Return the maximum possible score you can achieve after playing any number of tokens.",
        "cons": [
            "0 <= tokens.length <= 1000",
            "0 <= tokens[i], power <= 10^4",
        ],
        "hints": [
            "Always spend power on the cheapest available token to gain score, and whenever you trade 1 score for power, always pick the most expensive remaining token.",
            "Sort `tokens` and maintain converging pointers `left` and `right`, tracking the maximum score observed at any point so a final unproductive face-down trade never lowers the answer.",
        ],
        "explanations": [
            "Power 50 is less than 100 and score is 0, so no token can be played; maximum score is 0.",
            "Play token 100 face-up (power becomes 50, score becomes 1). Playing 200 face-down would not allow further score gains, so maximum score is 1.",
            "Play 100 face-up (power 100, score 1), play 400 face-down (power 500, score 0), then play 200 and 300 face-up to reach score 2.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "bagOfTokensScore",
        "params": [("tokens", "int[]"), ("power", "int")],
        "ret": "int",
        "py": """        tokens.sort()
        left, right = 0, len(tokens) - 1
        score = 0
        best = 0
        while left <= right:
            if power >= tokens[left]:
                power -= tokens[left]
                left += 1
                score += 1
                if score > best:
                    best = score
            elif score > 0:
                power += tokens[right]
                right -= 1
                score -= 1
            else:
                break
        return best""",
        "java": """        Arrays.sort(tokens);
        int left = 0, right = tokens.length - 1;
        int score = 0, best = 0;
        while (left <= right) {
            if (power >= tokens[left]) {
                power -= tokens[left++];
                score++;
                if (score > best) best = score;
            } else if (score > 0) {
                power += tokens[right--];
                score--;
            } else {
                break;
            }
        }
        return best;""",
        "visible": [
            {"tokens": [100], "power": 50},
            {"tokens": [200, 100], "power": 150},
            {"tokens": [100, 200, 300, 400], "power": 200},
        ],
        "hidden": [
            {"tokens": [], "power": 100},
            {"tokens": [0, 0, 10, 20], "power": 0},
            {"tokens": [10, 20, 30], "power": 0},
            {"tokens": [50], "power": 50},
            {"tokens": [10, 10, 10, 10, 10], "power": 25},
            {"tokens": [10, 20, 30, 40, 1000], "power": 10},
            {"tokens": [71, 55, 82], "power": 54},
            {"tokens": _rng_ints(2201, 500, 0, 10000), "power": 500},
            {"tokens": _rng_ints(2202, 1000, 1, 10000), "power": 2000},
        ],
    },
    {
        "slug": "23-minimum-length-of-string-after-deleting-similar-ends",
        "title": "Minimum Length of String After Deleting Similar Ends",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "Given a string `s` consisting only of characters `'a'`, `'b'`, and `'c'`, you may repeatedly perform the following operation: choose a non-empty prefix of `s` where all characters are equal and a non-empty suffix of `s` where all characters are equal, such that the prefix and suffix do not intersect at any index and share the same character, then delete both the prefix and the suffix. Return the minimum possible length of `s` after applying this operation any number of times.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of characters 'a', 'b', and 'c'.",
        ],
        "hints": [
            "Whenever the first and last remaining characters match, greedily remove the entire contiguous run of that character from both ends.",
            "Stop as soon as `left >= right` or `s[left] != s[right]`; note that a single remaining character (`left == right`) cannot be split into disjoint non-empty prefix and suffix.",
        ],
        "explanations": [
            "The ends 'c' and 'a' differ, so no operation can be performed and length remains 2.",
            "Delete 'c' from both ends -> 'abaaba', delete 'a' -> 'baab', delete 'b' -> 'aa', delete 'a' -> empty string of length 0.",
            "Delete 'aa' and 'a' -> 'bccabb', then delete 'b' and 'bb' -> 'cca' of length 3.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumLength",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        left, right = 0, len(s) - 1
        while left < right and s[left] == s[right]:
            ch = s[left]
            while left <= right and s[left] == ch:
                left += 1
            while left <= right and s[right] == ch:
                right -= 1
        return right - left + 1""",
        "java": """        int left = 0, right = s.length() - 1;
        while (left < right && s.charAt(left) == s.charAt(right)) {
            char ch = s.charAt(left);
            while (left <= right && s.charAt(left) == ch) {
                left++;
            }
            while (left <= right && s.charAt(right) == ch) {
                right--;
            }
        }
        return right - left + 1;""",
        "visible": [
            {"s": "ca"},
            {"s": "cabaabac"},
            {"s": "aabccabba"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "aaa"},
            {"s": "aba"},
            {"s": "abccba"},
            {"s": "abcba"},
            {"s": "bbbbbbbbbbbbbbbbbbbbbbbbbbbabbbbbbbbbbbbbbbccbcbcbccbbabbb"},
            {"s": "a" * 500 + "b" * 300 + "c" * 400 + "b" * 200 + "a" * 600},
            {"s": "ab" * 1000 + "c" + "ba" * 1000},
        ],
    },
    {
        "slug": "24-reverse-vowels-of-a-string",
        "title": "Reverse Vowels of a String",
        "difficulty": "Easy",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Apple", "Bloomberg"],
        "desc": "Given a string `s`, reverse only all the vowels in the string and return the resulting string. The vowels are `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`, and they can appear in both lowercase and uppercase more than once.",
        "cons": [
            "1 <= s.length <= 3 * 10^5",
            "s consists of printable ASCII characters.",
        ],
        "hints": [
            "Convert `s` into a mutable character array and place converging pointers `left = 0` and `right = n - 1`.",
            "Advance `left` until it points to a vowel, decrement `right` until it points to a vowel, swap the two characters, and move both pointers inward.",
        ],
        "explanations": [
            "The vowels in 'IceCreAm' are I, e, e, A; reversing them produces 'AceCreIm'.",
            "The vowels in 'leetcode' are e, e, o, e; reversing them produces 'leotcede'.",
            "The vowels in 'hello' are e and o; swapping them yields 'holle'.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "reverseVowels",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        vowels = set("aeiouAEIOU")
        arr = list(s)
        left, right = 0, len(arr) - 1
        while left < right:
            while left < right and arr[left] not in vowels:
                left += 1
            while left < right and arr[right] not in vowels:
                right -= 1
            if left < right:
                arr[left], arr[right] = arr[right], arr[left]
                left += 1
                right -= 1
        return "".join(arr)""",
        "java": """        char[] arr = s.toCharArray();
        int left = 0, right = arr.length - 1;
        while (left < right) {
            while (left < right && !isVowel(arr[left])) {
                left++;
            }
            while (left < right && !isVowel(arr[right])) {
                right--;
            }
            if (left < right) {
                char tmp = arr[left];
                arr[left++] = arr[right];
                arr[right--] = tmp;
            }
        }
        return new String(arr);
    }

    private boolean isVowel(char c) {
        return c == 'a' || c == 'e' || c == 'i' || c == 'o' || c == 'u'
                || c == 'A' || c == 'E' || c == 'I' || c == 'O' || c == 'U';""",
        "visible": [
            {"s": "IceCreAm"},
            {"s": "leetcode"},
            {"s": "hello"},
        ],
        "hidden": [
            {"s": "z"},
            {"s": "A"},
            {"s": "bcdfghjklmnpqrstvwxyz"},
            {"s": "aeiouAEIOU"},
            {"s": "a1!e2@i3#o4$u5%"},
            {"s": "aba"},
            {"s": "Ui"},
            {"s": _rng_str(2401, 2000, "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 ")},
            {"s": _rng_str(2402, 5000, "aeiouAEIOUbcdfg")},
        ],
    },
    {
        "slug": "25-count-pairs-whose-sum-is-less-than-target",
        "title": "Count Pairs Whose Sum Is Less Than Target",
        "difficulty": "Easy",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": "Given a 0-indexed integer array `nums` of length `n` and an integer `target`, return the number of pairs `(i, j)` where `0 <= i < j < n` and `nums[i] + nums[j] < target`.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^4 <= nums[i] <= 10^4",
            "-10^4 <= target <= 10^4",
        ],
        "hints": [
            "Sorting `nums` preserves the count of unordered index pairs whose sum is strictly less than `target`.",
            "With converging pointers `left = 0` and `right = n - 1`, if `nums[left] + nums[right] < target`, every index `k` in `[left + 1, right]` also forms a valid pair with `left`, so add `right - left` and increment `left`; otherwise decrement `right`.",
        ],
        "explanations": [
            "The 3 valid pairs are (0, 1) summing to 0, (0, 2) summing to 1, and (0, 4) summing to 0.",
            "There are 10 index pairs in [-6, 2, 5, -2, -7, -1, 3] whose sum is strictly less than -2.",
            "The smallest pair sum is 1 + 2 = 3, which is not strictly less than 3, so the count is 0.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "countPairs",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        nums.sort()
        left, right = 0, len(nums) - 1
        ans = 0
        while left < right:
            if nums[left] + nums[right] < target:
                ans += right - left
                left += 1
            else:
                right -= 1
        return ans""",
        "java": """        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        int ans = 0;
        while (left < right) {
            if (nums[left] + nums[right] < target) {
                ans += right - left;
                left++;
            } else {
                right--;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [-1, 1, 2, 3, 1], "target": 2},
            {"nums": [-6, 2, 5, -2, -7, -1, 3], "target": -2},
            {"nums": [1, 2, 3], "target": 3},
        ],
        "hidden": [
            {"nums": [5], "target": 10},
            {"nums": [1, 2], "target": 3},
            {"nums": [1, 2], "target": 4},
            {"nums": [0, 0, 0, 0, 0], "target": 1},
            {"nums": [0, 0, 0, 0, 0], "target": 0},
            {"nums": [-10000, -10000, 10000, 10000], "target": 1},
            {"nums": [-5, -5, -5, 5, 5, 5], "target": 0},
            {"nums": _rng_ints(2501, 1000, -10000, 10000), "target": 250},
            {"nums": _rng_ints(2502, 3000, -10000, 10000), "target": -1500},
        ],
    },
    {
        "slug": "26-sum-of-square-numbers",
        "title": "Sum of Square Numbers",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "LinkedIn", "Google", "Bloomberg"],
        "desc": "Given a non-negative integer `c`, decide whether there exist two non-negative integers `a` and `b` such that `a^2 + b^2 == c`. Return `true` if such integers exist, and `false` otherwise.",
        "cons": [
            "0 <= c <= 2^31 - 1",
        ],
        "hints": [
            "Any valid `a` and `b` must lie in `[0, floor(sqrt(c))]`. Place converging pointers `a = 0` and `b = floor(sqrt(c))`.",
            "Compute `a * a + b * b` using 64-bit integers to avoid 32-bit overflow when `c` is near `2^31 - 1`, incrementing `a` if the sum is too small and decrementing `b` if it is too large.",
        ],
        "explanations": [
            "1^2 + 2^2 = 1 + 4 = 5, so return true.",
            "No pair of integers squares to 3, so return false.",
            "0^2 + 2^2 = 4, so return true.",
        ],
        "time": "O(sqrt(c))",
        "space": "O(1)",
        "method": "judgeSquareSum",
        "params": [("c", "int")],
        "ret": "boolean",
        "py": """        a = 0
        b = math.isqrt(c)
        while a <= b:
            s = a * a + b * b
            if s == c:
                return True
            if s < c:
                a += 1
            else:
                b -= 1
        return False""",
        "java": """        long a = 0;
        long b = (long) Math.sqrt(c);
        while (a <= b) {
            long s = a * a + b * b;
            if (s == c) {
                return true;
            } else if (s < c) {
                a++;
            } else {
                b--;
            }
        }
        return false;""",
        "visible": [
            {"c": 5},
            {"c": 3},
            {"c": 4},
        ],
        "hidden": [
            {"c": 0},
            {"c": 1},
            {"c": 2},
            {"c": 1000000},
            {"c": 999999999},
            {"c": 2147395600},
            {"c": 2147396000},
            {"c": 2147483646},
            {"c": 2147483647},
        ],
    },
    {
        "slug": "27-number-of-subsequences-that-satisfy-given-sum",
        "title": "Number of Subsequences That Satisfy the Given Sum Condition",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "You are given an array of integers `nums` and an integer `target`. Return the number of non-empty subsequences of `nums` such that the sum of the minimum and maximum element in the subsequence is less than or equal to `target`. Since the answer may be very large, return it modulo `10^9 + 7`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^6",
            "1 <= target <= 10^6",
        ],
        "hints": [
            "Only the minimum and maximum elements of a subsequence matter, so sorting `nums` does not change the answer.",
            "Precompute powers of `2` modulo `10^9 + 7`. With converging pointers `left` and `right`, whenever `nums[left] + nums[right] <= target`, fixing `nums[left]` as the minimum lets each of the `right - left` elements in `(left, right]` be independently included or excluded, contributing `2^(right - left)` subsequences.",
        ],
        "explanations": [
            "The 4 valid subsequences are [3], [3, 5], [3, 5, 6], and [3, 6].",
            "Six non-empty subsequences have min + max <= 10: [3], [3], [3, 3], [3, 6], [3, 6], and [3, 3, 6].",
            "Out of 63 non-empty subsequences, only [6, 7] and [7] violate min + max <= 12, leaving 61 valid subsequences.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "numSubseq",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        MOD = 1_000_000_007
        nums.sort()
        n = len(nums)
        pow2 = [1] * n
        for i in range(1, n):
            pow2[i] = (pow2[i - 1] * 2) % MOD

        left, right = 0, n - 1
        ans = 0
        while left <= right:
            if nums[left] + nums[right] <= target:
                ans = (ans + pow2[right - left]) % MOD
                left += 1
            else:
                right -= 1
        return ans""",
        "java": """        final int MOD = 1_000_000_007;
        Arrays.sort(nums);
        int n = nums.length;
        int[] pow2 = new int[n];
        pow2[0] = 1;
        for (int i = 1; i < n; i++) {
            pow2[i] = (pow2[i - 1] * 2) % MOD;
        }
        int left = 0, right = n - 1;
        int ans = 0;
        while (left <= right) {
            if (nums[left] + nums[right] <= target) {
                ans = (ans + pow2[right - left]) % MOD;
                left++;
            } else {
                right--;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [3, 5, 6, 7], "target": 9},
            {"nums": [3, 3, 6, 8], "target": 10},
            {"nums": [2, 3, 3, 4, 6, 7], "target": 12},
        ],
        "hidden": [
            {"nums": [5], "target": 10},
            {"nums": [6], "target": 10},
            {"nums": [10, 20, 30], "target": 15},
            {"nums": [1, 1, 1, 1], "target": 2},
            {"nums": [1] * 50, "target": 10},
            {"nums": [5, 5, 5, 5, 5], "target": 10},
            {"nums": [14, 4, 6, 6, 20, 8, 5, 6, 8, 12, 6, 10, 14, 9, 17, 16, 9, 7, 14, 11, 14, 15, 13, 11, 10, 18, 13, 17, 17, 14, 17, 7, 9, 5, 10, 13, 8, 5, 18, 20, 7, 5, 5, 15, 19, 14], "target": 22},
            {"nums": _rng_ints(2701, 1000, 1, 500000), "target": 400000},
            {"nums": _rng_ints(2702, 3000, 1, 1000000), "target": 1000000},
        ],
    },
    {
        "slug": "28-three-sum-with-multiplicity",
        "title": "3Sum With Multiplicity",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs"],
        "desc": "Given an integer array `arr` and an integer `target`, return the number of tuples `(i, j, k)` such that `0 <= i < j < k < arr.length` and `arr[i] + arr[j] + arr[k] == target`. Since the answer can be very large, return it modulo `10^9 + 7`.",
        "cons": [
            "3 <= arr.length <= 3000",
            "0 <= arr[i] <= 100",
            "0 <= target <= 300",
        ],
        "hints": [
            "Sort `arr`, fix index `i`, and use converging pointers `left = i + 1` and `right = n - 1` to find pairs summing to `target - arr[i]`.",
            "When `arr[left] + arr[right] == rem`, handle two cases carefully: if `arr[left] != arr[right]`, multiply the duplicate run lengths at both ends; if `arr[left] == arr[right]`, add `m * (m - 1) / 2` where `m = right - left + 1` and break.",
        ],
        "explanations": [
            "Enumerating by values: (1, 2, 5) occurs 8 times, (1, 3, 4) occurs 8 times, (2, 2, 4) occurs 2 times, and (2, 3, 3) occurs 2 times, totaling 20.",
            "Choosing one 1 (2 ways) and two 2s (C(4, 2) = 6 ways) gives 2 * 6 = 12 tuples.",
            "Only the single triplet (2, 1, 3) sums to 6, returning 1.",
        ],
        "time": "O(n^2)",
        "space": "O(1)",
        "method": "threeSumMulti",
        "params": [("arr", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        MOD = 1_000_000_007
        arr.sort()
        n = len(arr)
        ans = 0
        for i in range(n - 2):
            rem = target - arr[i]
            left, right = i + 1, n - 1
            while left < right:
                s = arr[left] + arr[right]
                if s < rem:
                    left += 1
                elif s > rem:
                    right -= 1
                elif arr[left] != arr[right]:
                    lc = 1
                    while left + 1 < right and arr[left] == arr[left + 1]:
                        lc += 1
                        left += 1
                    rc = 1
                    while right - 1 > left and arr[right] == arr[right - 1]:
                        rc += 1
                        right -= 1
                    ans = (ans + lc * rc) % MOD
                    left += 1
                    right -= 1
                else:
                    m = right - left + 1
                    ans = (ans + m * (m - 1) // 2) % MOD
                    break
        return ans""",
        "java": """        final long MOD = 1_000_000_007L;
        Arrays.sort(arr);
        int n = arr.length;
        long ans = 0;
        for (int i = 0; i < n - 2; i++) {
            int rem = target - arr[i];
            int left = i + 1, right = n - 1;
            while (left < right) {
                int s = arr[left] + arr[right];
                if (s < rem) {
                    left++;
                } else if (s > rem) {
                    right--;
                } else if (arr[left] != arr[right]) {
                    long lc = 1;
                    while (left + 1 < right && arr[left] == arr[left + 1]) {
                        lc++;
                        left++;
                    }
                    long rc = 1;
                    while (right - 1 > left && arr[right] == arr[right - 1]) {
                        rc++;
                        right--;
                    }
                    ans = (ans + lc * rc) % MOD;
                    left++;
                    right--;
                } else {
                    long m = right - left + 1;
                    ans = (ans + m * (m - 1) / 2) % MOD;
                    break;
                }
            }
        }
        return (int) ans;""",
        "visible": [
            {"arr": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5], "target": 8},
            {"arr": [1, 1, 2, 2, 2, 2], "target": 5},
            {"arr": [2, 1, 3], "target": 6},
        ],
        "hidden": [
            {"arr": [0, 0, 0], "target": 0},
            {"arr": [1, 2, 3], "target": 10},
            {"arr": [100, 100, 100, 100], "target": 300},
            {"arr": [0, 2, 0, 2, 0, 2], "target": 2},
            {"arr": [5] * 300, "target": 15},
            {"arr": [0] * 2000, "target": 0},
            {"arr": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "target": 0},
            {"arr": _rng_ints(2801, 500, 0, 100), "target": 150},
            {"arr": _rng_ints(2802, 1000, 0, 100), "target": 120},
        ],
    },
    {
        "slug": "29-divide-players-into-teams-of-equal-skill",
        "title": "Divide Players Into Teams of Equal Skill",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given a positive integer array `skill` of even length `n` where `skill[i]` denotes the skill of the `i`-th player. Divide all players into `n / 2` teams of size `2` such that the total skill of every team is equal. The chemistry of a team is equal to the product of the skills of the two players on that team. Return the sum of the chemistry of all teams, or return `-1` if there is no way to divide the players into teams of equal total skill.",
        "cons": [
            "2 <= skill.length <= 10^5",
            "skill.length is even.",
            "1 <= skill[i] <= 1000",
        ],
        "hints": [
            "For every team to have the same total skill, the smallest player must be paired with the largest player, the second smallest with the second largest, and so on.",
            "Sort `skill`, set `target = skill[0] + skill[n - 1]`, and use converging pointers to verify every pair sums to `target` while accumulating the 64-bit chemistry sum.",
        ],
        "explanations": [
            "Sort to [1, 2, 3, 3, 4, 5] and form teams (1, 5), (2, 4), (3, 3) each summing to 6; chemistry sum is 5 + 8 + 9 = 22.",
            "The single team (3, 4) has chemistry 3 * 4 = 12.",
            "No pairing of [1, 1, 2, 3] produces two teams with equal total skill, so return -1.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "dividePlayers",
        "params": [("skill", "int[]")],
        "ret": "long",
        "py": """        skill.sort()
        left, right = 0, len(skill) - 1
        target = skill[left] + skill[right]
        total = 0
        while left < right:
            if skill[left] + skill[right] != target:
                return -1
            total += skill[left] * skill[right]
            left += 1
            right -= 1
        return total""",
        "java": """        Arrays.sort(skill);
        int left = 0, right = skill.length - 1;
        int target = skill[left] + skill[right];
        long total = 0;
        while (left < right) {
            if (skill[left] + skill[right] != target) {
                return -1L;
            }
            total += (long) skill[left] * skill[right];
            left++;
            right--;
        }
        return total;""",
        "visible": [
            {"skill": [3, 2, 5, 1, 3, 4]},
            {"skill": [3, 4]},
            {"skill": [1, 1, 2, 3]},
        ],
        "hidden": [
            {"skill": [5, 5, 5, 5, 5, 5]},
            {"skill": [1, 2, 2, 5]},
            {"skill": [1, 1, 4, 4]},
            {"skill": [1000, 1000, 1000, 1000]},
            {"skill": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]},
            {"skill": [2, 3, 4, 5, 6, 8]},
            {"skill": _make_equal_teams(2901, 1000, 1001)},
            {"skill": _make_equal_teams(2902, 2000, 1500)},
            {"skill": _rng_ints(2903, 2000, 1, 1000)},
        ],
    },
    {
        "slug": "30-largest-positive-integer-with-its-negative",
        "title": "Largest Positive Integer That Exists With Its Negative",
        "difficulty": "Easy",
        "subtopic": "Converging Pointers",
        "companies": ["Amazon", "Microsoft", "Google"],
        "desc": "Given an integer array `nums` that does not contain any zeros, find the largest positive integer `k` such that `-k` also exists in the array. Return the positive integer `k`, or `-1` if there is no such integer.",
        "cons": [
            "1 <= nums.length <= 1000",
            "-1000 <= nums[i] <= 1000",
            "nums[i] != 0",
        ],
        "hints": [
            "Sort `nums` so negative numbers sit at the left end and positive numbers sit at the right end.",
            "Use converging pointers `left` and `right`: if `nums[left] + nums[right] == 0`, the first match encountered is guaranteed to have the largest possible positive value `nums[right]`.",
        ],
        "explanations": [
            "Both 3 and -3 exist in [-1, 2, -3, 3], and no larger positive integer has its negative present.",
            "Both 1/-1 and 7/-7 exist; the largest is 7.",
            "No positive integer has its matching negative in the array, so return -1.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "findMaxK",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        nums.sort()
        left, right = 0, len(nums) - 1
        while left < right and nums[left] < 0 and nums[right] > 0:
            s = nums[left] + nums[right]
            if s == 0:
                return nums[right]
            if s < 0:
                left += 1
            else:
                right -= 1
        return -1""",
        "java": """        Arrays.sort(nums);
        int left = 0, right = nums.length - 1;
        while (left < right && nums[left] < 0 && nums[right] > 0) {
            int s = nums[left] + nums[right];
            if (s == 0) {
                return nums[right];
            } else if (s < 0) {
                left++;
            } else {
                right--;
            }
        }
        return -1;""",
        "visible": [
            {"nums": [-1, 2, -3, 3]},
            {"nums": [-1, 10, 6, 7, -7, 1]},
            {"nums": [-10, 8, 6, 7, -2, -3]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [-5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-1, -2, -3, -4, -5]},
            {"nums": [-1000, 1000]},
            {"nums": [-4, -4, 4, 4, -2, 2]},
            {"nums": [-999, 1000, -998, 999, -500, 500]},
            {"nums": _rng_nonzero_ints(3001, 500, -1000, 1000)},
            {"nums": _rng_nonzero_ints(3002, 1000, -1000, 1000)},
        ],
    },
    {
        "slug": "31-watering-plants-ii",
        "title": "Watering Plants II",
        "difficulty": "Medium",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": "Alice and Bob want to water `n` plants arranged in a row, where `plants[i]` is the amount of water the `i`-th plant needs. Alice starts at plant `0` moving right with a full can of `capacityA`, and Bob starts at plant `n - 1` moving left with a full can of `capacityB`. They water simultaneously: if either lacks enough water for their current plant, they refill to full capacity first. If both reach the same middle plant simultaneously, the person with more current water waters it (Alice waters it on a tie), refilling first if needed. Return the total number of times they must refill.",
        "cons": [
            "1 <= plants.length <= 10^5",
            "1 <= plants[i] <= 10^9",
            "max(plants[i]) <= capacityA, capacityB <= 10^9",
        ],
        "hints": [
            "Simulate Alice from `left = 0` moving right and Bob from `right = n - 1` moving left while `left < right`, tracking their current water levels `waterA` and `waterB`.",
            "After the loop, if `left == right`, the person with `max(waterA, waterB)` handles the middle plant, requiring one additional refill if and only if `max(waterA, waterB) < plants[left]`.",
        ],
        "explanations": [
            "Alice waters plant 0 (3 left) and plant 1 (1 left). Bob waters plant 3 (2 left), refills for plant 2 (2 left). Total refills: 1.",
            "Alice waters plant 0 (1 left) and refills for plant 1. Bob waters plant 3 (1 left) and refills for plant 2. Total refills: 2.",
            "Both meet at plant 0; Alice has more water (10 >= 5) and waters it without refilling, so total refills is 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumRefill",
        "params": [("plants", "int[]"), ("capacityA", "int"), ("capacityB", "int")],
        "ret": "int",
        "py": """        left, right = 0, len(plants) - 1
        water_a, water_b = capacityA, capacityB
        refills = 0
        while left < right:
            if water_a < plants[left]:
                refills += 1
                water_a = capacityA
            water_a -= plants[left]
            left += 1

            if water_b < plants[right]:
                refills += 1
                water_b = capacityB
            water_b -= plants[right]
            right -= 1

        if left == right and max(water_a, water_b) < plants[left]:
            refills += 1
        return refills""",
        "java": """        int left = 0, right = plants.length - 1;
        int waterA = capacityA, waterB = capacityB;
        int refills = 0;
        while (left < right) {
            if (waterA < plants[left]) {
                refills++;
                waterA = capacityA;
            }
            waterA -= plants[left++];

            if (waterB < plants[right]) {
                refills++;
                waterB = capacityB;
            }
            waterB -= plants[right--];
        }
        if (left == right && Math.max(waterA, waterB) < plants[left]) {
            refills++;
        }
        return refills;""",
        "visible": [
            {"plants": [2, 2, 3, 3], "capacityA": 5, "capacityB": 5},
            {"plants": [2, 2, 3, 3], "capacityA": 3, "capacityB": 4},
            {"plants": [5], "capacityA": 10, "capacityB": 8},
        ],
        "hidden": [
            {"plants": [5], "capacityA": 5, "capacityB": 5},
            {"plants": [1, 2, 4, 4, 5], "capacityA": 6, "capacityB": 5},
            {"plants": [2, 2, 5, 2, 2], "capacityA": 5, "capacityB": 5},
            {"plants": [1, 5, 1], "capacityA": 4, "capacityB": 6},
            {"plants": [1, 5, 1], "capacityA": 6, "capacityB": 4},
            {"plants": [10, 10, 10, 10, 10, 10], "capacityA": 10, "capacityB": 10},
            {"plants": [1000000000, 1000000000, 1000000000], "capacityA": 1000000000, "capacityB": 1000000000},
            {"plants": _rng_ints(3101, 2000, 1, 500), "capacityA": 1200, "capacityB": 1500},
            {"plants": _rng_ints(3102, 4000, 1, 1000), "capacityA": 1000, "capacityB": 2500},
        ],
    },
    {
        "slug": "32-maximum-score-of-a-good-subarray",
        "title": "Maximum Score of a Good Subarray",
        "difficulty": "Hard",
        "subtopic": "Converging Pointers",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "You are given an array of positive integers `nums` (0-indexed) and an integer `k`. The score of a subarray `(i, j)` (`i <= j`) is defined as `min(nums[i], nums[i + 1], ..., nums[j]) * (j - i + 1)`. A good subarray is a subarray that contains index `k`, meaning `i <= k <= j`. Return the maximum possible score of a good subarray.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 2 * 10^4",
            "0 <= k < nums.length",
        ],
        "hints": [
            "Start with the single-element window `[k, k]` and expand outward one step at a time until covering the whole array.",
            "At each step, greedily expand toward whichever neighbor (`nums[left - 1]` or `nums[right + 1]`) is larger so that the window minimum stays as high as possible for every window length.",
        ],
        "explanations": [
            "The optimal good subarray is indices [1..5] = [4, 3, 7, 4, 5], with score min(4, 3, 7, 4, 5) * 5 = 3 * 5 = 15.",
            "The optimal good subarray is indices [0..4] = [5, 5, 4, 5, 4], with score 4 * 5 = 20.",
            "With a single element at index 0, the only good subarray is [10] with score 10.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maximumScore",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        left = right = k
        cur_min = nums[k]
        best = cur_min
        while left > 0 or right < n - 1:
            if left == 0:
                right += 1
                if nums[right] < cur_min:
                    cur_min = nums[right]
            elif right == n - 1:
                left -= 1
                if nums[left] < cur_min:
                    cur_min = nums[left]
            elif nums[left - 1] >= nums[right + 1]:
                left -= 1
                if nums[left] < cur_min:
                    cur_min = nums[left]
            else:
                right += 1
                if nums[right] < cur_min:
                    cur_min = nums[right]
            score = cur_min * (right - left + 1)
            if score > best:
                best = score
        return best""",
        "java": """        int n = nums.length;
        int left = k, right = k;
        int curMin = nums[k];
        int best = curMin;
        while (left > 0 || right < n - 1) {
            if (left == 0) {
                right++;
                if (nums[right] < curMin) curMin = nums[right];
            } else if (right == n - 1) {
                left--;
                if (nums[left] < curMin) curMin = nums[left];
            } else if (nums[left - 1] >= nums[right + 1]) {
                left--;
                if (nums[left] < curMin) curMin = nums[left];
            } else {
                right++;
                if (nums[right] < curMin) curMin = nums[right];
            }
            int score = curMin * (right - left + 1);
            if (score > best) best = score;
        }
        return best;""",
        "visible": [
            {"nums": [1, 4, 3, 7, 4, 5], "k": 3},
            {"nums": [5, 5, 4, 5, 4, 1, 1, 1], "k": 0},
            {"nums": [10], "k": 0},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5], "k": 4},
            {"nums": [5, 4, 3, 2, 1], "k": 0},
            {"nums": [7, 7, 7, 7, 7], "k": 2},
            {"nums": [1, 1, 100, 1, 1], "k": 2},
            {"nums": [10, 9, 1, 9, 10], "k": 2},
            {"nums": [20000, 20000, 20000, 20000], "k": 1},
            {"nums": [6569, 9667, 3148, 7698, 1622, 2194, 793, 9041, 1670, 1872], "k": 5},
            {"nums": _rng_ints(3201, 2000, 1, 20000), "k": 1000},
            {"nums": _rng_ints(3202, 4000, 1, 20000), "k": 1500},
        ],
    },
    # ------------------------------------------------------------------
    # 33-44: Trailing Pointers
    # ------------------------------------------------------------------
    {
        "slug": "33-subsequence-with-minimum-score",
        "title": "Subsequence With the Minimum Score",
        "difficulty": "Hard",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": "You are given two strings `s` and `t`. You may remove any number of characters from `t`. The score is `0` if no characters are removed; otherwise, let `left` be the minimum index and `right` be the maximum index among the removed characters in `t`, and the score is `right - left + 1`. Return the minimum possible score to make the remaining string `t` a subsequence of `s`.",
        "cons": [
            "1 <= s.length, t.length <= 10^5",
            "s and t consist of lowercase English letters.",
        ],
        "hints": [
            "Because the score depends only on the span `[left, right]` of removed indices, removing every character in `[left, right]` is optimal and leaves a prefix `t[:left]` plus a suffix `t[right + 1:]`.",
            "Precompute for every position `i` in `s` the longest suffix `t[suf[i]:]` that is a subsequence of `s[i:]`, then sweep `i` from left to right matching the longest prefix `t[:j]` of `s[:i + 1]` and minimize `max(0, suf[i + 1] - j)`.",
        ],
        "explanations": [
            "Removing index 1 ('z') from 'bzaa' leaves 'baa', which is a subsequence of 'abacaba', giving score 1 - 1 + 1 = 1.",
            "No character of 'xyz' appears in 'cde', so all 3 characters must be removed for score 3.",
            "'ace' is already a subsequence of 'abcde', so 0 characters need to be removed.",
        ],
        "time": "O(n + m)",
        "space": "O(n)",
        "method": "minimumScore",
        "params": [("s", "String"), ("t", "String")],
        "ret": "int",
        "py": """        n, m = len(s), len(t)
        suf = [m] * (n + 1)
        j = m - 1
        for i in range(n - 1, -1, -1):
            if j >= 0 and s[i] == t[j]:
                j -= 1
            suf[i] = j + 1

        ans = suf[0]
        if ans == 0:
            return 0
        j = 0
        for i in range(n):
            if j < m and s[i] == t[j]:
                j += 1
            gap = suf[i + 1] - j
            if gap <= 0:
                return 0
            if gap < ans:
                ans = gap
        return ans""",
        "java": """        int n = s.length(), m = t.length();
        int[] suf = new int[n + 1];
        suf[n] = m;
        int j = m - 1;
        for (int i = n - 1; i >= 0; i--) {
            if (j >= 0 && s.charAt(i) == t.charAt(j)) {
                j--;
            }
            suf[i] = j + 1;
        }
        int ans = suf[0];
        if (ans == 0) return 0;
        j = 0;
        for (int i = 0; i < n; i++) {
            if (j < m && s.charAt(i) == t.charAt(j)) {
                j++;
            }
            int gap = suf[i + 1] - j;
            if (gap <= 0) return 0;
            if (gap < ans) ans = gap;
        }
        return ans;""",
        "visible": [
            {"s": "abacaba", "t": "bzaa"},
            {"s": "cde", "t": "xyz"},
            {"s": "abcde", "t": "ace"},
        ],
        "hidden": [
            {"s": "a", "t": "a"},
            {"s": "a", "t": "b"},
            {"s": "aa", "t": "aaa"},
            {"s": "ab", "t": "a"},
            {"s": "eeecaeecdeeadcdbcaa", "t": "edecabe"},
            {"s": "gbjbacdiiiecgceeafqqqqqqqqqqqqqqqqq", "t": "abcdefghijkl"},
            {"s": "abcde", "t": "axxxxe"},
            {"s": _make_subseq_pair(3301, 2000, 1000, "abcdef")[0], "t": _make_subseq_pair(3301, 2000, 1000, "abcdef")[1]},
            {"s": _make_subseq_pair(3302, 4000, 2000, "abcdefghij")[0], "t": _make_subseq_pair(3302, 4000, 2000, "abcdefghij")[1]},
        ],
    },
    {
        "slug": "34-long-pressed-name",
        "title": "Long Pressed Name",
        "difficulty": "Easy",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": "Your friend is typing their `name` into a keyboard. Sometimes, when typing a character, the key might get long-pressed and the character will be typed 1 or more times. Examine the `typed` characters of the keyboard and return `true` if it is possible that `typed` was produced from `name` with some characters possibly long-pressed, and `false` otherwise.",
        "cons": [
            "1 <= name.length, typed.length <= 1000",
            "name and typed consist of only lowercase English letters.",
        ],
        "hints": [
            "Advance pointer `j` through `typed` and trailing pointer `i` through `name`: when `name[i] == typed[j]`, advance both pointers.",
            "When they do not match, `typed[j]` is only valid as a long press if `j > 0` and `typed[j] == typed[j - 1]`; at the end, `i` must have reached `len(name)`.",
        ],
        "explanations": [
            "Characters 'a' and 'e' in 'alex' were long-pressed to produce 'aaleex'.",
            "'e' must appear twice in 'saeed', but 'ssaaedd' only contains one 'e'.",
            "Every character group in 'leelee' is matched with at least as many repetitions in 'lleeelee'.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "isLongPressedName",
        "params": [("name", "String"), ("typed", "String")],
        "ret": "boolean",
        "py": """        i = 0
        j = 0
        n, m = len(name), len(typed)
        while j < m:
            if i < n and name[i] == typed[j]:
                i += 1
                j += 1
            elif j > 0 and typed[j] == typed[j - 1]:
                j += 1
            else:
                return False
        return i == n""",
        "java": """        int i = 0, j = 0;
        int n = name.length(), m = typed.length();
        while (j < m) {
            if (i < n && name.charAt(i) == typed.charAt(j)) {
                i++;
                j++;
            } else if (j > 0 && typed.charAt(j) == typed.charAt(j - 1)) {
                j++;
            } else {
                return false;
            }
        }
        return i == n;""",
        "visible": [
            {"name": "alex", "typed": "aaleex"},
            {"name": "saeed", "typed": "ssaaedd"},
            {"name": "leelee", "typed": "lleeelee"},
        ],
        "hidden": [
            {"name": "a", "typed": "a"},
            {"name": "a", "typed": "b"},
            {"name": "a", "typed": "ba"},
            {"name": "alex", "typed": "aaleexa"},
            {"name": "alex", "typed": "alexxxx"},
            {"name": "aabb", "typed": "aab"},
            {"name": "vtkgn", "typed": "vttkgnn"},
            {"name": "abcde" * 100, "typed": "".join(c * 2 for c in "abcde" * 100)},
            {"name": "a" * 500 + "b" * 500, "typed": "a" * 500 + "b" * 499},
        ],
    },
    {
        "slug": "35-find-the-distance-value-between-two-arrays",
        "title": "Find the Distance Value Between Two Arrays",
        "difficulty": "Easy",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Google", "Uber"],
        "desc": "Given two integer arrays `arr1` and `arr2`, and an integer `d`, return the distance value between the two arrays. The distance value is defined as the number of elements `arr1[i]` such that there is no element `arr2[j]` satisfying `|arr1[i] - arr2[j]| <= d`.",
        "cons": [
            "1 <= arr1.length, arr2.length <= 10^4",
            "-10^4 <= arr1[i], arr2[j] <= 10^4",
            "0 <= d <= 10^4",
        ],
        "hints": [
            "Sort both `arr1` and `arr2` so you can sweep `arr1` with a monotonic trailing pointer `j` over `arr2`.",
            "For each `x` in `arr1`, advance `j` while `arr2[j] < x - d`; then `x` has no close neighbor in `arr2` if and only if `j == len(arr2)` or `arr2[j] > x + d`.",
        ],
        "explanations": [
            "4 and 5 have no element in [10, 9, 1, 8] within distance 2, while 8 is within distance 2 of 8, 9, and 10, so the count is 2.",
            "Elements 1 and 2 have no element in arr2 within distance 3, while 3 and 4 are within 3 of 6, giving 2.",
            "Only 100 is strictly more than distance 6 away from every element in arr2, giving 1.",
        ],
        "time": "O(n log n + m log m)",
        "space": "O(1)",
        "method": "findTheDistanceValue",
        "params": [("arr1", "int[]"), ("arr2", "int[]"), ("d", "int")],
        "ret": "int",
        "py": """        arr1.sort()
        arr2.sort()
        j = 0
        m = len(arr2)
        ans = 0
        for x in arr1:
            while j < m and arr2[j] < x - d:
                j += 1
            if j == m or arr2[j] > x + d:
                ans += 1
        return ans""",
        "java": """        Arrays.sort(arr1);
        Arrays.sort(arr2);
        int j = 0, m = arr2.length, ans = 0;
        for (int x : arr1) {
            while (j < m && arr2[j] < x - d) {
                j++;
            }
            if (j == m || arr2[j] > x + d) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"arr1": [4, 5, 8], "arr2": [10, 9, 1, 8], "d": 2},
            {"arr1": [1, 4, 2, 3], "arr2": [-4, -3, 6, 10, 20, 30], "d": 3},
            {"arr1": [2, 1, 100, 3], "arr2": [-5, -2, 10, -3, 7], "d": 6},
        ],
        "hidden": [
            {"arr1": [1, 2, 3, 4], "arr2": [2, 4, 6], "d": 0},
            {"arr1": [5], "arr2": [5], "d": 0},
            {"arr1": [5], "arr2": [10], "d": 4},
            {"arr1": [5], "arr2": [10], "d": 5},
            {"arr1": [-10, -5, 0, 5, 10], "arr2": [-7, 7], "d": 2},
            {"arr1": [1, 1, 1, 1], "arr2": [10, 10], "d": 5},
            {"arr1": [1, 2, 3], "arr2": [2], "d": 10},
            {"arr1": _rng_ints(3501, 1000, -10000, 10000), "arr2": _rng_ints(3502, 1000, -10000, 10000), "d": 25},
            {"arr1": _rng_ints(3503, 2500, -10000, 10000), "arr2": _rng_ints(3504, 2500, -10000, 10000), "d": 10},
        ],
    },
    {
        "slug": "36-next-greater-element-iii",
        "title": "Next Greater Element III",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Meta", "Google", "Bloomberg", "Microsoft"],
        "desc": "Given a positive 32-bit integer `n`, find the smallest integer that has the exact same decimal digits as `n` and is strictly greater in value than `n`. If no such integer exists, or if the resulting integer does not fit in a 32-bit signed integer (`<= 2^31 - 1`), return `-1`.",
        "cons": [
            "1 <= n <= 2^31 - 1",
        ],
        "hints": [
            "Treat the decimal digits of `n` as an array and compute its next lexicographical permutation.",
            "Scan from right to left to find the first dip `digits[i] < digits[i + 1]`, swap `digits[i]` with the rightmost digit `digits[j] > digits[i]`, reverse the suffix `digits[i + 1:]`, and verify the parsed result does not exceed `2^31 - 1`.",
        ],
        "explanations": [
            "Swapping the digits of 12 yields 21, the next greater integer.",
            "The digits of 21 are already in non-increasing order, so no greater permutation exists.",
            "The next permutation of digits in 230241 is 230412.",
        ],
        "time": "O(log n)",
        "space": "O(log n)",
        "method": "nextGreaterElement",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        digits = list(str(n))
        i = len(digits) - 2
        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1
        if i < 0:
            return -1
        j = len(digits) - 1
        while digits[j] <= digits[i]:
            j -= 1
        digits[i], digits[j] = digits[j], digits[i]
        left, right = i + 1, len(digits) - 1
        while left < right:
            digits[left], digits[right] = digits[right], digits[left]
            left += 1
            right -= 1
        val = int("".join(digits))
        return val if val <= 2147483647 else -1""",
        "java": """        char[] digits = Integer.toString(n).toCharArray();
        int i = digits.length - 2;
        while (i >= 0 && digits[i] >= digits[i + 1]) {
            i--;
        }
        if (i < 0) return -1;
        int j = digits.length - 1;
        while (digits[j] <= digits[i]) {
            j--;
        }
        char tmp = digits[i];
        digits[i] = digits[j];
        digits[j] = tmp;
        int left = i + 1, right = digits.length - 1;
        while (left < right) {
            tmp = digits[left];
            digits[left++] = digits[right];
            digits[right--] = tmp;
        }
        long val = Long.parseLong(new String(digits));
        return val <= Integer.MAX_VALUE ? (int) val : -1;""",
        "visible": [
            {"n": 12},
            {"n": 21},
            {"n": 230241},
        ],
        "hidden": [
            {"n": 7},
            {"n": 1111},
            {"n": 101},
            {"n": 12443322},
            {"n": 12222333},
            {"n": 1999999999},
            {"n": 2147483476},
            {"n": 2147483486},
            {"n": 2147483647},
        ],
    },
    {
        "slug": "37-swap-adjacent-in-lr-string",
        "title": "Swap Adjacent in LR String",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": "In a string composed of `'L'`, `'R'`, and `'X'` characters, a move consists of either replacing one occurrence of `\"XL\"` with `\"LX\"`, or replacing one occurrence of `\"RX\"` with `\"XR\"`. Given two strings `start` and `result` of equal length, return `true` if and only if there exists a sequence of moves to transform `start` into `result`.",
        "cons": [
            "1 <= start.length <= 10^4",
            "start.length == result.length",
            "Both start and result consist only of 'L', 'R', and 'X'.",
        ],
        "hints": [
            "Notice that `'L'` can only move left through `'X'`s, `'R'` can only move right through `'X'`s, and `'L'` and `'R'` can never cross one another.",
            "Advance two trailing pointers `i` and `j` skipping `'X'` in `start` and `result`: the corresponding non-`'X'` characters must match, with `i >= j` for `'L'` and `i <= j` for `'R'`.",
        ],
        "explanations": [
            "Each 'R' shifts right and each 'L' shifts left through 'X's without crossing, so 'RXXLRXRXL' transforms into 'XRLXXRRLX'.",
            "'X' and 'L' have different counts of non-'X' characters, so transformation is impossible.",
            "A single move replaces 'XL' with 'LX'.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "canTransform",
        "params": [("start", "String"), ("result", "String")],
        "ret": "boolean",
        "py": """        n = len(start)
        i = j = 0
        while i < n or j < n:
            while i < n and start[i] == "X":
                i += 1
            while j < n and result[j] == "X":
                j += 1
            if i == n or j == n:
                return i == n and j == n
            if start[i] != result[j]:
                return False
            if start[i] == "L" and i < j:
                return False
            if start[i] == "R" and i > j:
                return False
            i += 1
            j += 1
        return True""",
        "java": """        int n = start.length();
        int i = 0, j = 0;
        while (i < n || j < n) {
            while (i < n && start.charAt(i) == 'X') i++;
            while (j < n && result.charAt(j) == 'X') j++;
            if (i == n || j == n) {
                return i == n && j == n;
            }
            char c = start.charAt(i);
            if (c != result.charAt(j)) return false;
            if (c == 'L' && i < j) return false;
            if (c == 'R' && i > j) return false;
            i++;
            j++;
        }
        return true;""",
        "visible": [
            {"start": "RXXLRXRXL", "result": "XRLXXRRLX"},
            {"start": "X", "result": "L"},
            {"start": "XL", "result": "LX"},
        ],
        "hidden": [
            {"start": "LX", "result": "XL"},
            {"start": "RX", "result": "XR"},
            {"start": "XR", "result": "RX"},
            {"start": "RL", "result": "LR"},
            {"start": "XXXX", "result": "XXXX"},
            {"start": "LXXLXRLXXL", "result": "XLLXRXLXLX"},
            {"start": "RXLXRXL", "result": "RXLXRXL"},
            {"start": _lr_valid_2000[0], "result": _lr_valid_2000[1]},
            {"start": _lr_invalid_3000[0], "result": _lr_invalid_3000[1]},
        ],
    },
    {
        "slug": "38-move-pieces-to-obtain-a-string",
        "title": "Move Pieces to Obtain a String",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": "You are given two strings `start` and `target`, both of length `n`, consisting only of the characters `'L'`, `'R'`, and `'_'`. The characters `'L'` and `'R'` represent pieces where `'L'` can move one position to the left only if there is a blank space `'_'` directly to its left, and `'R'` can move one position to the right only if there is a blank space `'_'` directly to its right. Return `true` if it is possible to obtain `target` from `start` after any number of moves, and `false` otherwise.",
        "cons": [
            "1 <= start.length <= 10^5",
            "start.length == target.length",
            "Both start and target consist only of 'L', 'R', and '_'.",
        ],
        "hints": [
            "Pieces cannot pass through one another, so the sequence of `'L'` and `'R'` characters after stripping `'_'` must be identical in `start` and `target`.",
            "Use two pointers `i` and `j` skipping `'_'` in `start` and `target`: every matched `'L'` requires `i >= j` and every matched `'R'` requires `i <= j`.",
        ],
        "explanations": [
            "Move the 'L' piece to index 0 and both 'R' pieces to the rightmost indices to obtain 'L______RR'.",
            "'R' and 'L' cannot cross each other to reverse their order, so return false.",
            "'R' can only move right, never left from index 1 to index 0, so return false.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "canChange",
        "params": [("start", "String"), ("target", "String")],
        "ret": "boolean",
        "py": """        n = len(start)
        i = j = 0
        while i < n or j < n:
            while i < n and start[i] == "_":
                i += 1
            while j < n and target[j] == "_":
                j += 1
            if i == n or j == n:
                return i == n and j == n
            if start[i] != target[j]:
                return False
            if start[i] == "L" and i < j:
                return False
            if start[i] == "R" and i > j:
                return False
            i += 1
            j += 1
        return True""",
        "java": """        int n = start.length();
        int i = 0, j = 0;
        while (i < n || j < n) {
            while (i < n && start.charAt(i) == '_') i++;
            while (j < n && target.charAt(j) == '_') j++;
            if (i == n || j == n) {
                return i == n && j == n;
            }
            char c = start.charAt(i);
            if (c != target.charAt(j)) return false;
            if (c == 'L' && i < j) return false;
            if (c == 'R' && i > j) return false;
            i++;
            j++;
        }
        return true;""",
        "visible": [
            {"start": "_L__R__R_", "target": "L______RR"},
            {"start": "R_L_", "target": "__LR"},
            {"start": "_R", "target": "R_"},
        ],
        "hidden": [
            {"start": "_", "target": "_"},
            {"start": "_L", "target": "L_"},
            {"start": "L_", "target": "_L"},
            {"start": "R_", "target": "_R"},
            {"start": "__L", "target": "L__"},
            {"start": "L_R", "target": "L__"},
            {"start": "R__L", "target": "_LR_"},
            {"start": _mp_valid_2500[0], "target": _mp_valid_2500[1]},
            {"start": _mp_invalid_4000[0], "target": _mp_invalid_4000[1]},
        ],
    },
    {
        "slug": "39-expressive-words",
        "title": "Expressive Words",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": "Sometimes people repeat letters to express extra feeling, such as `\"hello\" -> \"heeellooo\"`. In these strings, groups of adjacent identical characters can be extended by adding more of the same character so that the final group has length `3` or more. Given a target string `s` and an array of query strings `words`, return the number of query strings that are stretchy to `s` (can be made equal to `s` by any number of such extensions).",
        "cons": [
            "1 <= s.length <= 100",
            "1 <= words.length <= 100",
            "1 <= words[i].length <= 100",
            "s and words[i] consist of lowercase English letters.",
        ],
        "hints": [
            "Compare `s` and each candidate word group-by-group using two trailing pointers `i` and `j`.",
            "For each corresponding run of identical characters with lengths `c1` in `s` and `c2` in `word`, the run is valid if and only if `c1 == c2` or (`c1 > c2` and `c1 >= 3`).",
        ],
        "explanations": [
            "Only 'hello' stretches to 'heeellooo' ('e'->'eee', 'o'->'ooo'); 'helo' fails because 'll' in 's' has length 2 < 3.",
            "All 3 words ('zzyy', 'zy', 'zyy') can extend their 'z' group to 5 and 'y' group to 5.",
            "'abc' is missing the trailing 'd' group, so 0 words are stretchy.",
        ],
        "time": "O(W * (|s| + L))",
        "space": "O(1)",
        "method": "expressiveWords",
        "params": [("s", "String"), ("words", "String[]")],
        "ret": "int",
        "py": """        def stretchy(w: str) -> bool:
            i = j = 0
            n, m = len(s), len(w)
            while i < n and j < m:
                if s[i] != w[j]:
                    return False
                i0 = i
                while i < n and s[i] == s[i0]:
                    i += 1
                j0 = j
                while j < m and w[j] == w[j0]:
                    j += 1
                c1, c2 = i - i0, j - j0
                if c1 < c2 or (c1 > c2 and c1 < 3):
                    return False
            return i == n and j == m

        return sum(1 for w in words if stretchy(w))""",
        "java": """        int ans = 0;
        for (String w : words) {
            if (isStretchy(s, w)) ans++;
        }
        return ans;
    }

    private boolean isStretchy(String s, String w) {
        int i = 0, j = 0;
        int n = s.length(), m = w.length();
        while (i < n && j < m) {
            if (s.charAt(i) != w.charAt(j)) return false;
            int i0 = i;
            while (i < n && s.charAt(i) == s.charAt(i0)) i++;
            int j0 = j;
            while (j < m && w.charAt(j) == w.charAt(j0)) j++;
            int c1 = i - i0, c2 = j - j0;
            if (c1 < c2 || (c1 > c2 && c1 < 3)) return false;
        }
        return i == n && j == m;""",
        "visible": [
            {"s": "heeellooo", "words": ["hello", "hi", "helo"]},
            {"s": "zzzzzyyyyy", "words": ["zzyy", "zy", "zyy"]},
            {"s": "abcd", "words": ["abc"]},
        ],
        "hidden": [
            {"s": "heelloo", "words": ["hello", "heelloo", "heelo"]},
            {"s": "aaa", "words": ["a", "aa", "aaa", "aaaa"]},
            {"s": "aa", "words": ["a", "aa", "aaa"]},
            {"s": "a", "words": ["a", "b", "aa"]},
            {"s": "dddiiiinnssssssoooo", "words": ["dinnssoo", "ddinso", "ddiinnso", "ddiinnssoo", "ddiinso", "dinsoo", "ddiinsso", "dinssoo", "dinso"]},
            {"s": "sass", "words": ["sa"]},
            {"s": "abbbccddd", "words": ["abccdd", "abccd", "abbccddd", "abbbccddd", "abcdd"]},
            {"s": "aaa" * 10 + "bb" + "ccc" * 10, "words": ["a" * 10 + "bb" + "c" * 10, "a" + "bb" + "c", "a" + "b" + "c"] * 30},
            {"s": "a" * 50 + "b" * 50, "words": ["a" * k + "b" * (51 - k) for k in range(1, 51)]},
        ],
    },
    {
        "slug": "40-longest-uncommon-subsequence-ii",
        "title": "Longest Uncommon Subsequence II",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": "Given an array of strings `strs`, return the length of the longest uncommon subsequence between them. An uncommon subsequence between an array of strings is a string that is a subsequence of one string in `strs` but is not a subsequence of any other string in `strs`. If no uncommon subsequence exists, return `-1`.",
        "cons": [
            "2 <= strs.length <= 50",
            "1 <= strs[i].length <= 10",
            "strs[i] consists of lowercase English letters.",
        ],
        "hints": [
            "If any subsequence of `strs[i]` is uncommon, then the entire string `strs[i]` is also uncommon and at least as long.",
            "Sort `strs` by length descending (or check every string) and test whether `strs[i]` is a subsequence of any other `strs[j]` (`j != i`) using a two-pointer subsequence check.",
        ],
        "explanations": [
            "Each string of length 3 is not a subsequence of any other string, so the longest uncommon subsequence has length 3.",
            "Both 'aaa' strings match each other and 'aa' is a subsequence of 'aaa', so no uncommon subsequence exists.",
            "'aabbcc' appears twice, but 'cb' is not a subsequence of 'aabbcc', giving length 2.",
        ],
        "time": "O(n^2 * L)",
        "space": "O(1)",
        "method": "findLUSlength",
        "params": [("strs", "String[]")],
        "ret": "int",
        "py": """        def is_subseq(a: str, b: str) -> bool:
            if len(a) > len(b):
                return False
            i = 0
            for ch in b:
                if i < len(a) and a[i] == ch:
                    i += 1
            return i == len(a)

        ans = -1
        n = len(strs)
        for i in range(n):
            if len(strs[i]) <= ans:
                continue
            uncommon = True
            for j in range(n):
                if i != j and is_subseq(strs[i], strs[j]):
                    uncommon = False
                    break
            if uncommon:
                ans = len(strs[i])
        return ans""",
        "java": """        int ans = -1;
        int n = strs.length;
        for (int i = 0; i < n; i++) {
            if (strs[i].length() <= ans) continue;
            boolean uncommon = true;
            for (int j = 0; j < n; j++) {
                if (i != j && isSubseq(strs[i], strs[j])) {
                    uncommon = false;
                    break;
                }
            }
            if (uncommon) {
                ans = strs[i].length();
            }
        }
        return ans;
    }

    private boolean isSubseq(String a, String b) {
        if (a.length() > b.length()) return false;
        int i = 0;
        for (int j = 0; j < b.length() && i < a.length(); j++) {
            if (a.charAt(i) == b.charAt(j)) i++;
        }
        return i == a.length();""",
        "visible": [
            {"strs": ["aba", "cdc", "eae"]},
            {"strs": ["aaa", "aaa", "aa"]},
            {"strs": ["aabbcc", "aabbcc", "cb"]},
        ],
        "hidden": [
            {"strs": ["aabbcc", "aabbcc", "c"]},
            {"strs": ["abcd", "abcd", "ab", "xyz"]},
            {"strs": ["a", "b", "c", "d"]},
            {"strs": ["x", "x", "x"]},
            {"strs": ["a", "ab", "abc", "abcd"]},
            {"strs": ["abcd", "abcd", "abc", "ab", "a"]},
            {"strs": ["aabbcc", "aabbcc", "bc", "bcc", "aabbccc"]},
            {"strs": ["abcde", "abcde", "acdf", "bcde", "abce", "xyz", "xyz", "pqrst", "pqrst", "z"]},
            {"strs": [_rng_str(4000 + i, (i % 10) + 1, "abcde") for i in range(50)]},
        ],
    },
    {
        "slug": "41-append-characters-to-string-to-make-subsequence",
        "title": "Append Characters to String to Make Subsequence",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given two strings `s` and `t` consisting only of lowercase English letters. Return the minimum number of characters that need to be appended to the end of `s` so that `t` becomes a subsequence of `s`.",
        "cons": [
            "1 <= s.length, t.length <= 10^5",
            "s and t consist only of lowercase English letters.",
        ],
        "hints": [
            "Greedily match the longest possible prefix of `t` as a subsequence of `s` using two pointers `i` and `j`.",
            "Every remaining unmatched character in `t[j:]` must be appended to `s`, so the answer is `len(t) - j`.",
        ],
        "explanations": [
            "'co' already appears as a subsequence of 'coaching'; appending 'ding' (4 characters) completes 'coding'.",
            "'a' is already a subsequence of 'abcde', so 0 characters are needed.",
            "None of 'abcde' matches 'z', so all 5 characters must be appended.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "appendCharacters",
        "params": [("s", "String"), ("t", "String")],
        "ret": "int",
        "py": """        i = j = 0
        n, m = len(s), len(t)
        while i < n and j < m:
            if s[i] == t[j]:
                j += 1
            i += 1
        return m - j""",
        "java": """        int i = 0, j = 0;
        int n = s.length(), m = t.length();
        while (i < n && j < m) {
            if (s.charAt(i) == t.charAt(j)) {
                j++;
            }
            i++;
        }
        return m - j;""",
        "visible": [
            {"s": "coaching", "t": "coding"},
            {"s": "abcde", "t": "a"},
            {"s": "z", "t": "abcde"},
        ],
        "hidden": [
            {"s": "a", "t": "a"},
            {"s": "a", "t": "b"},
            {"s": "abcdef", "t": "abcdef"},
            {"s": "aaa", "t": "aaaaa"},
            {"s": "axbxcxdxe", "t": "abcde"},
            {"s": "zzzzzz", "t": "abcdef"},
            {"s": "abacabadaba", "t": "aabbccd"},
            {"s": _rng_str(4101, 2500, "abcdefgh"), "t": _rng_str(4102, 1500, "abcdefgh")},
            {"s": _rng_str(4103, 5000, "abcde"), "t": _rng_str(4104, 2500, "abcde")},
        ],
    },
    {
        "slug": "42-make-string-a-subsequence-using-cyclic-increments",
        "title": "Make String a Subsequence Using Cyclic Increments",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": "You are given two 0-indexed strings `str1` and `str2` consisting of lowercase English letters. In a single operation, you can choose any subset of indices in `str1` and cyclically increment each chosen character by `1` (`'a'` becomes `'b'`, `'b'` becomes `'c'`, ..., `'z'` becomes `'a'`). Return `true` if it is possible to make `str2` a subsequence of `str1` by performing this operation at most once, and `false` otherwise.",
        "cons": [
            "1 <= str1.length, str2.length <= 10^5",
            "str1 and str2 consist only of lowercase English letters.",
        ],
        "hints": [
            "Each index in `str1` can either stay unchanged or advance by 1 cyclically, so `str1[i]` can match `str2[j]` iff `str1[i] == str2[j]` or `(str1[i] - 'a' + 1) % 26 == str2[j] - 'a'`.",
            "Greedily match `str2` from left to right using two trailing pointers `i` and `j`, and return whether `j == len(str2)`.",
        ],
        "explanations": [
            "Incrementing index 2 ('c' -> 'd') turns 'abc' into 'abd', which contains 'ad' as a subsequence.",
            "Incrementing both characters ('z' -> 'a', 'c' -> 'd') turns 'zc' into 'ad'.",
            "Neither 'a' nor 'b' can reach 'd' in a single cyclic increment, so return false.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "canMakeSubsequence",
        "params": [("str1", "String"), ("str2", "String")],
        "ret": "boolean",
        "py": """        i = j = 0
        n, m = len(str1), len(str2)
        while i < n and j < m:
            c1 = ord(str1[i]) - 97
            c2 = ord(str2[j]) - 97
            if c1 == c2 or (c1 + 1) % 26 == c2:
                j += 1
            i += 1
        return j == m""",
        "java": """        int i = 0, j = 0;
        int n = str1.length(), m = str2.length();
        while (i < n && j < m) {
            int c1 = str1.charAt(i) - 'a';
            int c2 = str2.charAt(j) - 'a';
            if (c1 == c2 || (c1 + 1) % 26 == c2) {
                j++;
            }
            i++;
        }
        return j == m;""",
        "visible": [
            {"str1": "abc", "str2": "ad"},
            {"str1": "zc", "str2": "ad"},
            {"str1": "ab", "str2": "d"},
        ],
        "hidden": [
            {"str1": "a", "str2": "ab"},
            {"str1": "z", "str2": "a"},
            {"str1": "a", "str2": "z"},
            {"str1": "ace", "str2": "bdf"},
            {"str1": "a", "str2": "c"},
            {"str1": "zzzzz", "str2": "azaza"},
            {"str1": "dm", "str2": "e"},
            {"str1": _cyc_true_3000[0], "str2": _cyc_true_3000[1]},
            {"str1": _rng_str(4202, 4000, "abcdefghij"), "str2": _rng_str(4203, 1500, "abcdefghij")},
        ],
    },
    {
        "slug": "43-maximum-matching-of-players-with-trainers",
        "title": "Maximum Matching of Players With Trainers",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given a 0-indexed integer array `players`, where `players[i]` represents the ability of the `i`-th player, and a 0-indexed integer array `trainers`, where `trainers[j]` represents the training capacity of the `j`-th trainer. The `i`-th player can match with the `j`-th trainer if `players[i] <= trainers[j]`. Each player can be matched with at most one trainer and each trainer can be matched with at most one player. Return the maximum number of matchings possible.",
        "cons": [
            "1 <= players.length, trainers.length <= 10^5",
            "1 <= players[i], trainers[j] <= 10^9",
        ],
        "hints": [
            "Sort both `players` and `trainers` in non-decreasing order.",
            "Use two pointers `i` and `j`: greedily match the weakest unmatched player with the weakest available trainer whose capacity is at least `players[i]`.",
        ],
        "explanations": [
            "Player 4 matches trainer 5 and player 7 matches trainer 8, giving 2 matchings.",
            "Only one trainer is available (capacity 10), so at most 1 player can be matched.",
            "Every player exceeds every trainer's capacity, so 0 matchings are possible.",
        ],
        "time": "O(n log n + m log m)",
        "space": "O(1)",
        "method": "matchPlayersAndTrainers",
        "params": [("players", "int[]"), ("trainers", "int[]")],
        "ret": "int",
        "py": """        players.sort()
        trainers.sort()
        i = j = 0
        n, m = len(players), len(trainers)
        while i < n and j < m:
            if players[i] <= trainers[j]:
                i += 1
            j += 1
        return i""",
        "java": """        Arrays.sort(players);
        Arrays.sort(trainers);
        int i = 0, j = 0;
        int n = players.length, m = trainers.length;
        while (i < n && j < m) {
            if (players[i] <= trainers[j]) {
                i++;
            }
            j++;
        }
        return i;""",
        "visible": [
            {"players": [4, 7, 9], "trainers": [8, 2, 5, 8]},
            {"players": [1, 1, 1], "trainers": [10]},
            {"players": [5, 6, 7], "trainers": [1, 2, 3]},
        ],
        "hidden": [
            {"players": [5], "trainers": [5]},
            {"players": [6], "trainers": [5]},
            {"players": [1, 2, 3, 4], "trainers": [1, 2, 3, 4]},
            {"players": [10, 20, 30], "trainers": [1, 2, 3, 10, 20, 30, 40]},
            {"players": [1, 2, 3, 4, 5, 6], "trainers": [2, 4]},
            {"players": [1000000000, 999999999, 1], "trainers": [1000000000, 1]},
            {"players": [5, 5, 5, 5], "trainers": [4, 5, 5, 6]},
            {"players": _rng_ints(4301, 2000, 1, 100000), "trainers": _rng_ints(4302, 2000, 1, 100000)},
            {"players": _rng_ints(4303, 2500, 1, 1000000000), "trainers": _rng_ints(4304, 2200, 1, 1000000000)},
        ],
    },
    {
        "slug": "44-most-profit-assigning-work",
        "title": "Most Profit Assigning Work",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Google", "Bloomberg", "Uber"],
        "desc": "You have `n` jobs and `m` workers. You are given three integer arrays `difficulty`, `profit`, and `worker` where `difficulty[i]` and `profit[i]` are the difficulty and profit of the `i`-th job, and `worker[j]` is the ability of the `j`-th worker (meaning the `j`-th worker can only complete a job with difficulty at most `worker[j]`). Every worker can be assigned at most one job, but one job can be completed multiple times. Return the maximum total profit achievable after assigning the workers to the jobs.",
        "cons": [
            "1 <= difficulty.length == profit.length <= 10^4",
            "1 <= worker.length <= 10^4",
            "1 <= difficulty[i], profit[i], worker[j] <= 10^5",
        ],
        "hints": [
            "Pair each job's `(difficulty[i], profit[i])`, sort jobs by difficulty ascending, and sort `worker` ascending.",
            "Sweep through sorted workers while advancing a trailing pointer `j` through all jobs with `difficulty <= w`, maintaining the running maximum profit seen so far.",
        ],
        "explanations": [
            "Workers [4, 5, 6, 7] take jobs of profit [20, 20, 30, 30], giving a total profit of 100.",
            "All workers have ability below the minimum job difficulty (47), so total profit is 0.",
            "Workers 92, 85, 84, and 82 each take the job with difficulty 47 and profit 81, while worker 10 earns 0; 4 * 81 = 324.",
        ],
        "time": "O(n log n + m log m)",
        "space": "O(n)",
        "method": "maxProfitAssignment",
        "params": [("difficulty", "int[]"), ("profit", "int[]"), ("worker", "int[]")],
        "ret": "int",
        "py": """        jobs = sorted(zip(difficulty, profit))
        worker.sort()
        total = 0
        best = 0
        j = 0
        n = len(jobs)
        for w in worker:
            while j < n and jobs[j][0] <= w:
                if jobs[j][1] > best:
                    best = jobs[j][1]
                j += 1
            total += best
        return total""",
        "java": """        int n = difficulty.length;
        int[][] jobs = new int[n][2];
        for (int i = 0; i < n; i++) {
            jobs[i][0] = difficulty[i];
            jobs[i][1] = profit[i];
        }
        Arrays.sort(jobs, (a, b) -> Integer.compare(a[0], b[0]));
        Arrays.sort(worker);
        int total = 0, best = 0, j = 0;
        for (int w : worker) {
            while (j < n && jobs[j][0] <= w) {
                if (jobs[j][1] > best) best = jobs[j][1];
                j++;
            }
            total += best;
        }
        return total;""",
        "visible": [
            {"difficulty": [2, 4, 6, 8, 10], "profit": [10, 20, 30, 40, 50], "worker": [4, 5, 6, 7]},
            {"difficulty": [85, 47, 57], "profit": [24, 66, 99], "worker": [40, 25, 25]},
            {"difficulty": [68, 35, 52, 47, 86], "profit": [67, 17, 1, 81, 3], "worker": [92, 10, 85, 84, 82]},
        ],
        "hidden": [
            {"difficulty": [5], "profit": [100], "worker": [5]},
            {"difficulty": [5], "profit": [100], "worker": [4]},
            {"difficulty": [10, 20, 30], "profit": [100, 50, 10], "worker": [30, 20, 10]},
            {"difficulty": [5, 5, 5, 10], "profit": [10, 50, 30, 40], "worker": [5, 10, 15]},
            {"difficulty": [1, 2, 3, 4, 5], "profit": [5, 4, 3, 2, 1], "worker": [5, 5, 5, 5]},
            {"difficulty": [100, 10, 50, 20], "profit": [1, 200, 50, 150], "worker": [5, 10, 25, 100]},
            {"difficulty": [100000, 1], "profit": [100000, 100000], "worker": [1, 100000]},
            {
                "difficulty": _rng_ints(4401, 1500, 1, 100000),
                "profit": _rng_ints(4402, 1500, 1, 100000),
                "worker": _rng_ints(4403, 1500, 1, 100000),
            },
            {
                "difficulty": _rng_ints(4404, 3000, 1, 100000),
                "profit": _rng_ints(4405, 3000, 1, 100000),
                "worker": _rng_ints(4406, 3000, 1, 100000),
            },
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(17, 45))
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

    print(f"Generated {len(TASKS)} two-pointers problems (17-44) cleanly.")


if __name__ == "__main__":
    main()
