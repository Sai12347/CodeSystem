#!/usr/bin/env python3
"""Generate sliding-window problems 73-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "sliding-window"

ALLOWED_SUBTOPICS = {
    "Fixed Window",
    "Dynamic Window",
    "At Most K Elements",
    "Substring Frequency",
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


def _rand_ints(n: int, lo: int, hi: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_str(n: int, alphabet: str, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


def _rand_runs_str(num_runs: int, alphabet: str, max_run: int, seed: int) -> str:
    rng = random.Random(seed)
    parts: list[str] = []
    prev = ""
    for _ in range(num_runs):
        ch = rng.choice(alphabet)
        while len(alphabet) > 1 and ch == prev:
            ch = rng.choice(alphabet)
        prev = ch
        parts.append(ch * rng.randint(1, max_run))
    return "".join(parts)


TASKS = [
    # -----------------------------------------------------------------------
    # 73. Longest Subarray Within Cost Budget
    # -----------------------------------------------------------------------
    {
        "slug": "73-max-consecutive-trues-with-budget",
        "title": "Longest Subarray Within Cost Budget",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given an integer array `cost` of non-negative integers and a non-negative integer `maxCost`. "
            "Return the maximum length of a contiguous subarray of `cost` whose sum of elements is less than or equal to `maxCost`. "
            "If no non-empty subarray has sum at most `maxCost`, return `0`."
        ),
        "cons": [
            "1 <= cost.length <= 10^5",
            "0 <= cost[i] <= 10^4",
            "0 <= maxCost <= 10^9",
        ],
        "hints": [
            "Because every element in `cost` is non-negative, expanding the right end of a window never decreases its sum and shrinking the left end never increases it.",
            "Maintain a sliding window `[left..right]` with its running sum; whenever the sum exceeds `maxCost`, advance `left` until the sum is back within budget.",
        ],
        "explanations": [
            "The subarray [1, 0, 1, 1, 0] (indices 2..6) has sum 3 <= 4 and length 5, which is maximum.",
            "Every single element exceeds maxCost = 4, so no valid non-empty subarray exists and the answer is 0.",
            "The subarray [1, 2, 1] has sum 4 <= 4 and length 3.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestWithinBudget",
        "params": [("cost", "int[]"), ("maxCost", "int")],
        "ret": "int",
        "py": """        left = 0
        cur = 0
        ans = 0
        for right, c in enumerate(cost):
            cur += c
            while cur > maxCost:
                cur -= cost[left]
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans""",
        "java": """        int left = 0;
        long cur = 0;
        int ans = 0;
        for (int right = 0; right < cost.length; right++) {
            cur += cost[right];
            while (cur > maxCost) {
                cur -= cost[left++];
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;""",
        "visible": [
            {"cost": [1, 2, 1, 0, 1, 1, 0], "maxCost": 4},
            {"cost": [5, 6, 7], "maxCost": 4},
            {"cost": [3, 1, 2, 1], "maxCost": 4},
        ],
        "hidden": [
            {"cost": [0], "maxCost": 0},
            {"cost": [5], "maxCost": 5},
            {"cost": [6], "maxCost": 5},
            {"cost": [0, 0, 0, 0, 0], "maxCost": 0},
            {"cost": [10, 0, 0, 0, 10, 0, 0], "maxCost": 0},
            {"cost": [1, 1, 1, 1, 1, 1], "maxCost": 100},
            {"cost": [10000, 10000, 10000, 10000], "maxCost": 25000},
            {"cost": [4, 3, 2, 1, 5, 1, 1, 1, 1, 2], "maxCost": 6},
            {"cost": _rand_ints(2500, 0, 200, 7301), "maxCost": 3500},
        ],
    },
    # -----------------------------------------------------------------------
    # 74. Count Subarrays With At Least K Distinct Integers
    # -----------------------------------------------------------------------
    {
        "slug": "74-count-subarrays-with-at-least-k-distinct",
        "title": "Count Subarrays With At Least K Distinct Integers",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`. "
            "Return the total number of contiguous subarrays of `nums` that contain at least `k` distinct integers."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Once a window `[left..right]` contains at least `k` distinct integers, every extension `[left..r]` for `r >= right` also has at least `k` distinct integers.",
            "Maintain a frequency map over `[left..right]`; while `distinct >= k`, add `n - right` to the answer and shrink from `left`.",
        ],
        "explanations": [
            "Out of 15 total subarrays, only the 5 single-element subarrays have fewer than 2 distinct integers, leaving 10 valid subarrays.",
            "The array has only 1 distinct integer (1), so 0 subarrays have at least 2 distinct integers.",
            "Only the entire array [1, 2, 3] contains 3 distinct integers.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countAtLeastKDistinct",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        freq = {}
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            while len(freq) >= k:
                ans += n - right
                lx = nums[left]
                freq[lx] -= 1
                if freq[lx] == 0:
                    del freq[lx]
                left += 1
        return ans""",
        "java": """        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            freq.merge(nums[right], 1, Integer::sum);
            while (freq.size() >= k) {
                ans += n - right;
                int lx = nums[left++];
                int c = freq.get(lx) - 1;
                if (c == 0) {
                    freq.remove(lx);
                } else {
                    freq.put(lx, c);
                }
            }
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                if len(seen) >= k:
                    ans += n - j
                    break
        return ans""",
        "visible": [
            {"nums": [1, 2, 1, 2, 3], "k": 2},
            {"nums": [1, 1, 1, 1], "k": 2},
            {"nums": [1, 2, 3], "k": 3},
        ],
        "hidden": [
            {"nums": [5], "k": 1},
            {"nums": [5], "k": 2},
            {"nums": [1, 2, 3, 4], "k": 1},
            {"nums": [1, 2, 3, 4], "k": 5},
            {"nums": [-1000000000, 0, 1000000000, -1000000000], "k": 3},
            {"nums": [2, 2, 1, 1, 3, 3, 2], "k": 3},
            {"nums": [1, 2, 1, 3, 4, 2, 3], "k": 4},
            {"nums": [7, 7, 7, 8, 7, 7, 7], "k": 2},
            {"nums": _rand_ints(1200, -25, 25, 7401), "k": 10},
        ],
    },
    # -----------------------------------------------------------------------
    # 75. Shortest Subarray With At Least K Distinct Elements
    # -----------------------------------------------------------------------
    {
        "slug": "75-shortest-subarray-with-k-distinct-elements",
        "title": "Shortest Subarray With At Least K Distinct Elements",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Microsoft", "Uber"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`. "
            "Return the minimum length of a contiguous subarray of `nums` that contains at least `k` distinct elements. "
            "If no such subarray exists, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Use a sliding window `[left..right]` with a hash map of element frequencies inside the window.",
            "Whenever the number of distinct elements in the window reaches `k`, update the minimum length and shrink from `left` while maintaining at least `k` distinct elements.",
        ],
        "explanations": [
            "The subarrays [2, 3, 1] and [3, 1, 4] each contain 3 distinct elements with minimum length 3.",
            "Only 1 distinct element (4) appears in nums, so reaching k = 2 is impossible and we return -1.",
            "The subarray [1, 3, 4, 2] has 4 distinct elements and length 4, which is the shortest possible.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "shortestWithKDistinct",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        freq = {}
        left = 0
        ans = n + 1
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            while len(freq) >= k:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lx = nums[left]
                freq[lx] -= 1
                if freq[lx] == 0:
                    del freq[lx]
                left += 1
        return ans if ans <= n else -1""",
        "java": """        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            freq.merge(nums[right], 1, Integer::sum);
            while (freq.size() >= k) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lx = nums[left++];
                int c = freq.get(lx) - 1;
                if (c == 0) {
                    freq.remove(lx);
                } else {
                    freq.put(lx, c);
                }
            }
        }
        return ans <= n ? ans : -1;""",
        "visible": [
            {"nums": [1, 2, 2, 3, 1, 4], "k": 3},
            {"nums": [4, 4, 4], "k": 2},
            {"nums": [1, 2, 1, 3, 4, 2, 3], "k": 4},
        ],
        "hidden": [
            {"nums": [9], "k": 1},
            {"nums": [9], "k": 2},
            {"nums": [1, 1, 1, 2, 2, 2, 3], "k": 3},
            {"nums": [-5, -5, 0, -5, 5], "k": 3},
            {"nums": [10, 20, 30, 40], "k": 1},
            {"nums": [10, 20, 30, 40], "k": 4},
            {"nums": [10, 20, 30, 40], "k": 5},
            {"nums": [1, 2, 1, 1, 1, 2, 3, 2, 1], "k": 3},
            {"nums": _rand_ints(2500, -40, 40, 7501), "k": 20},
        ],
    },
    # -----------------------------------------------------------------------
    # 76. Longest Substring With At Most K Vowels
    # -----------------------------------------------------------------------
    {
        "slug": "76-longest-substring-at-most-k-vowels",
        "title": "Longest Substring With At Most K Vowels",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Apple", "Salesforce"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and a non-negative integer `k`. "
            "Return the length of the longest contiguous substring of `s` that contains at most `k` vowels (`'a'`, `'e'`, `'i'`, `'o'`, `'u'`). "
            "If no non-empty substring satisfies the condition, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "0 <= k <= s.length",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` along with the count of vowels currently inside it.",
            "Whenever the vowel count exceeds `k`, increment `left` and decrement the count if `s[left]` was a vowel.",
        ],
        "explanations": [
            "Substrings like \"abci\", \"bcii\", and \"idef\" each have 2 vowels and length 4, which is the longest possible.",
            "Every character in \"aeiou\" is a vowel, so no non-empty substring has at most 0 vowels.",
            "\"rhythm\" has 0 vowels, so the entire string of length 6 is valid.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestAtMostKVowels",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        vowels_set = set("aeiou")
        left = 0
        vowels = 0
        ans = 0
        for right, ch in enumerate(s):
            if ch in vowels_set:
                vowels += 1
            while vowels > k:
                if s[left] in vowels_set:
                    vowels -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans""",
        "java": """        int left = 0;
        int vowels = 0;
        int ans = 0;
        for (int right = 0; right < s.length(); right++) {
            char ch = s.charAt(right);
            if (ch == 'a' || ch == 'e' || ch == 'i' || ch == 'o' || ch == 'u') {
                vowels++;
            }
            while (vowels > k) {
                char lch = s.charAt(left++);
                if (lch == 'a' || lch == 'e' || lch == 'i' || lch == 'o' || lch == 'u') {
                    vowels--;
                }
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;""",
        "visible": [
            {"s": "abciiidef", "k": 2},
            {"s": "aeiou", "k": 0},
            {"s": "rhythm", "k": 1},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "b", "k": 0},
            {"s": "aeiouaeiou", "k": 3},
            {"s": "bcdfgaeioubcdfg", "k": 0},
            {"s": "bcdfgaeioubcdfg", "k": 5},
            {"s": "leetcode", "k": 2},
            {"s": "programminginterview", "k": 4},
            {"s": "eaio" * 5 + "bcdfg", "k": 2},
            {"s": _rand_str(2500, "abcdefghijklmnopqrstuvwxyz", 7601), "k": 35},
        ],
    },
    # -----------------------------------------------------------------------
    # 77. Count Substrings That Satisfy K-Constraint
    # -----------------------------------------------------------------------
    {
        "slug": "77-count-substrings-that-satisfy-k-constraint",
        "title": "Count Substrings That Satisfy K-Constraint",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Adobe"],
        "desc": (
            "You are given a binary string `s` (consisting only of `'0'` and `'1'`) and a positive integer `k`. "
            "A non-empty substring satisfies the k-constraint if it contains at most `k` `'0'` characters OR at most `k` `'1'` characters (or both). "
            "Return the total number of non-empty contiguous substrings of `s` that satisfy the k-constraint."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= s.length",
            "s[i] is either '0' or '1'.",
        ],
        "hints": [
            "A window violates the k-constraint if and only if BOTH its count of `'0'`s AND its count of `'1'`s exceed `k`.",
            "Advance `right` across `s` and shrink `left` while `zeros > k && ones > k`; then all `right - left + 1` substrings ending at `right` are valid.",
        ],
        "explanations": [
            "Out of 15 total substrings, only \"1010\", \"0101\", and \"10101\" have more than 1 zero and more than 1 one, leaving 12 valid substrings.",
            "Out of 28 total substrings, only \"101010\", \"010101\", and \"1010101\" have at least 3 zeros and 3 ones, leaving 25 valid substrings.",
            "Every one of the 15 substrings has 0 zeros <= 1, so all 15 satisfy the k-constraint.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countKConstraintSubstrings",
        "params": [("s", "String"), ("k", "int")],
        "ret": "long",
        "py": """        left = 0
        zeros = 0
        ones = 0
        ans = 0
        for right, ch in enumerate(s):
            if ch == '0':
                zeros += 1
            else:
                ones += 1
            while zeros > k and ones > k:
                if s[left] == '0':
                    zeros -= 1
                else:
                    ones -= 1
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        int left = 0;
        int zeros = 0;
        int ones = 0;
        long ans = 0;
        for (int right = 0; right < s.length(); right++) {
            if (s.charAt(right) == '0') {
                zeros++;
            } else {
                ones++;
            }
            while (zeros > k && ones > k) {
                if (s.charAt(left++) == '0') {
                    zeros--;
                } else {
                    ones--;
                }
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"s": "10101", "k": 1},
            {"s": "1010101", "k": 2},
            {"s": "11111", "k": 1},
        ],
        "hidden": [
            {"s": "0", "k": 1},
            {"s": "01", "k": 1},
            {"s": "000000", "k": 1},
            {"s": "0011", "k": 1},
            {"s": "00110011", "k": 2},
            {"s": "10010110", "k": 1},
            {"s": "10010110", "k": 3},
            {"s": "01" * 20, "k": 5},
            {"s": _rand_str(2500, "01", 7701), "k": 25},
        ],
    },
    # -----------------------------------------------------------------------
    # 78. Maximum Number of Robots Within Budget
    # -----------------------------------------------------------------------
    {
        "slug": "78-maximum-number-of-robots-within-budget",
        "title": "Maximum Number of Robots Within Budget",
        "difficulty": "Hard",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "You have `n` robots indexed `0` through `n - 1`. You are given two integer arrays `chargeTimes` and `runningCosts` "
            "of length `n`, and a non-negative `long` integer `budget`. The total cost of running `k` consecutive robots from index `l` to `r` "
            "(`k = r - l + 1`) is `max(chargeTimes[l..r]) + k * sum(runningCosts[l..r])`. "
            "Return the maximum number of consecutive robots you can run such that the total cost does not exceed `budget`. "
            "If no single robot fits within `budget`, return `0`."
        ),
        "cons": [
            "1 <= chargeTimes.length == runningCosts.length <= 5 * 10^4",
            "1 <= chargeTimes[i], runningCosts[i] <= 10^5",
            "0 <= budget <= 10^15",
        ],
        "hints": [
            "Because all charge times and running costs are positive, shrinking a window from the left can only reduce its total cost, enabling a two-pointer sliding window.",
            "Maintain a monotonic decreasing deque of indices to query `max(chargeTimes[left..right])` in O(1) amortized time alongside the running sum of `runningCosts`.",
        ],
        "explanations": [
            "Running robots 0..2 gives max(3, 6, 1) + 3 * (2 + 1 + 3) = 6 + 18 = 24 <= 25, so 3 consecutive robots can run.",
            "Every single robot costs at least 20 (11+10=21, 12+8=20, 19+7=26), exceeding budget 19, so return 0.",
            "All 4 robots together cost max(1, 2, 3, 4) + 4 * 4 = 20 <= 20, so return 4.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maximumRobots",
        "params": [("chargeTimes", "int[]"), ("runningCosts", "int[]"), ("budget", "long")],
        "ret": "int",
        "py": """        dq = deque()
        left = 0
        run_sum = 0
        ans = 0
        for right in range(len(chargeTimes)):
            while dq and chargeTimes[dq[-1]] <= chargeTimes[right]:
                dq.pop()
            dq.append(right)
            run_sum += runningCosts[right]
            while left <= right and chargeTimes[dq[0]] + (right - left + 1) * run_sum > budget:
                run_sum -= runningCosts[left]
                if dq[0] == left:
                    dq.popleft()
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans""",
        "java": """        int n = chargeTimes.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        int left = 0;
        long runSum = 0;
        int ans = 0;
        for (int right = 0; right < n; right++) {
            while (head < tail && chargeTimes[dq[tail - 1]] <= chargeTimes[right]) {
                tail--;
            }
            dq[tail++] = right;
            runSum += runningCosts[right];
            while (left <= right && (long) chargeTimes[dq[head]] + (long) (right - left + 1) * runSum > budget) {
                runSum -= runningCosts[left];
                if (dq[head] == left) {
                    head++;
                }
                left++;
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;""",
        "brute": """        n = len(chargeTimes)
        ans = 0
        for l in range(n):
            mx = 0
            s = 0
            for r in range(l, n):
                if chargeTimes[r] > mx:
                    mx = chargeTimes[r]
                s += runningCosts[r]
                if mx + (r - l + 1) * s <= budget:
                    if r - l + 1 > ans:
                        ans = r - l + 1
                else:
                    break
        return ans""",
        "visible": [
            {"chargeTimes": [3, 6, 1, 3, 4], "runningCosts": [2, 1, 3, 4, 5], "budget": 25},
            {"chargeTimes": [11, 12, 19], "runningCosts": [10, 8, 7], "budget": 19},
            {"chargeTimes": [1, 2, 3, 4], "runningCosts": [1, 1, 1, 1], "budget": 20},
        ],
        "hidden": [
            {"chargeTimes": [5], "runningCosts": [5], "budget": 10},
            {"chargeTimes": [5], "runningCosts": [5], "budget": 9},
            {"chargeTimes": [10, 1, 1, 1, 10], "runningCosts": [10, 1, 1, 1, 10], "budget": 10},
            {"chargeTimes": [100000, 100000, 100000], "runningCosts": [100000, 100000, 100000], "budget": 1000000},
            {"chargeTimes": [100000, 100000, 100000], "runningCosts": [100000, 100000, 100000], "budget": 999999},
            {"chargeTimes": [8, 76, 74, 9, 75, 71, 71, 42, 15, 58, 88, 38, 56, 59, 10, 11],
             "runningCosts": [1, 92, 41, 63, 22, 37, 37, 8, 68, 97, 39, 59, 45, 50, 29, 37], "budget": 412},
            {"chargeTimes": [1, 100, 1, 1, 1, 1, 1], "runningCosts": [1, 1, 1, 1, 1, 1, 1], "budget": 26},
            {"chargeTimes": [5, 4, 3, 2, 1], "runningCosts": [1, 2, 3, 4, 5], "budget": 0},
            {"chargeTimes": _rand_ints(1200, 1, 5000, 7801), "runningCosts": _rand_ints(1200, 1, 500, 7802), "budget": 250000},
        ],
    },
    # -----------------------------------------------------------------------
    # 79. Take K of Each Character From Left and Right
    # -----------------------------------------------------------------------
    {
        "slug": "79-take-k-of-each-character-from-left-and-right",
        "title": "Take K of Each Character From Left and Right",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Meta", "Microsoft", "Amazon"],
        "desc": (
            "You are given a string `s` consisting only of the characters `'a'`, `'b'`, and `'c'`, and a non-negative integer `k`. "
            "Each minute, you may take either the leftmost character or the rightmost character from `s`. "
            "Return the minimum number of minutes needed to collect at least `k` occurrences of each of `'a'`, `'b'`, and `'c'`, "
            "or return `-1` if it is not possible."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of the characters 'a', 'b', and 'c'.",
            "0 <= k <= s.length",
        ],
        "hints": [
            "Taking a prefix and a suffix of `s` is equivalent to leaving a single contiguous middle subarray untouched.",
            "Minimize the taken length by finding the longest middle window containing at most `total[c] - k` copies of each character `c`.",
        ],
        "explanations": [
            "Take 3 characters from the left (\"aab\") and 5 from the right (\"caabc\") for 8 minutes total, collecting 4 'a', 2 'b', and 2 'c'.",
            "The string \"a\" has zero 'b' and 'c' characters, so collecting 1 of each is impossible (-1).",
            "Since k = 0, no characters need to be taken and the answer is 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "takeCharacters",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        total = [0, 0, 0]
        for ch in s:
            total[ord(ch) - 97] += 1
        if total[0] < k or total[1] < k or total[2] < k:
            return -1
        limits = [total[0] - k, total[1] - k, total[2] - k]
        cur = [0, 0, 0]
        left = 0
        best_mid = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cur[idx] += 1
            while cur[idx] > limits[idx]:
                cur[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > best_mid:
                best_mid = right - left + 1
        return len(s) - best_mid""",
        "java": """        int n = s.length();
        int[] total = new int[3];
        for (int i = 0; i < n; i++) {
            total[s.charAt(i) - 'a']++;
        }
        if (total[0] < k || total[1] < k || total[2] < k) {
            return -1;
        }
        int[] limits = {total[0] - k, total[1] - k, total[2] - k};
        int[] cur = new int[3];
        int left = 0;
        int bestMid = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            cur[idx]++;
            while (cur[idx] > limits[idx]) {
                cur[s.charAt(left++) - 'a']--;
            }
            if (right - left + 1 > bestMid) {
                bestMid = right - left + 1;
            }
        }
        return n - bestMid;""",
        "brute": """        n = len(s)
        if k == 0:
            return 0
        pref = [[0, 0, 0] for _ in range(n + 1)]
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i][:]
            pref[i + 1][ord(ch) - 97] += 1
        tot = pref[n]
        if tot[0] < k or tot[1] < k or tot[2] < k:
            return -1
        ans = n
        for i in range(n + 1):
            for j in range(i, n + 1):
                if (tot[0] - (pref[j][0] - pref[i][0]) >= k
                        and tot[1] - (pref[j][1] - pref[i][1]) >= k
                        and tot[2] - (pref[j][2] - pref[i][2]) >= k):
                    taken = n - (j - i)
                    if taken < ans:
                        ans = taken
        return ans""",
        "visible": [
            {"s": "aabaaaacaabc", "k": 2},
            {"s": "a", "k": 1},
            {"s": "abc", "k": 0},
        ],
        "hidden": [
            {"s": "abc", "k": 1},
            {"s": "abc", "k": 2},
            {"s": "cba", "k": 1},
            {"s": "ccbabcc", "k": 1},
            {"s": "aaabbbccc", "k": 3},
            {"s": "abcaaaaabc", "k": 1},
            {"s": "bcca", "k": 1},
            {"s": "aabbcc" * 4, "k": 5},
            {"s": _rand_str(1200, "abc", 7901), "k": 180},
        ],
    },
    # -----------------------------------------------------------------------
    # 80. Substrings of Size Three with Distinct Characters
    # -----------------------------------------------------------------------
    {
        "slug": "80-substrings-of-size-three-with-distinct-characters",
        "title": "Substrings of Size Three with Distinct Characters",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Google", "Apple"],
        "desc": (
            "A string is called good if there are no repeated characters in it. "
            "Given a string `s` consisting of lowercase English letters, return the number of good contiguous substrings of `s` of length `3`. "
            "Note that multiple occurrences of the same substring at different starting positions are counted separately."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Slide a fixed window of size 3 across `s` from index `0` to `s.length - 3`.",
            "A 3-character window `[i..i+2]` has all distinct characters if and only if `s[i] != s[i+1]`, `s[i] != s[i+2]`, and `s[i+1] != s[i+2]`.",
        ],
        "explanations": [
            "Length-3 substrings are \"xyz\", \"yzz\", \"zza\", \"zaz\"; only \"xyz\" has 3 distinct characters.",
            "The 4 good length-3 substrings are \"abc\", \"bca\", \"cab\", and \"abc\" (counted twice at different positions).",
            "\"ab\" has length 2 < 3, so there are 0 substrings of length 3.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countGoodSubstrings",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        ans = 0
        for i in range(len(s) - 2):
            a, b, c = s[i], s[i + 1], s[i + 2]
            if a != b and a != c and b != c:
                ans += 1
        return ans""",
        "java": """        int ans = 0;
        for (int i = 0; i <= s.length() - 3; i++) {
            char a = s.charAt(i);
            char b = s.charAt(i + 1);
            char c = s.charAt(i + 2);
            if (a != b && a != c && b != c) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "xyzzaz"},
            {"s": "aababcabc"},
            {"s": "ab"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aaa"},
            {"s": "abc"},
            {"s": "aba"},
            {"s": "aab"},
            {"s": "abb"},
            {"s": "abcdefg"},
            {"s": "abcbabcb"},
            {"s": _rand_str(2500, "abcdef", 8001)},
        ],
    },
    # -----------------------------------------------------------------------
    # 81. Find K-Length Substrings With No Repeated Characters
    # -----------------------------------------------------------------------
    {
        "slug": "81-find-k-length-substrings-with-no-repeated-characters",
        "title": "Find K-Length Substrings With No Repeated Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Microsoft", "Meta"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and a positive integer `k`. "
            "Return the number of contiguous substrings of `s` of length `k` that contain no repeated characters. "
            "Occurrences of identical substrings at different indices are counted separately."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "If `k > 26` or `k > s.length`, no substring of length `k` can consist of all distinct lowercase English letters.",
            "Slide a fixed window of size `k` across `s` while maintaining a 26-element frequency array and the count of distinct characters in the window.",
        ],
        "explanations": [
            "The 6 valid length-5 substrings are \"havef\", \"avefu\", \"vefun\", \"efuno\", \"etcod\", and \"tcode\".",
            "Since k = 5 exceeds the length of \"home\" (4), no valid substring exists.",
            "Every length-1 substring has no repeated characters, giving 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numKLenSubstrNoRepeats",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(s)
        if k > 26 or k > n:
            return 0
        cnt = [0] * 26
        distinct = 0
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                cnt[out] -= 1
                if cnt[out] == 0:
                    distinct -= 1
            if i >= k - 1 and distinct == k:
                ans += 1
        return ans""",
        "java": """        int n = s.length();
        if (k > 26 || k > n) {
            return 0;
        }
        int[] cnt = new int[26];
        int distinct = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                cnt[out]--;
                if (cnt[out] == 0) {
                    distinct--;
                }
            }
            if (i >= k - 1 && distinct == k) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "havefunonleetcode", "k": 5},
            {"s": "home", "k": 5},
            {"s": "aaaaa", "k": 1},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "aaaa", "k": 2},
            {"s": "abcdefghijklmnopqrstuvwxyz", "k": 26},
            {"s": "abcdefghijklmnopqrstuvwxyz" * 2, "k": 27},
            {"s": "abcdefghijklmnopqrstuvwxyz" * 2, "k": 26},
            {"s": "abacabadabacaba", "k": 3},
            {"s": "abacabadabacaba", "k": 4},
            {"s": "ababababab", "k": 2},
            {"s": _rand_str(2500, "abcdefghijkl", 8101), "k": 6},
        ],
    },
    # -----------------------------------------------------------------------
    # 82. Count Substrings Where Every Character Appears Exactly K Times
    # -----------------------------------------------------------------------
    {
        "slug": "82-count-substrings-where-every-char-appears-k-times",
        "title": "Count Substrings Where Every Character Appears Exactly K Times",
        "difficulty": "Hard",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and a positive integer `k`. "
            "Return the total number of non-empty contiguous substrings of `s` in which every character that appears in the substring occurs **exactly** `k` times."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= s.length",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "There are at most 26 distinct lowercase letters, so any valid substring with `d` distinct characters must have exact length `d * k` (`1 <= d <= 26`).",
            "For each `d` from `1` to `26` with `d * k <= s.length`, slide a fixed window of length `d * k` and count windows where exactly `d` characters have frequency `k`.",
        ],
        "explanations": [
            "Valid substrings where every occurring character appears twice are \"aa\", \"bb\", \"cc\", \"aabb\", \"bbcc\", and \"aabbcc\" (6 total).",
            "Only \"abab\" and \"baba\" have every present character appearing exactly 2 times.",
            "With k = 1, every non-empty substring of \"abc\" has each occurring character once, giving 6 substrings.",
        ],
        "time": "O(26 * n)",
        "space": "O(1)",
        "method": "countExactKFreqSubstrings",
        "params": [("s", "String"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(s)
        arr = [ord(ch) - 97 for ch in s]
        ans = 0
        for d in range(1, 27):
            w = d * k
            if w > n:
                break
            cnt = [0] * 26
            exact = 0
            for i in range(n):
                c = arr[i]
                if cnt[c] == k:
                    exact -= 1
                cnt[c] += 1
                if cnt[c] == k:
                    exact += 1
                if i >= w:
                    out = arr[i - w]
                    if cnt[out] == k:
                        exact -= 1
                    cnt[out] -= 1
                    if cnt[out] == k:
                        exact += 1
                if i >= w - 1 and exact == d:
                    ans += 1
        return ans""",
        "java": """        int n = s.length();
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) {
            arr[i] = s.charAt(i) - 'a';
        }
        long ans = 0;
        for (int d = 1; d <= 26; d++) {
            int w = d * k;
            if (w > n) {
                break;
            }
            int[] cnt = new int[26];
            int exact = 0;
            for (int i = 0; i < n; i++) {
                int c = arr[i];
                if (cnt[c] == k) {
                    exact--;
                }
                cnt[c]++;
                if (cnt[c] == k) {
                    exact++;
                }
                if (i >= w) {
                    int out = arr[i - w];
                    if (cnt[out] == k) {
                        exact--;
                    }
                    cnt[out]--;
                    if (cnt[out] == k) {
                        exact++;
                    }
                }
                if (i >= w - 1 && exact == d) {
                    ans++;
                }
            }
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            distinct = 0
            exact = 0
            for j in range(i, n):
                c = ord(s[j]) - 97
                if cnt[c] == 0:
                    distinct += 1
                if cnt[c] == k:
                    exact -= 1
                cnt[c] += 1
                if cnt[c] == k:
                    exact += 1
                if distinct == exact:
                    ans += 1
        return ans""",
        "visible": [
            {"s": "aabbcc", "k": 2},
            {"s": "ababa", "k": 2},
            {"s": "abc", "k": 1},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "aaaa", "k": 2},
            {"s": "aaaa", "k": 4},
            {"s": "ababab", "k": 1},
            {"s": "ababab", "k": 3},
            {"s": "igigee", "k": 2},
            {"s": "aaabbbccc", "k": 3},
            {"s": "abcabcabc", "k": 2},
            {"s": _rand_str(800, "abcdef", 8201), "k": 3},
        ],
    },
    # -----------------------------------------------------------------------
    # 83. Smallest Window Containing Required Character Set
    # -----------------------------------------------------------------------
    {
        "slug": "83-smallest-window-containing-required-char-set",
        "title": "Smallest Window Containing Required Character Set",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Meta", "Google", "Amazon", "LinkedIn"],
        "desc": (
            "You are given a string `s` of lowercase English letters and a string `req` of distinct lowercase English letters. "
            "Return the shortest contiguous substring of `s` that contains every character of `req` at least once. "
            "If multiple shortest substrings exist, return the one with the earliest starting index. "
            "If no such substring exists, return the empty string `\"\"`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= req.length <= 26",
            "s and req consist of lowercase English letters.",
            "All characters in req are pairwise distinct.",
        ],
        "hints": [
            "Track which required characters are present in the window `[left..right]` and maintain a counter `missing` initialized to `req.length`.",
            "Whenever `missing == 0`, update the best window strictly when `right - left + 1 < bestLen` (to preserve the earliest tie-break), then shrink from `left`.",
        ],
        "explanations": [
            "\"banc\" is the shortest substring of \"adobecodebanc\" containing 'a', 'b', and 'c'.",
            "Both \"cab\" (index 0) and \"abc\" (index 3) have minimum length 3; tie-breaking by earliest start returns \"cab\".",
            "The character 'z' never appears in \"abcdef\", so no valid window exists and we return \"\".",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "smallestWindowCharSet",
        "params": [("s", "String"), ("req", "String")],
        "ret": "String",
        "py": """        need = [False] * 26
        for ch in req:
            need[ord(ch) - 97] = True
        have = [0] * 26
        missing = len(req)
        left = 0
        best_len = len(s) + 1
        best_start = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] and have[idx] == 0:
                missing -= 1
            have[idx] += 1
            while missing == 0:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                lidx = ord(s[left]) - 97
                have[lidx] -= 1
                if need[lidx] and have[lidx] == 0:
                    missing += 1
                left += 1
        return "" if best_len > len(s) else s[best_start:best_start + best_len]""",
        "java": """        boolean[] need = new boolean[26];
        for (int i = 0; i < req.length(); i++) {
            need[req.charAt(i) - 'a'] = true;
        }
        int[] have = new int[26];
        int missing = req.length();
        int left = 0;
        int n = s.length();
        int bestLen = n + 1;
        int bestStart = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (need[idx] && have[idx] == 0) {
                missing--;
            }
            have[idx]++;
            while (missing == 0) {
                if (right - left + 1 < bestLen) {
                    bestLen = right - left + 1;
                    bestStart = left;
                }
                int lidx = s.charAt(left++) - 'a';
                have[lidx]--;
                if (need[lidx] && have[lidx] == 0) {
                    missing++;
                }
            }
        }
        return bestLen > n ? "" : s.substring(bestStart, bestStart + bestLen);""",
        "brute": """        req_set = set(req)
        n = len(s)
        best_len = n + 1
        best_start = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                if s[j] in req_set:
                    seen.add(s[j])
                if len(seen) == len(req_set):
                    if j - i + 1 < best_len:
                        best_len = j - i + 1
                        best_start = i
                    break
        return "" if best_len > n else s[best_start:best_start + best_len]""",
        "visible": [
            {"s": "adobecodebanc", "req": "abc"},
            {"s": "cababcb", "req": "abc"},
            {"s": "abcdef", "req": "az"},
        ],
        "hidden": [
            {"s": "a", "req": "a"},
            {"s": "a", "req": "b"},
            {"s": "aaabbbccc", "req": "abc"},
            {"s": "ab", "req": "abc"},
            {"s": "xyzabcxyz", "req": "yzx"},
            {"s": "bacdefcba", "req": "abc"},
            {"s": "a" * 50 + "b" + "c" * 50, "req": "abc"},
            {"s": "qwertyuiopasdfghjklzxcvbnm", "req": "azm"},
            {"s": _rand_str(1200, "abcdefghij", 8301), "req": "acegi"},
        ],
    },
    # -----------------------------------------------------------------------
    # 84. Count Substrings With K-Frequency Characters
    # -----------------------------------------------------------------------
    {
        "slug": "84-count-substrings-with-k-frequency-characters",
        "title": "Count Substrings With K-Frequency Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and a positive integer `k`. "
            "Return the total number of contiguous substrings of `s` where at least one character occurs at least `k` times."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= s.length",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "As you expand `right`, the only character whose frequency can newly reach `k` is `s[right]`.",
            "While `freq[s[right]] >= k`, every substring `[left..r]` with `r >= right` is valid, so add `n - right` to the answer and shrink from `left`.",
        ],
        "explanations": [
            "The 4 valid substrings with a character occurring at least twice are \"aba\", \"abac\", \"abacb\", and \"bacb\".",
            "With k = 1, every non-empty substring of \"abcde\" qualifies, giving 5 * 6 / 2 = 15.",
            "All characters in \"abcde\" are distinct, so no substring has a character occurring twice.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numberOfSubstrings",
        "params": [("s", "String"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(s)
        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] >= k:
                ans += n - right
                cnt[ord(s[left]) - 97] -= 1
                left += 1
        return ans""",
        "java": """        int n = s.length();
        int[] cnt = new int[26];
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            cnt[idx]++;
            while (cnt[idx] >= k) {
                ans += n - right;
                cnt[s.charAt(left++) - 'a']--;
            }
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            for j in range(i, n):
                c = ord(s[j]) - 97
                cnt[c] += 1
                if cnt[c] >= k:
                    ans += n - j
                    break
        return ans""",
        "visible": [
            {"s": "abacb", "k": 2},
            {"s": "abcde", "k": 1},
            {"s": "abcde", "k": 2},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "aaaa", "k": 2},
            {"s": "aaaa", "k": 4},
            {"s": "aabbcc", "k": 2},
            {"s": "aabbcc", "k": 3},
            {"s": "abacabad", "k": 3},
            {"s": "xyxyxyxy", "k": 3},
            {"s": "z" * 100, "k": 5},
            {"s": _rand_str(1200, "abcdefgh", 8401), "k": 4},
        ],
    },
    # -----------------------------------------------------------------------
    # 85. Smallest Window Containing All Distinct Characters
    # -----------------------------------------------------------------------
    {
        "slug": "85-shortest-substring-containing-all-unique-chars",
        "title": "Smallest Window Containing All Distinct Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given a non-empty string `s` consisting of lowercase English letters. "
            "Return the length of the shortest contiguous substring of `s` that contains every distinct character appearing anywhere in `s`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "First count the total number of distinct characters `target` present in `s`.",
            "Slide a window `[left..right]` tracking its distinct character count; whenever it equals `target`, update the minimum length and shrink from `left`.",
        ],
        "explanations": [
            "The distinct characters are {a, b, c, d}; the shortest window containing all four is \"dbca\" of length 4.",
            "The distinct characters are {a, b}; the shortest window containing both is \"ab\" of length 2.",
            "Only one distinct character ('z') exists in \"zzzz\", so a single character window of length 1 suffices.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "smallestWindowAllDistinct",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        target = len(set(s))
        cnt = [0] * 26
        distinct = 0
        left = 0
        ans = len(s)
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            while distinct == target:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lidx = ord(s[left]) - 97
                cnt[lidx] -= 1
                if cnt[lidx] == 0:
                    distinct -= 1
                left += 1
        return ans""",
        "java": """        boolean[] seen = new boolean[26];
        int target = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (!seen[idx]) {
                seen[idx] = true;
                target++;
            }
        }
        int[] cnt = new int[26];
        int distinct = 0;
        int left = 0;
        int ans = n;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            while (distinct == target) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lidx = s.charAt(left++) - 'a';
                cnt[lidx]--;
                if (cnt[lidx] == 0) {
                    distinct--;
                }
            }
        }
        return ans;""",
        "visible": [
            {"s": "aabcbcdbca"},
            {"s": "aaab"},
            {"s": "zzzz"},
        ],
        "hidden": [
            {"s": "x"},
            {"s": "abcdef"},
            {"s": "aaabbbccc"},
            {"s": "abacabadabacaba"},
            {"s": "abbbbbbbba"},
            {"s": "a" * 30 + "b" + "c" * 30 + "a"},
            {"s": "geeksgeeksfor"},
            {"s": "zyxwvutsrqponmlkjihgfedcba"},
            {"s": _rand_str(2500, "abcdefghijkl", 8501)},
        ],
    },
    # -----------------------------------------------------------------------
    # 86. Count Anagram Substrings of Pattern
    # -----------------------------------------------------------------------
    {
        "slug": "86-count-anagram-windows-in-string",
        "title": "Count Anagram Substrings of Pattern",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Meta", "Microsoft", "Oracle"],
        "desc": (
            "You are given two strings `s` and `p` consisting of lowercase English letters. "
            "Return the number of contiguous substrings of `s` that are anagrams of `p`. "
            "Two matching substrings starting at different indices are counted separately."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= p.length <= 10^5",
            "s and p consist of lowercase English letters.",
        ],
        "hints": [
            "An anagram of `p` has the exact same length `m = p.length` and the exact same 26-letter frequency vector as `p`.",
            "Maintain a fixed sliding window of size `m` along with a difference array `diff[26]` and the count of non-zero entries so each window is checked in O(1).",
        ],
        "explanations": [
            "The anagrams of \"abc\" in \"cbaebabacd\" are \"cba\" at index 0 and \"bac\" at index 6, giving 2.",
            "Substrings \"ab\" (0), \"ba\" (1), and \"ab\" (2) are all anagrams of \"ab\", giving 3.",
            "\"abcd\" is longer than \"abc\", so no anagram substring exists.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "countAnagramSubstrings",
        "params": [("s", "String"), ("p", "String")],
        "ret": "int",
        "py": """        n, m = len(s), len(p)
        if m > n:
            return 0
        diff = [0] * 26
        for ch in p:
            diff[ord(ch) - 97] -= 1
        nonzero = sum(1 for x in diff if x != 0)
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if diff[idx] == 0:
                nonzero += 1
            diff[idx] += 1
            if diff[idx] == 0:
                nonzero -= 1
            if i >= m:
                out = ord(s[i - m]) - 97
                if diff[out] == 0:
                    nonzero += 1
                diff[out] -= 1
                if diff[out] == 0:
                    nonzero -= 1
            if i >= m - 1 and nonzero == 0:
                ans += 1
        return ans""",
        "java": """        int n = s.length(), m = p.length();
        if (m > n) {
            return 0;
        }
        int[] diff = new int[26];
        for (int i = 0; i < m; i++) {
            diff[p.charAt(i) - 'a']--;
        }
        int nonzero = 0;
        for (int x : diff) {
            if (x != 0) {
                nonzero++;
            }
        }
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (diff[idx] == 0) nonzero++;
            diff[idx]++;
            if (diff[idx] == 0) nonzero--;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                if (diff[out] == 0) nonzero++;
                diff[out]--;
                if (diff[out] == 0) nonzero--;
            }
            if (i >= m - 1 && nonzero == 0) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "cbaebabacd", "p": "abc"},
            {"s": "abab", "p": "ab"},
            {"s": "abc", "p": "abcd"},
        ],
        "hidden": [
            {"s": "a", "p": "a"},
            {"s": "a", "p": "b"},
            {"s": "aaaaa", "p": "aa"},
            {"s": "aabaaab", "p": "aab"},
            {"s": "forxxorfxdofr", "p": "for"},
            {"s": "aabaabaa", "p": "aaba"},
            {"s": "abcdef", "p": "fedcba"},
            {"s": "xyzxyzxyz", "p": "zyx"},
            {"s": _rand_str(2500, "abcd", 8601), "p": "aabbcd"},
        ],
    },
    # -----------------------------------------------------------------------
    # 87. Contains Near-Anagram Window Within K Mismatches
    # -----------------------------------------------------------------------
    {
        "slug": "87-contains-near-anagram-window-within-k-mismatches",
        "title": "Contains Near-Anagram Window Within K Mismatches",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Adobe", "Bloomberg"],
        "desc": (
            "You are given two strings `s` and `p` of lowercase English letters and a non-negative integer `k`. "
            "Return `true` if `s` has at least one contiguous substring of length `p.length` that can be transformed into an anagram of `p` "
            "by replacing at most `k` characters; otherwise return `false`. "
            "For any window of length `p.length`, the minimum replacements required equals `sum_{c='a'..'z'} max(0, freq_p[c] - freq_win[c])`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= p.length <= 10^5",
            "0 <= k <= 10^5",
            "s and p consist of lowercase English letters.",
        ],
        "hints": [
            "Track `deficit = sum(max(0, pFreq[c] - winFreq[c]))` incrementally as the fixed window of length `p.length` slides across `s`.",
            "Adding character `c` decreases `deficit` by 1 if `winFreq[c] < pFreq[c]` before incrementing; removing `c` increases `deficit` by 1 if `winFreq[c] < pFreq[c]` after decrementing.",
        ],
        "explanations": [
            "The substring \"abc\" needs only 1 replacement ('a' -> 'z') to become an anagram of \"cbz\", which is within k = 1.",
            "Every length-3 window \"aaa\" is missing both 'b' and 'c' (2 replacements > 1), so return false.",
            "No substring of length 3 exists in \"xy\", so return false.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "containsNearAnagram",
        "params": [("s", "String"), ("p", "String"), ("k", "int")],
        "ret": "boolean",
        "py": """        n, m = len(s), len(p)
        if m > n:
            return False
        if k >= m:
            return True
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        w_freq = [0] * 26
        deficit = m
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if w_freq[idx] < p_freq[idx]:
                deficit -= 1
            w_freq[idx] += 1
            if i >= m:
                out = ord(s[i - m]) - 97
                w_freq[out] -= 1
                if w_freq[out] < p_freq[out]:
                    deficit += 1
            if i >= m - 1 and deficit <= k:
                return True
        return False""",
        "java": """        int n = s.length(), m = p.length();
        if (m > n) {
            return false;
        }
        if (k >= m) {
            return true;
        }
        int[] pFreq = new int[26];
        for (int i = 0; i < m; i++) {
            pFreq[p.charAt(i) - 'a']++;
        }
        int[] wFreq = new int[26];
        int deficit = m;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (wFreq[idx] < pFreq[idx]) {
                deficit--;
            }
            wFreq[idx]++;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                wFreq[out]--;
                if (wFreq[out] < pFreq[out]) {
                    deficit++;
                }
            }
            if (i >= m - 1 && deficit <= k) {
                return true;
            }
        }
        return false;""",
        "visible": [
            {"s": "abcdef", "p": "cbz", "k": 1},
            {"s": "aaaaaa", "p": "abc", "k": 1},
            {"s": "xy", "p": "xyz", "k": 3},
        ],
        "hidden": [
            {"s": "a", "p": "a", "k": 0},
            {"s": "a", "p": "b", "k": 0},
            {"s": "a", "p": "b", "k": 1},
            {"s": "cbaebabacd", "p": "abc", "k": 0},
            {"s": "zzzzzz", "p": "aabbcc", "k": 5},
            {"s": "zzzzzz", "p": "aabbcc", "k": 6},
            {"s": "xxabcyy", "p": "aabbcc", "k": 3},
            {"s": "xxabcyy", "p": "aabbcc", "k": 2},
            {"s": _rand_str(2500, "abcdefghij", 8701), "p": "aaabbbcccddd", "k": 2},
        ],
    },
    # -----------------------------------------------------------------------
    # 88. Count Substrings With All Distinct Characters
    # -----------------------------------------------------------------------
    {
        "slug": "88-count-substrings-with-unique-characters",
        "title": "Count Substrings With All Distinct Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters. "
            "Return the total number of non-empty contiguous substrings of `s` in which all characters are pairwise distinct (no character repeats)."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "For each right endpoint `right`, maintain the smallest `left` such that `s[left..right]` has no duplicate characters.",
            "Every suffix of `s[left..right]` is also unique, contributing `right - left + 1` valid substrings ending at `right`.",
        ],
        "explanations": [
            "Valid substrings are \"a\", \"b\", \"ab\", \"a\", \"ba\", \"c\", \"ac\", and \"bac\", for a total of 8.",
            "Only the 4 single-character substrings have no repeated characters.",
            "All 6 non-empty substrings of \"abc\" have pairwise distinct characters.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countUniqueCharSubstrings",
        "params": [("s", "String")],
        "ret": "long",
        "py": """        last = [-1] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if last[idx] >= left:
                left = last[idx] + 1
            last[idx] = right
            ans += right - left + 1
        return ans""",
        "java": """        int[] last = new int[26];
        Arrays.fill(last, -1);
        int left = 0;
        long ans = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            if (last[idx] >= left) {
                left = last[idx] + 1;
            }
            last[idx] = right;
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"s": "abac"},
            {"s": "aaaa"},
            {"s": "abc"},
        ],
        "hidden": [
            {"s": "z"},
            {"s": "ab"},
            {"s": "aa"},
            {"s": "abba"},
            {"s": "abcabcbb"},
            {"s": "pwwkew"},
            {"s": "abcdefghijklmnopqrstuvwxyz"},
            {"s": "aabbccddeeff"},
            {"s": _rand_str(2500, "abcdefghijkl", 8801)},
        ],
    },
    # -----------------------------------------------------------------------
    # 89. Maximum Length Substring With Two Occurrences
    # -----------------------------------------------------------------------
    {
        "slug": "89-maximum-length-substring-with-two-occurrences",
        "title": "Maximum Length Substring With Two Occurrences",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Microsoft", "Atlassian"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters. "
            "Return the maximum length of a contiguous substring of `s` such that every character in the substring appears at most two times."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` with a 26-element frequency array.",
            "Whenever `cnt[s[right]] > 2`, advance `left` and decrement `cnt[s[left]]` until the count of `s[right]` drops back to `2`.",
        ],
        "explanations": [
            "The substring \"bcba\" has length 4 and contains each character at most twice, which is optimal.",
            "At most two 'a' characters can be included, giving \"aa\" of length 2.",
            "In \"aabbcc\", every character already occurs at most twice, so the full length 6 is valid.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maximumLengthSubstring",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] > 2:
                cnt[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans""",
        "java": """        int[] cnt = new int[26];
        int left = 0;
        int ans = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            cnt[idx]++;
            while (cnt[idx] > 2) {
                cnt[s.charAt(left++) - 'a']--;
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;""",
        "visible": [
            {"s": "bcbbbcba"},
            {"s": "aaaa"},
            {"s": "aabbcc"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "aaa"},
            {"s": "abcdef"},
            {"s": "abababab"},
            {"s": "aaabbbccc"},
            {"s": "abacabadabacaba"},
            {"s": "zzzyyyxxxwww"},
            {"s": _rand_str(2500, "abcdef", 8901)},
        ],
    },
    # -----------------------------------------------------------------------
    # 90. Find Longest Special Substring That Occurs Thrice
    # -----------------------------------------------------------------------
    {
        "slug": "90-find-longest-special-substring-that-occurs-thrice",
        "title": "Find Longest Special Substring That Occurs Thrice",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": (
            "A string is called **special** if it is non-empty and consists of only a single repeated character (for example, `\"a\"`, `\"bbb\"`, or `\"cccc\"`). "
            "Given a string `s` consisting of lowercase English letters, return the length of the longest special substring of `s` that occurs at least `3` times in `s` "
            "(overlapping occurrences are allowed). If no special substring occurs at least `3` times, return `-1`."
        ),
        "cons": [
            "3 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Group `s` into maximal runs of identical characters; for each letter `'a'..'z'`, only the three longest run lengths `r1 >= r2 >= r3` can determine the answer.",
            "From those top three runs, a letter can achieve length `max(r1 - 2, min(r1 - 1, r2), r3)` at least three times.",
        ],
        "explanations": [
            "The special substring \"aa\" occurs 3 times (at indices 0, 1, and 2), giving maximum length 2.",
            "No character occurs 3 times in \"abcdef\", so return -1.",
            "The special substring \"a\" occurs 3 times, giving maximum length 1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maximumLengthSpecialThrice",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        top3 = [[0, 0, 0] for _ in range(26)]
        n = len(s)
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            t = top3[ord(s[i]) - 97]
            if run > t[0]:
                t[2] = t[1]
                t[1] = t[0]
                t[0] = run
            elif run > t[1]:
                t[2] = t[1]
                t[1] = run
            elif run > t[2]:
                t[2] = run
            i = j
        ans = 0
        for r1, r2, r3 in top3:
            cand = max(r1 - 2, min(r1 - 1, r2), r3)
            if cand > ans:
                ans = cand
        return ans if ans > 0 else -1""",
        "java": """        int[][] top3 = new int[26][3];
        int n = s.length();
        int i = 0;
        while (i < n) {
            int j = i;
            char ch = s.charAt(i);
            while (j < n && s.charAt(j) == ch) {
                j++;
            }
            int run = j - i;
            int[] t = top3[ch - 'a'];
            if (run > t[0]) {
                t[2] = t[1];
                t[1] = t[0];
                t[0] = run;
            } else if (run > t[1]) {
                t[2] = t[1];
                t[1] = run;
            } else if (run > t[2]) {
                t[2] = run;
            }
            i = j;
        }
        int ans = 0;
        for (int c = 0; c < 26; c++) {
            int r1 = top3[c][0], r2 = top3[c][1], r3 = top3[c][2];
            int cand = Math.max(r1 - 2, Math.max(Math.min(r1 - 1, r2), r3));
            if (cand > ans) {
                ans = cand;
            }
        }
        return ans > 0 ? ans : -1;""",
        "brute": """        n = len(s)
        counts = {}
        for i in range(n):
            ch = s[i]
            for j in range(i, n):
                if s[j] != ch:
                    break
                key = (ch, j - i + 1)
                counts[key] = counts.get(key, 0) + 1
        ans = -1
        for (_, length), c in counts.items():
            if c >= 3 and length > ans:
                ans = length
        return ans""",
        "visible": [
            {"s": "aaaa"},
            {"s": "abcdef"},
            {"s": "abcaba"},
        ],
        "hidden": [
            {"s": "aaa"},
            {"s": "aab"},
            {"s": "aaabaaa"},
            {"s": "aaaabaaa"},
            {"s": "aaabaaabaaa"},
            {"s": "aaaaabaa"},
            {"s": "aabbcc"},
            {"s": "zzzzzzzyzzzzzz"},
            {"s": _rand_runs_str(220, "abcdef", 12, 9001)},
        ],
    },
    # -----------------------------------------------------------------------
    # 91. Count Near-Anagram Substrings Within One Mismatch
    # -----------------------------------------------------------------------
    {
        "slug": "91-count-near-anagram-substrings-within-one-mismatch",
        "title": "Count Near-Anagram Substrings Within One Mismatch",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Google", "Salesforce"],
        "desc": (
            "You are given two strings `s` and `p` consisting of lowercase English letters. "
            "Return the number of contiguous substrings of `s` of length `p.length` that can be turned into an anagram of `p` "
            "using at most `1` character replacement (i.e., `sum_{c='a'..'z'} max(0, freq_p[c] - freq_win[c]) <= 1`)."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= p.length <= 10^5",
            "s and p consist of lowercase English letters.",
        ],
        "hints": [
            "Use a fixed sliding window of size `p.length` and maintain `deficit = sum(max(0, pFreq[c] - winFreq[c]))` in O(1) per step.",
            "Every length-`p.length` window with `deficit <= 1` can be turned into an anagram of `p` with at most one replacement.",
        ],
        "explanations": [
            "Length-3 windows are \"abc\" (1 replacement), \"bcd\" (1 replacement), and \"cde\" (2 replacements), giving 2 valid windows.",
            "All three length-2 windows (\"ab\", \"ba\", \"ab\") are exact anagrams (0 replacements <= 1), giving 3.",
            "Every length-3 window \"zzz\" requires 3 replacements to match \"abc\", giving 0.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "countNearAnagramsOneMismatch",
        "params": [("s", "String"), ("p", "String")],
        "ret": "int",
        "py": """        n, m = len(s), len(p)
        if m > n:
            return 0
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        w_freq = [0] * 26
        deficit = m
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if w_freq[idx] < p_freq[idx]:
                deficit -= 1
            w_freq[idx] += 1
            if i >= m:
                out = ord(s[i - m]) - 97
                w_freq[out] -= 1
                if w_freq[out] < p_freq[out]:
                    deficit += 1
            if i >= m - 1 and deficit <= 1:
                ans += 1
        return ans""",
        "java": """        int n = s.length(), m = p.length();
        if (m > n) {
            return 0;
        }
        int[] pFreq = new int[26];
        for (int i = 0; i < m; i++) {
            pFreq[p.charAt(i) - 'a']++;
        }
        int[] wFreq = new int[26];
        int deficit = m;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (wFreq[idx] < pFreq[idx]) {
                deficit--;
            }
            wFreq[idx]++;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                wFreq[out]--;
                if (wFreq[out] < pFreq[out]) {
                    deficit++;
                }
            }
            if (i >= m - 1 && deficit <= 1) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "abcde", "p": "abd"},
            {"s": "abab", "p": "ab"},
            {"s": "zzzz", "p": "abc"},
        ],
        "hidden": [
            {"s": "a", "p": "z"},
            {"s": "ab", "p": "abc"},
            {"s": "aaaaa", "p": "aaa"},
            {"s": "aabaa", "p": "aaa"},
            {"s": "abcabc", "p": "abd"},
            {"s": "xyzzxy", "p": "xyz"},
            {"s": "aabbcc", "p": "abbc"},
            {"s": "abcdefg", "p": "g"},
            {"s": _rand_str(2500, "abcde", 9101), "p": "aabbc"},
        ],
    },
    # -----------------------------------------------------------------------
    # 92. Minimum Window With Target Character Frequencies
    # -----------------------------------------------------------------------
    {
        "slug": "92-shortest-substring-with-target-frequency",
        "title": "Minimum Window With Target Character Frequencies",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Meta", "Google", "Amazon", "Uber"],
        "desc": (
            "You are given two strings `s` and `t` consisting of lowercase English letters. "
            "Return the length of the shortest contiguous substring of `s` that contains every character of `t` with at least its multiplicity in `t`. "
            "If no such substring exists, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= t.length <= 10^5",
            "s and t consist of lowercase English letters.",
        ],
        "hints": [
            "Store the required character multiplicities in an array `need[26]` and track `missing = t.length`.",
            "Expand `right` (decrementing `missing` whenever `need[c] > 0` before decrementing `need[c]`), and while `missing == 0`, update the minimum length and shrink `left`.",
        ],
        "explanations": [
            "The shortest substring containing 'a', 'b', and 'c' is \"banc\" of length 4.",
            "The prefix \"aab\" contains two 'a's and one 'b' with minimum length 3.",
            "\"a\" does not contain two 'a' characters, so no valid window exists and we return 0.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "minWindowLength",
        "params": [("s", "String"), ("t", "String")],
        "ret": "int",
        "py": """        n, m = len(s), len(t)
        if m > n:
            return 0
        need = [0] * 26
        for ch in t:
            need[ord(ch) - 97] += 1
        missing = m
        left = 0
        ans = n + 1
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] > 0:
                missing -= 1
            need[idx] -= 1
            while missing == 0:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lidx = ord(s[left]) - 97
                need[lidx] += 1
                if need[lidx] > 0:
                    missing += 1
                left += 1
        return 0 if ans > n else ans""",
        "java": """        int n = s.length(), m = t.length();
        if (m > n) {
            return 0;
        }
        int[] need = new int[26];
        for (int i = 0; i < m; i++) {
            need[t.charAt(i) - 'a']++;
        }
        int missing = m;
        int left = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            int idx = s.charAt(right) - 'a';
            if (need[idx] > 0) {
                missing--;
            }
            need[idx]--;
            while (missing == 0) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                int lidx = s.charAt(left++) - 'a';
                need[lidx]++;
                if (need[lidx] > 0) {
                    missing++;
                }
            }
        }
        return ans > n ? 0 : ans;""",
        "visible": [
            {"s": "adobecodebanc", "t": "abc"},
            {"s": "aabbcc", "t": "aab"},
            {"s": "a", "t": "aa"},
        ],
        "hidden": [
            {"s": "a", "t": "a"},
            {"s": "a", "t": "b"},
            {"s": "abacaba", "t": "aaa"},
            {"s": "abacaba", "t": "aaaa"},
            {"s": "bbaac", "t": "aba"},
            {"s": "xyzabcxyzabc", "t": "aabbcc"},
            {"s": "ccccccaaabbb", "t": "abc"},
            {"s": "abcde", "t": "edcba"},
            {"s": _rand_str(2500, "abcdefgh", 9201), "t": "aabbccddeeff"},
        ],
    },
    # -----------------------------------------------------------------------
    # 93. Count Substrings Containing Target Multiset
    # -----------------------------------------------------------------------
    {
        "slug": "93-count-substrings-containing-target-multiset",
        "title": "Count Substrings Containing Target Multiset",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Meta", "Amazon", "Netflix"],
        "desc": (
            "You are given two strings `word1` and `word2` consisting of lowercase English letters. "
            "Return the total number of contiguous substrings of `word1` that contain every character of `word2` with at least its frequency in `word2` "
            "(equivalently, substrings that can be rearranged so that `word2` becomes a prefix)."
        ),
        "cons": [
            "1 <= word1.length <= 10^5",
            "1 <= word2.length <= 10^5",
            "word1 and word2 consist of lowercase English letters.",
        ],
        "hints": [
            "Once a window `word1[left..right]` covers the full multiset of `word2`, every longer window `word1[left..r]` for `r >= right` also covers it.",
            "Maintain `need[26]` and `missing = word2.length`; while `missing == 0`, add `n - right` to the answer and shrink from `left`.",
        ],
        "explanations": [
            "Only the entire string \"bcca\" contains at least one 'a', one 'b', and one 'c', giving 1.",
            "Starting at indices 0, 1, 2, 3, the valid substrings count 4 + 3 + 2 + 1 = 10.",
            "\"abcabc\" only contains two 'a' characters, while \"aaabc\" requires three, so 0 substrings qualify.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "validSubstringCount",
        "params": [("word1", "String"), ("word2", "String")],
        "ret": "long",
        "py": """        n, m = len(word1), len(word2)
        if m > n:
            return 0
        need = [0] * 26
        for ch in word2:
            need[ord(ch) - 97] += 1
        missing = m
        left = 0
        ans = 0
        for right, ch in enumerate(word1):
            idx = ord(ch) - 97
            if need[idx] > 0:
                missing -= 1
            need[idx] -= 1
            while missing == 0:
                ans += n - right
                lidx = ord(word1[left]) - 97
                need[lidx] += 1
                if need[lidx] > 0:
                    missing += 1
                left += 1
        return ans""",
        "java": """        int n = word1.length(), m = word2.length();
        if (m > n) {
            return 0L;
        }
        int[] need = new int[26];
        for (int i = 0; i < m; i++) {
            need[word2.charAt(i) - 'a']++;
        }
        int missing = m;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int idx = word1.charAt(right) - 'a';
            if (need[idx] > 0) {
                missing--;
            }
            need[idx]--;
            while (missing == 0) {
                ans += n - right;
                int lidx = word1.charAt(left++) - 'a';
                need[lidx]++;
                if (need[lidx] > 0) {
                    missing++;
                }
            }
        }
        return ans;""",
        "brute": """        n, m = len(word1), len(word2)
        if m > n:
            return 0
        base = [0] * 26
        for ch in word2:
            base[ord(ch) - 97] += 1
        ans = 0
        for i in range(n):
            need = base[:]
            missing = m
            for j in range(i, n):
                c = ord(word1[j]) - 97
                if need[c] > 0:
                    missing -= 1
                need[c] -= 1
                if missing == 0:
                    ans += n - j
                    break
        return ans""",
        "visible": [
            {"word1": "bcca", "word2": "abc"},
            {"word1": "abcabc", "word2": "abc"},
            {"word1": "abcabc", "word2": "aaabc"},
        ],
        "hidden": [
            {"word1": "a", "word2": "a"},
            {"word1": "a", "word2": "aa"},
            {"word1": "aaaaa", "word2": "aa"},
            {"word1": "dcbdcdccb", "word2": "cdd"},
            {"word1": "abacaba", "word2": "aab"},
            {"word1": "xyz", "word2": "w"},
            {"word1": "aabbcc", "word2": "abc"},
            {"word1": "ababab", "word2": "abb"},
            {"word1": _rand_str(1200, "abcdef", 9301), "word2": "aabbcd"},
        ],
    },
    # -----------------------------------------------------------------------
    # 94. Longest Substring Without Any Forbidden Character
    # -----------------------------------------------------------------------
    {
        "slug": "94-longest-substring-without-forbidden-chars",
        "title": "Longest Substring Without Any Forbidden Character",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Apple", "Oracle"],
        "desc": (
            "You are given two strings `s` and `forbidden` consisting of lowercase English letters. "
            "Return the length of the longest contiguous substring of `s` that contains no character appearing in `forbidden`. "
            "If every character of `s` is forbidden, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "0 <= forbidden.length <= 10^5",
            "s and forbidden consist of lowercase English letters.",
        ],
        "hints": [
            "Store all characters of `forbidden` in a 26-element boolean lookup array.",
            "Scan `s` with a window that resets immediately after any forbidden character and extends by 1 on each allowed character.",
        ],
        "explanations": [
            "Removing 'b' splits \"abacaba\" into \"a\", \"aca\", and \"a\"; the longest allowed substring is \"aca\" of length 3.",
            "Every character in \"xyz\" is forbidden, so the longest valid substring has length 0.",
            "No characters are forbidden, so the entire string \"hello\" of length 5 is valid.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "longestWithoutForbidden",
        "params": [("s", "String"), ("forbidden", "String")],
        "ret": "int",
        "py": """        bad = [False] * 26
        for ch in forbidden:
            bad[ord(ch) - 97] = True
        cur = 0
        ans = 0
        for ch in s:
            if bad[ord(ch) - 97]:
                cur = 0
            else:
                cur += 1
                if cur > ans:
                    ans = cur
        return ans""",
        "java": """        boolean[] bad = new boolean[26];
        for (int i = 0; i < forbidden.length(); i++) {
            bad[forbidden.charAt(i) - 'a'] = true;
        }
        int cur = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            if (bad[s.charAt(i) - 'a']) {
                cur = 0;
            } else {
                cur++;
                if (cur > ans) {
                    ans = cur;
                }
            }
        }
        return ans;""",
        "visible": [
            {"s": "abacaba", "forbidden": "b"},
            {"s": "xyz", "forbidden": "xyz"},
            {"s": "hello", "forbidden": ""},
        ],
        "hidden": [
            {"s": "a", "forbidden": "a"},
            {"s": "a", "forbidden": "b"},
            {"s": "abcdefg", "forbidden": "dg"},
            {"s": "bbbaaaabbb", "forbidden": "b"},
            {"s": "aeioubcdfgh", "forbidden": "aeiou"},
            {"s": "abcdeabcde", "forbidden": "e"},
            {"s": "zzabcdezz", "forbidden": "z"},
            {"s": "aaaaab", "forbidden": "aa"},
            {"s": _rand_str(2500, "abcdefghijklmnopqrstuvwxyz", 9401), "forbidden": "aei"},
        ],
    },
    # -----------------------------------------------------------------------
    # 95. Longest Substring Where Max Character Frequency Is At Most K
    # -----------------------------------------------------------------------
    {
        "slug": "95-longest-substring-max-char-freq-at-most-k",
        "title": "Longest Substring Where Max Character Frequency Is At Most K",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Microsoft", "Meta"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and a non-negative integer `k`. "
            "Return the maximum length of a contiguous substring of `s` in which every character occurs at most `k` times."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "0 <= k <= s.length",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` and a 26-entry frequency table `cnt`.",
            "When adding `s[right]` causes `cnt[s[right]] > k`, advance `left` until `cnt[s[right]] <= k` again.",
        ],
        "explanations": [
            "The substring \"aabbcc\" has length 6 with every character occurring at most 2 times.",
            "With k = 1, characters cannot repeat; \"abc\" has maximum length 3.",
            "With k = 0, no character can appear even once, so the maximum length is 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestMaxFreqAtMostK",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        cnt = [0] * 26
        left = 0
        ans = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cnt[idx] += 1
            while cnt[idx] > k:
                cnt[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans""",
        "java": """        int[] cnt = new int[26];
        int left = 0;
        int ans = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            cnt[idx]++;
            while (cnt[idx] > k) {
                cnt[s.charAt(left++) - 'a']--;
            }
            if (right - left + 1 > ans) {
                ans = right - left + 1;
            }
        }
        return ans;""",
        "visible": [
            {"s": "aaabbcc", "k": 2},
            {"s": "abcabcbb", "k": 1},
            {"s": "abcd", "k": 0},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "aaaaa", "k": 3},
            {"s": "aaaaa", "k": 5},
            {"s": "abababab", "k": 2},
            {"s": "abacabadabacaba", "k": 2},
            {"s": "aaabbbcccddd", "k": 1},
            {"s": "aaabbbcccddd", "k": 3},
            {"s": "xyzxyzxyzxyz", "k": 3},
            {"s": _rand_str(2500, "abcdefgh", 9501), "k": 10},
        ],
    },
    # -----------------------------------------------------------------------
    # 96. Count K-Length Substrings Covering Required Characters
    # -----------------------------------------------------------------------
    {
        "slug": "96-count-k-windows-covering-required-chars",
        "title": "Count K-Length Substrings Covering Required Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Amazon", "LinkedIn"],
        "desc": (
            "You are given a string `s` of lowercase English letters, a string `req` of distinct lowercase English letters, and a positive integer `k`. "
            "Return the number of contiguous substrings of `s` of length `k` that contain every character in `req` at least once."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= req.length <= 26",
            "1 <= k <= 10^5",
            "s and req consist of lowercase English letters.",
            "All characters in req are pairwise distinct.",
        ],
        "hints": [
            "If `k > s.length` or `k < req.length`, no length-`k` substring can cover all required characters.",
            "Slide a fixed window of size `k` over `s`, maintaining `have[26]` and `missing` (the number of required characters currently with count `0`).",
        ],
        "explanations": [
            "All three length-4 substrings (\"abac\", \"bacb\", \"acbc\") contain 'a', 'b', and 'c', giving 3.",
            "None of the length-3 substrings (\"aab\", \"abb\", \"bbc\", \"bcc\") contains all three letters 'a', 'b', and 'c'.",
            "A window of length 2 cannot contain 3 distinct required characters, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countKWindowsCoveringReq",
        "params": [("s", "String"), ("req", "String"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(s)
        if k > n or k < len(req):
            return 0
        need = [False] * 26
        for ch in req:
            need[ord(ch) - 97] = True
        have = [0] * 26
        missing = len(req)
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] and have[idx] == 0:
                missing -= 1
            have[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                have[out] -= 1
                if need[out] and have[out] == 0:
                    missing += 1
            if i >= k - 1 and missing == 0:
                ans += 1
        return ans""",
        "java": """        int n = s.length();
        if (k > n || k < req.length()) {
            return 0;
        }
        boolean[] need = new boolean[26];
        for (int i = 0; i < req.length(); i++) {
            need[req.charAt(i) - 'a'] = true;
        }
        int[] have = new int[26];
        int missing = req.length();
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (need[idx] && have[idx] == 0) {
                missing--;
            }
            have[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                have[out]--;
                if (need[out] && have[out] == 0) {
                    missing++;
                }
            }
            if (i >= k - 1 && missing == 0) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "abacbc", "req": "abc", "k": 4},
            {"s": "aabbcc", "req": "abc", "k": 3},
            {"s": "abcde", "req": "abc", "k": 2},
        ],
        "hidden": [
            {"s": "a", "req": "a", "k": 1},
            {"s": "a", "req": "b", "k": 1},
            {"s": "abc", "req": "abc", "k": 4},
            {"s": "abcabcabc", "req": "abc", "k": 3},
            {"s": "abcabcabc", "req": "ac", "k": 3},
            {"s": "zzzzzzzz", "req": "z", "k": 4},
            {"s": "abcdefghi", "req": "aei", "k": 9},
            {"s": "abxxcabyyc", "req": "abc", "k": 5},
            {"s": _rand_str(2500, "abcdefgh", 9601), "req": "aceg", "k": 10},
        ],
    },
    # -----------------------------------------------------------------------
    # 97. Shortest Substring With K Occurrences of Target Character
    # -----------------------------------------------------------------------
    {
        "slug": "97-minimum-window-containing-k-occurrences-of-char",
        "title": "Shortest Substring With K Occurrences of Target Character",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Apple", "Adobe"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters, a lowercase English letter `target`, and a positive integer `k`. "
            "Return the length of the shortest contiguous substring of `s` that contains at least `k` occurrences of `target`. "
            "If `s` contains fewer than `k` occurrences of `target`, return `-1`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= s.length",
            "s consists of lowercase English letters.",
            "target is a lowercase English letter.",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` tracking how many times `target` appears inside it.",
            "Whenever the count reaches `k`, update the minimum window length and advance `left` until the count drops below `k`.",
        ],
        "explanations": [
            "\"abaca\" (indices 0..4) and \"acaba\" (indices 2..6) each contain 3 'a' characters with minimum length 5.",
            "The prefix \"aaa\" already has 3 occurrences of 'a', giving length 3.",
            "The character 'a' does not appear in \"bcdef\", so return -1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "shortestWithKTargetChars",
        "params": [("s", "String"), ("target", "char"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(s)
        left = 0
        count = 0
        ans = n + 1
        for right, ch in enumerate(s):
            if ch == target:
                count += 1
            while count >= k:
                if right - left + 1 < ans:
                    ans = right - left + 1
                if s[left] == target:
                    count -= 1
                left += 1
        return ans if ans <= n else -1""",
        "java": """        int n = s.length();
        int left = 0;
        int count = 0;
        int ans = n + 1;
        for (int right = 0; right < n; right++) {
            if (s.charAt(right) == target) {
                count++;
            }
            while (count >= k) {
                if (right - left + 1 < ans) {
                    ans = right - left + 1;
                }
                if (s.charAt(left++) == target) {
                    count--;
                }
            }
        }
        return ans <= n ? ans : -1;""",
        "visible": [
            {"s": "abacaba", "target": "a", "k": 3},
            {"s": "aaabaa", "target": "a", "k": 3},
            {"s": "bcdef", "target": "a", "k": 1},
        ],
        "hidden": [
            {"s": "z", "target": "z", "k": 1},
            {"s": "aaaaa", "target": "a", "k": 5},
            {"s": "abbbba", "target": "a", "k": 2},
            {"s": "abbbba", "target": "a", "k": 3},
            {"s": "xaxxbxxaxax", "target": "a", "k": 2},
            {"s": "xaxxbxxaxax", "target": "a", "k": 3},
            {"s": "ccccdddcccc", "target": "c", "k": 6},
            {"s": "mnopqrmnopqr", "target": "r", "k": 2},
            {"s": _rand_str(2500, "abcdef", 9701), "target": "c", "k": 20},
        ],
    },
    # -----------------------------------------------------------------------
    # 98. Maximum Distinct Characters in Any K-Length Window
    # -----------------------------------------------------------------------
    {
        "slug": "98-max-distinct-chars-in-k-window",
        "title": "Maximum Distinct Characters in Any K-Length Window",
        "difficulty": "Easy",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and an integer `k` (`1 <= k <= s.length`). "
            "Return the maximum number of distinct characters found in any contiguous substring of `s` of length `k`."
        ),
        "cons": [
            "1 <= k <= s.length <= 10^5",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Slide a fixed window of size `k` across `s` using a 26-element frequency array.",
            "Increment `distinct` when a character's count goes from `0` to `1`, decrement it when a leaving character's count drops to `0`, and track the maximum.",
        ],
        "explanations": [
            "Length-4 windows such as \"abac\", \"bacc\", and \"ccde\" contain 3 distinct characters, which is the maximum.",
            "Every length-3 window of \"aaaaa\" contains only 'a', so the maximum is 1.",
            "Every length-5 window of \"abcdefg\" consists of 5 distinct letters.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxDistinctInKWindow",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        cnt = [0] * 26
        distinct = 0
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                cnt[out] -= 1
                if cnt[out] == 0:
                    distinct -= 1
            if i >= k - 1 and distinct > ans:
                ans = distinct
        return ans""",
        "java": """        int[] cnt = new int[26];
        int distinct = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                cnt[out]--;
                if (cnt[out] == 0) {
                    distinct--;
                }
            }
            if (i >= k - 1 && distinct > ans) {
                ans = distinct;
            }
        }
        return ans;""",
        "visible": [
            {"s": "abacccde", "k": 4},
            {"s": "aaaaa", "k": 3},
            {"s": "abcdefg", "k": 5},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "ab", "k": 1},
            {"s": "ab", "k": 2},
            {"s": "aaaabbbbccccdddd", "k": 4},
            {"s": "aaaabbbbccccdddd", "k": 6},
            {"s": "abcdefghijklmnopqrstuvwxyz", "k": 26},
            {"s": "zzzyyyxxxabcde", "k": 5},
            {"s": "abababababab", "k": 6},
            {"s": _rand_str(2500, "abcdefghijklmno", 9801), "k": 12},
        ],
    },
    # -----------------------------------------------------------------------
    # 99. Count K-Length Substrings With At Least M Distinct Characters
    # -----------------------------------------------------------------------
    {
        "slug": "99-count-k-windows-with-unique-char-count-at-least-m",
        "title": "Count K-Length Substrings With At Least M Distinct Characters",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Amazon", "Meta", "Atlassian"],
        "desc": (
            "You are given a string `s` consisting of lowercase English letters and two positive integers `k` and `m`. "
            "Return the number of contiguous substrings of `s` of length `k` that contain at least `m` distinct characters."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= k <= 10^5",
            "1 <= m <= 26",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "If `k > s.length` or `m > k`, no length-`k` substring can contain `m` distinct characters.",
            "Slide a fixed window of size `k` maintaining character counts and `distinct`; increment the answer whenever `distinct >= m`.",
        ],
        "explanations": [
            "The length-3 substrings \"aab\" (2), \"aba\" (2), \"bab\" (2), and \"abc\" (3) all have at least 2 distinct characters, giving 4.",
            "Among \"aaa\", \"aab\", \"abb\", and \"bbb\", only \"aab\" and \"abb\" have at least 2 distinct characters, giving 2.",
            "A substring of length 2 can have at most 2 distinct characters, so 0 windows reach m = 3.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countKWindowsAtLeastMDistinct",
        "params": [("s", "String"), ("k", "int"), ("m", "int")],
        "ret": "int",
        "py": """        n = len(s)
        if k > n or m > k:
            return 0
        cnt = [0] * 26
        distinct = 0
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                cnt[out] -= 1
                if cnt[out] == 0:
                    distinct -= 1
            if i >= k - 1 and distinct >= m:
                ans += 1
        return ans""",
        "java": """        int n = s.length();
        if (k > n || m > k) {
            return 0;
        }
        int[] cnt = new int[26];
        int distinct = 0;
        int ans = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) {
                distinct++;
            }
            cnt[idx]++;
            if (i >= k) {
                int out = s.charAt(i - k) - 'a';
                cnt[out]--;
                if (cnt[out] == 0) {
                    distinct--;
                }
            }
            if (i >= k - 1 && distinct >= m) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"s": "aababc", "k": 3, "m": 2},
            {"s": "aaabbb", "k": 3, "m": 2},
            {"s": "abcde", "k": 2, "m": 3},
        ],
        "hidden": [
            {"s": "a", "k": 1, "m": 1},
            {"s": "a", "k": 2, "m": 1},
            {"s": "aaaaa", "k": 3, "m": 1},
            {"s": "aaaaa", "k": 3, "m": 2},
            {"s": "abcdefg", "k": 4, "m": 4},
            {"s": "abacabadabacaba", "k": 5, "m": 3},
            {"s": "aabbccddeeff", "k": 4, "m": 3},
            {"s": "abcdefghijklmnopqrstuvwxyz", "k": 26, "m": 26},
            {"s": _rand_str(2500, "abcdefghij", 9901), "k": 8, "m": 6},
        ],
    },
    # -----------------------------------------------------------------------
    # 100. Minimum Replacements to Make Substring an Anagram of Pattern
    # -----------------------------------------------------------------------
    {
        "slug": "100-min-replacements-for-anagram-substring",
        "title": "Minimum Replacements to Make Substring an Anagram of Pattern",
        "difficulty": "Medium",
        "subtopic": "Substring Frequency",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": (
            "You are given two strings `s` and `p` consisting of lowercase English letters with `1 <= p.length <= s.length`. "
            "In one operation, you may replace any character inside a chosen substring with any lowercase English letter. "
            "Return the minimum number of replacements needed to transform some contiguous substring of `s` of length `p.length` into an anagram of `p`."
        ),
        "cons": [
            "1 <= p.length <= s.length <= 10^5",
            "s and p consist of lowercase English letters.",
        ],
        "hints": [
            "For any window of length `p.length`, the minimum replacements required to make it an anagram of `p` is `deficit = sum(max(0, freq_p[c] - freq_win[c]))`.",
            "Maintain `deficit` in O(1) per step as you slide a fixed window of size `p.length` across `s`, and return the minimum `deficit` seen.",
        ],
        "explanations": [
            "The substring \"bac\" is already an anagram of \"abc\", so 0 replacements are needed.",
            "The window \"abcd\" already contains 'a' and 'b', needing only 2 replacements to supply the two 'z' characters in \"abzz\".",
            "Every length-4 window is \"aaaa\", so all 4 characters must be replaced to match \"bbbb\".",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "minReplacementsForAnagram",
        "params": [("s", "String"), ("p", "String")],
        "ret": "int",
        "py": """        n, m = len(s), len(p)
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        w_freq = [0] * 26
        deficit = m
        ans = m
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if w_freq[idx] < p_freq[idx]:
                deficit -= 1
            w_freq[idx] += 1
            if i >= m:
                out = ord(s[i - m]) - 97
                w_freq[out] -= 1
                if w_freq[out] < p_freq[out]:
                    deficit += 1
            if i >= m - 1 and deficit < ans:
                ans = deficit
        return ans""",
        "java": """        int n = s.length(), m = p.length();
        int[] pFreq = new int[26];
        for (int i = 0; i < m; i++) {
            pFreq[p.charAt(i) - 'a']++;
        }
        int[] wFreq = new int[26];
        int deficit = m;
        int ans = m;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (wFreq[idx] < pFreq[idx]) {
                deficit--;
            }
            wFreq[idx]++;
            if (i >= m) {
                int out = s.charAt(i - m) - 'a';
                wFreq[out]--;
                if (wFreq[out] < pFreq[out]) {
                    deficit++;
                }
            }
            if (i >= m - 1 && deficit < ans) {
                ans = deficit;
            }
        }
        return ans;""",
        "brute": """        n, m = len(s), len(p)
        p_freq = [0] * 26
        for ch in p:
            p_freq[ord(ch) - 97] += 1
        ans = m
        for i in range(n - m + 1):
            w_freq = [0] * 26
            for j in range(i, i + m):
                w_freq[ord(s[j]) - 97] += 1
            d = 0
            for c in range(26):
                if p_freq[c] > w_freq[c]:
                    d += p_freq[c] - w_freq[c]
            if d < ans:
                ans = d
        return ans""",
        "visible": [
            {"s": "abacaba", "p": "abc"},
            {"s": "abcdef", "p": "abzz"},
            {"s": "aaaa", "p": "bbbb"},
        ],
        "hidden": [
            {"s": "a", "p": "a"},
            {"s": "a", "p": "b"},
            {"s": "cba", "p": "abc"},
            {"s": "aabbcc", "p": "aaabbb"},
            {"s": "xyzabcdefxyz", "p": "fedcba"},
            {"s": "abababab", "p": "aaaa"},
            {"s": "zzzaabzz", "p": "aabbcc"},
            {"s": "qwertyuiop", "p": "aeiou"},
            {"s": _rand_str(1200, "abcdefghij", 10001), "p": _rand_str(40, "abcdefghij", 10002)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(73, 101))
    actual_prefixes = [int(p["slug"].split("-", 1)[0]) for p in TASKS]
    assert actual_prefixes == expected_prefixes, f"Prefix mismatch: {actual_prefixes}"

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

        all_in = [json.dumps(x, sort_keys=True) for x in p["visible"] + p["hidden"]]
        assert len(set(all_in)) == 12, f"Duplicate test inputs in {p['slug']}"

        slug_only = p["slug"].split("-", 1)[1]
        folder = BASE / p["slug"]

        assert slug_only not in seen_new_slugs, f"Duplicate slug in batch: {slug_only}"
        assert p["title"].lower() not in seen_new_titles, f"Duplicate title in batch: {p['title']}"
        seen_new_slugs.add(slug_only)
        seen_new_titles.add(p["title"].lower())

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
        else:
            bp = folder / "brute.py"
            if bp.exists():
                bp.unlink()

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

    print(f"Generated {len(TASKS)} sliding-window problems (73-100) cleanly.")


if __name__ == "__main__":
    main()
