#!/usr/bin/env python3
"""Generate sliding-window problems 16-43 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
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


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_str(seed: int, n: int, alphabet: str) -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


def _make_fruits(seed: int, n: int, max_pos: int, max_amt: int) -> list[list[int]]:
    r = random.Random(seed)
    positions = sorted(r.sample(range(0, max_pos + 1), n))
    return [[p, r.randint(1, max_amt)] for p in positions]


def _make_power_arr(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    res: list[int] = []
    while len(res) < n:
        start = r.randint(1, 50000)
        run = r.randint(1, 12)
        for j in range(run):
            if len(res) < n:
                res.append(start + j)
    return res


def _make_nice_arr(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    # Mix sparse bitmasks (1-2 bits) so nice subarrays of length 4..10 occur
    res: list[int] = []
    for _ in range(n):
        bits = r.sample(range(29), r.choice([1, 1, 2, 2, 3]))
        v = 0
        for b in bits:
            v |= 1 << b
        res.append(v)
    return res


TASKS = [
    {
        "slug": "16-maximum-average-subarray-i",
        "title": "Maximum Average Subarray I",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "compare": "float",
        "desc": "You are given an integer array `nums` consisting of `n` elements, and an integer `k`. Find a contiguous subarray whose length is equal to `k` that has the maximum average value and return this value. Any answer with a calculation error less than `10^-5` will be accepted.",
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Maximizing the average of a fixed-length window of size `k` is equivalent to maximizing its sum.",
            "Compute the sum of the first `k` elements, then slide the window one step at a time by adding `nums[i]` and subtracting `nums[i - k]`.",
        ],
        "explanations": [
            "The subarray [12, -5, -6, 50] has sum 51, giving the maximum average 51 / 4 = 12.75.",
            "With only one element [5] and k = 1, the maximum average is 5.0.",
            "All elements are negative; [-1, -2] has the largest sum -3, giving average -1.5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "findMaxAverage",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "double",
        "py": """        window_sum = sum(nums[:k])
        best = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            if window_sum > best:
                best = window_sum
        return best / k""",
        "java": """        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += nums[i];
        }
        long best = windowSum;
        for (int i = k; i < nums.length; i++) {
            windowSum += nums[i] - nums[i - k];
            if (windowSum > best) {
                best = windowSum;
            }
        }
        return (double) best / k;""",
        "visible": [
            {"nums": [1, 12, -5, -6, 50, 3], "k": 4},
            {"nums": [5], "k": 1},
            {"nums": [-1, -2, -3, -4], "k": 2},
        ],
        "hidden": [
            {"nums": [-10000], "k": 1},
            {"nums": [0, 0, 0, 0, 0], "k": 3},
            {"nums": [10000, 10000, -10000, 10000], "k": 2},
            {"nums": [4, 2, 1, 3, 3], "k": 2},
            {"nums": [-5, -1, -8, -2, -9], "k": 3},
            {"nums": [1, 2, 3, 4, 5, 6, 7], "k": 7},
            {"nums": [7, 4, 5, 8, 8, 3, 9, 8, 7, 6], "k": 7},
            {"nums": _rng_ints(1601, 2000, -10000, 10000), "k": 250},
            {"nums": _rng_ints(1602, 3000, -10000, 10000), "k": 1000},
        ],
    },
    {
        "slug": "17-number-of-subarrays-of-size-k-avg-gte-threshold",
        "title": "Number of Sub-arrays of Size K and Average Greater than or Equal to Threshold",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Bloomberg", "Microsoft"],
        "desc": "Given an array of integers `arr` and two integers `k` and `threshold`, return the number of contiguous subarrays of size `k` whose average is greater than or equal to `threshold`.",
        "cons": [
            "1 <= arr.length <= 10^5",
            "1 <= arr[i] <= 10^4",
            "1 <= k <= arr.length",
            "0 <= threshold <= 10^4",
        ],
        "hints": [
            "Avoid floating-point division: a subarray of length `k` has average `>= threshold` if and only if its sum is `>= k * threshold`.",
            "Slide a fixed window of size `k` across `arr` in O(n) time, counting every window whose sum meets or exceeds `k * threshold`.",
        ],
        "explanations": [
            "Subarrays [2, 5, 5], [5, 5, 5], and [5, 5, 8] have averages 4, 5, and 6 (>= 4), so return 3.",
            "The first 6 subarrays of length 3 all have averages strictly greater than 5, giving 6.",
            "Every length-2 subarray has average 1 < 2, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numOfSubarrays",
        "params": [("arr", "int[]"), ("k", "int"), ("threshold", "int")],
        "ret": "int",
        "py": """        target = k * threshold
        window_sum = sum(arr[:k])
        count = 1 if window_sum >= target else 0
        for i in range(k, len(arr)):
            window_sum += arr[i] - arr[i - k]
            if window_sum >= target:
                count += 1
        return count""",
        "java": """        long target = (long) k * threshold;
        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += arr[i];
        }
        int count = windowSum >= target ? 1 : 0;
        for (int i = k; i < arr.length; i++) {
            windowSum += arr[i] - arr[i - k];
            if (windowSum >= target) {
                count++;
            }
        }
        return count;""",
        "visible": [
            {"arr": [2, 2, 2, 2, 5, 5, 5, 8], "k": 3, "threshold": 4},
            {"arr": [11, 13, 17, 23, 29, 31, 7, 5, 2, 3], "k": 3, "threshold": 5},
            {"arr": [1, 1, 1, 1], "k": 2, "threshold": 2},
        ],
        "hidden": [
            {"arr": [5], "k": 1, "threshold": 5},
            {"arr": [5], "k": 1, "threshold": 6},
            {"arr": [1, 2, 3, 4, 5], "k": 5, "threshold": 3},
            {"arr": [1, 2, 3, 4, 5], "k": 1, "threshold": 0},
            {"arr": [4, 4, 4, 4, 4], "k": 3, "threshold": 4},
            {"arr": [10000] * 100, "k": 100, "threshold": 10000},
            {"arr": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3], "k": 4, "threshold": 4},
            {"arr": _rng_ints(1701, 2000, 1, 10000), "k": 150, "threshold": 5000},
            {"arr": _rng_ints(1702, 3000, 1, 10000), "k": 500, "threshold": 4900},
        ],
    },
    {
        "slug": "18-maximum-consonants-in-k-substring",
        "title": "Maximum Consonants in a K-Length Substring",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Adobe"],
        "desc": "Given a string `s` consisting of lowercase English letters and an integer `k`, return the maximum number of consonant letters in any contiguous substring of `s` with length `k`. Consonants are all lowercase English letters other than `'a'`, `'e'`, `'i'`, `'o'`, and `'u'`.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters.",
            "1 <= k <= s.length",
        ],
        "hints": [
            "Maintain a running count of consonants inside a fixed-size sliding window of length `k`.",
            "As the window shifts right by one position, add 1 if the incoming character is a consonant and subtract 1 if the outgoing character is a consonant.",
        ],
        "explanations": [
            "Substrings 'abc' and 'def' each contain 2 consonants, which is the maximum for k = 3.",
            "All characters in 'aeiou' are vowels, so every substring has 0 consonants.",
            "Every character in 'rhythm' is a consonant, so any length-4 substring has 4 consonants.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxConsonants",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        vowels = {"a", "e", "i", "o", "u"}
        cur = sum(1 for ch in s[:k] if ch not in vowels)
        best = cur
        for i in range(k, len(s)):
            if s[i] not in vowels:
                cur += 1
            if s[i - k] not in vowels:
                cur -= 1
            if cur > best:
                best = cur
                if best == k:
                    return k
        return best""",
        "java": """        int cur = 0;
        for (int i = 0; i < k; i++) {
            if (isConsonant(s.charAt(i))) cur++;
        }
        int best = cur;
        for (int i = k; i < s.length(); i++) {
            if (isConsonant(s.charAt(i))) cur++;
            if (isConsonant(s.charAt(i - k))) cur--;
            if (cur > best) {
                best = cur;
                if (best == k) return k;
            }
        }
        return best;
    }

    private boolean isConsonant(char c) {
        return c != 'a' && c != 'e' && c != 'i' && c != 'o' && c != 'u';""",
        "visible": [
            {"s": "abciiidef", "k": 3},
            {"s": "aeiou", "k": 2},
            {"s": "rhythm", "k": 4},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "z", "k": 1},
            {"s": "leetcode", "k": 3},
            {"s": "aeiobcdfaeiou", "k": 4},
            {"s": "bcdfghjklmnpqrstvwxyz", "k": 21},
            {"s": "aaabbbcccddd", "k": 5},
            {"s": "weallloveyou", "k": 7},
            {"s": _rng_str(1801, 2500, "abcdefghijklmnopqrstuvwxyz"), "k": 100},
            {"s": _rng_str(1802, 4000, "aeiouaeioubcdfg"), "k": 250},
        ],
    },
    {
        "slug": "19-minimum-recolors-to-get-k-consecutive-black-blocks",
        "title": "Minimum Recolors to Get K Consecutive Black Blocks",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Uber"],
        "desc": "You are given a 0-indexed string `blocks` of length `n`, where `blocks[i]` is either `'W'` (white) or `'B'` (black). You are also given an integer `k`, the desired number of consecutive black blocks. In one operation, you can recolor a white block so that it becomes a black block. Return the minimum number of operations needed so that there is at least one occurrence of `k` consecutive black blocks.",
        "cons": [
            "1 <= blocks.length <= 10^5",
            "blocks[i] is either 'W' or 'B'.",
            "1 <= k <= blocks.length",
        ],
        "hints": [
            "To make a length-`k` contiguous substring all `'B'`, you must recolor every `'W'` inside that window.",
            "Slide a fixed window of length `k` across `blocks` and return the minimum count of `'W'` characters in any window.",
        ],
        "explanations": [
            "Recoloring the 3 white blocks in the first 7 characters 'WBBWWBB' yields 'BBBBBBB' in 3 operations.",
            "The substring 'BB' already contains 2 consecutive black blocks, so 0 operations are needed.",
            "All 4 blocks are white, so all 4 must be recolored.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumRecolors",
        "params": [("blocks", "String"), ("k", "int")],
        "ret": "int",
        "py": """        whites = sum(1 for ch in blocks[:k] if ch == "W")
        best = whites
        for i in range(k, len(blocks)):
            if blocks[i] == "W":
                whites += 1
            if blocks[i - k] == "W":
                whites -= 1
            if whites < best:
                best = whites
        return best""",
        "java": """        int whites = 0;
        for (int i = 0; i < k; i++) {
            if (blocks.charAt(i) == 'W') whites++;
        }
        int best = whites;
        for (int i = k; i < blocks.length(); i++) {
            if (blocks.charAt(i) == 'W') whites++;
            if (blocks.charAt(i - k) == 'W') whites--;
            if (whites < best) best = whites;
        }
        return best;""",
        "visible": [
            {"blocks": "WBBWWBBWBW", "k": 7},
            {"blocks": "WBWBBBW", "k": 2},
            {"blocks": "WWWW", "k": 4},
        ],
        "hidden": [
            {"blocks": "B", "k": 1},
            {"blocks": "W", "k": 1},
            {"blocks": "BBBBBB", "k": 6},
            {"blocks": "WWWWWBBBBB", "k": 5},
            {"blocks": "BWBWBWBWBW", "k": 5},
            {"blocks": "WBBWBWBBWBBW", "k": 4},
            {"blocks": "WWBWWBWWBWW", "k": 3},
            {"blocks": _rng_str(1901, 2500, "WB"), "k": 120},
            {"blocks": _rng_str(1902, 4000, "WWB"), "k": 500},
        ],
    },
    {
        "slug": "20-k-radius-subarray-averages",
        "title": "K Radius Subarray Averages",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given a 0-indexed array `nums` of `n` non-negative integers, and an integer `k`. The k-radius average for a subarray of `nums` centered at some index `i` with radius `k` is the average of all elements in `nums` between indices `i - k` and `i + k` inclusive, using integer division (truncating toward zero). If there are fewer than `k` elements before or after index `i`, the k-radius average is `-1`. Return an array `avgs` of length `n` where `avgs[i]` is the k-radius average for index `i`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i], k <= 10^5",
        ],
        "hints": [
            "Each valid center `i` corresponds to a fixed-size window of length `2 * k + 1` spanning `[i - k, i + k]`.",
            "Use a 64-bit integer (`long` in Java) for the running window sum so summing up to `10^5` values of `10^5` never overflows 32-bit `int`.",
        ],
        "explanations": [
            "Indices 0..2 and 6..8 have fewer than 3 neighbors on one side (-1). Centers 3, 4, 5 have floor averages 37/7=5, 32/7=4, and 34/7=4.",
            "With k = 0, every element's 0-radius average is itself, giving [100000].",
            "With k = 100000 and n = 1, the window size 2*k+1 exceeds n, so return [-1].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "getAverages",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        if k == 0:
            return list(nums)
        ans = [-1] * n
        win = 2 * k + 1
        if win > n:
            return ans
        window_sum = sum(nums[:win])
        ans[k] = window_sum // win
        for i in range(win, n):
            window_sum += nums[i] - nums[i - win]
            ans[i - k] = window_sum // win
        return ans""",
        "java": """        int n = nums.length;
        if (k == 0) {
            return Arrays.copyOf(nums, n);
        }
        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        long win = 2L * k + 1;
        if (win > n) {
            return ans;
        }
        int w = (int) win;
        long windowSum = 0;
        for (int i = 0; i < w; i++) {
            windowSum += nums[i];
        }
        ans[k] = (int) (windowSum / w);
        for (int i = w; i < n; i++) {
            windowSum += nums[i] - nums[i - w];
            ans[i - k] = (int) (windowSum / w);
        }
        return ans;""",
        "visible": [
            {"nums": [7, 4, 3, 9, 1, 8, 5, 2, 6], "k": 3},
            {"nums": [100000], "k": 0},
            {"nums": [8], "k": 100000},
        ],
        "hidden": [
            {"nums": [0, 0, 0, 0, 0], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [100000] * 50, "k": 20},
            {"nums": [100000, 99999] * 150, "k": 100},
            {"nums": [10, 20, 30, 40], "k": 0},
            {"nums": _rng_ints(2001, 2000, 0, 100000), "k": 300},
            {"nums": [100000] * 2500, "k": 1000},
        ],
    },
    {
        "slug": "21-maximum-sum-of-distinct-subarrays-with-length-k",
        "title": "Maximum Sum of Distinct Subarrays With Length K",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": "You are given an integer array `nums` of positive integers and an integer `k`. Find the maximum subarray sum of all contiguous subarrays of `nums` that have length `k` and consist of all distinct elements. If no subarray meets these conditions, return `0`.",
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Slide a fixed window of size `k` while maintaining both the running sum (as a 64-bit integer) and a frequency map of elements currently in the window.",
            "A window of length `k` has all distinct elements if and only if the number of keys in the frequency map equals `k`.",
        ],
        "explanations": [
            "Valid distinct length-3 subarrays are [1, 5, 4] (10), [5, 4, 2] (11), and [4, 2, 9] (15); maximum is 15.",
            "The only length-3 subarray [4, 4, 4] has duplicate elements, so return 0.",
            "The entire array [1, 2, 3, 4] is distinct and has sum 10.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "maximumSubarraySum",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        freq: dict[int, int] = {}
        window_sum = 0
        best = 0
        for i, val in enumerate(nums):
            window_sum += val
            freq[val] = freq.get(val, 0) + 1
            if i >= k:
                out = nums[i - k]
                window_sum -= out
                freq[out] -= 1
                if freq[out] == 0:
                    del freq[out]
            if i >= k - 1 and len(freq) == k and window_sum > best:
                best = window_sum
        return best""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        long windowSum = 0;
        long best = 0;
        for (int i = 0; i < nums.length; i++) {
            int val = nums[i];
            windowSum += val;
            freq.merge(val, 1, Integer::sum);
            if (i >= k) {
                int out = nums[i - k];
                windowSum -= out;
                int c = freq.get(out) - 1;
                if (c == 0) {
                    freq.remove(out);
                } else {
                    freq.put(out, c);
                }
            }
            if (i >= k - 1 && freq.size() == k && windowSum > best) {
                best = windowSum;
            }
        }
        return best;""",
        "visible": [
            {"nums": [1, 5, 4, 2, 9, 9, 9], "k": 3},
            {"nums": [4, 4, 4], "k": 3},
            {"nums": [1, 2, 3, 4], "k": 4},
        ],
        "hidden": [
            {"nums": [99], "k": 1},
            {"nums": [9, 9, 9, 1, 2, 3], "k": 3},
            {"nums": [1, 1, 1, 7, 8, 9], "k": 3},
            {"nums": [5, 3, 3, 1, 1], "k": 3},
            {"nums": [1, 2, 1, 3, 4, 2, 3], "k": 4},
            {"nums": [100000 - i for i in range(50)], "k": 50},
            {"nums": [100000, 99999, 99998, 99997, 99996], "k": 5},
            {"nums": _rng_ints(2101, 2000, 1, 100000), "k": 50},
            {"nums": [100000 - (i % 1500) for i in range(3000)], "k": 1500},
        ],
    },
    {
        "slug": "22-minimum-difference-between-highest-and-lowest-of-k-scores",
        "title": "Minimum Difference Between Highest and Lowest of K Scores",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": "You are given a 0-indexed integer array `nums`, where `nums[i]` represents the score of the `i`-th student, and an integer `k`. Pick the scores of any `k` students from the array so that the difference between the highest and the lowest of the `k` scores is minimized. Return the minimum possible difference.",
        "cons": [
            "1 <= k <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Once `nums` is sorted, any optimal choice of `k` elements with minimum spread (`max - min`) can be taken as a contiguous window of length `k`.",
            "Sort `nums` and slide a fixed window of size `k`, tracking the minimum value of `nums[i + k - 1] - nums[i]`.",
        ],
        "explanations": [
            "Only one score [90] is picked, so max - min = 90 - 90 = 0.",
            "Picking scores [7, 9] yields 9 - 7 = 2, the minimum difference among all pairs.",
            "After sorting, the window [86, 87, 91] has spread 91 - 86 = 5, the minimum among all 3-element subsets.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "minimumDifference",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        if k <= 1:
            return 0
        nums.sort()
        best = nums[k - 1] - nums[0]
        for i in range(1, len(nums) - k + 1):
            diff = nums[i + k - 1] - nums[i]
            if diff < best:
                best = diff
        return best""",
        "java": """        if (k <= 1) return 0;
        Arrays.sort(nums);
        int best = nums[k - 1] - nums[0];
        for (int i = 1; i <= nums.length - k; i++) {
            int diff = nums[i + k - 1] - nums[i];
            if (diff < best) best = diff;
        }
        return best;""",
        "visible": [
            {"nums": [90], "k": 1},
            {"nums": [9, 4, 1, 7], "k": 2},
            {"nums": [87, 68, 91, 86, 58, 63, 43, 98, 6, 40], "k": 3},
        ],
        "hidden": [
            {"nums": [0, 100000], "k": 2},
            {"nums": [5, 5, 5, 5, 5], "k": 3},
            {"nums": [10, 20, 30, 40, 50], "k": 5},
            {"nums": [100, 1, 50, 51, 52, 2], "k": 3},
            {"nums": [3, 1, 4, 1, 5, 9, 2, 6], "k": 1},
            {"nums": [20, 200, 300, 1000, 10, 30, 100], "k": 3},
            {"nums": [99999, 100000, 0, 1, 50000], "k": 2},
            {"nums": _rng_ints(2201, 2000, 0, 100000), "k": 50},
            {"nums": _rng_ints(2202, 3000, 0, 100000), "k": 500},
        ],
    },
    {
        "slug": "23-find-the-k-beauty-of-a-number",
        "title": "Find the K-Beauty of a Number",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Adobe"],
        "desc": "The k-beauty of an integer `num` is defined as the number of contiguous substrings of `num` (when written as a base-10 string) of length `k` that represent a non-zero divisor of `num`. Leading zeros in substrings are allowed (for example, `\"04\"` is treated as `4`), while `0` is not a divisor of any value. Given positive integers `num` and `k`, return the k-beauty of `num`.",
        "cons": [
            "1 <= num <= 10^9",
            "1 <= k <= number of digits in num",
        ],
        "hints": [
            "Convert `num` into its decimal string `s` and slide a fixed window of length `k` over its digits.",
            "You can maintain the window's integer value in O(1) per digit via `val = (val * 10 + digit) % 10^k` (using 64-bit `long` in Java), then check `val != 0 && num % val == 0`.",
        ],
        "explanations": [
            "The length-2 substrings of 240 are '24' and '40', both of which divide 240, so return 2.",
            "The length-2 substrings are '43', '30', '00', '04', '43'; only the two '43' substrings divide 430043.",
            "Only the leading '1' divides 1000; the three '0' substrings cannot divide 1000.",
        ],
        "time": "O(d)",
        "space": "O(d)",
        "method": "divisorSubstrings",
        "params": [("num", "int"), ("k", "int")],
        "ret": "int",
        "py": """        s = str(num)
        mod = 10 ** k
        val = 0
        count = 0
        for i, ch in enumerate(s):
            val = (val * 10 + (ord(ch) - 48)) % mod
            if i >= k - 1 and val != 0 and num % val == 0:
                count += 1
        return count""",
        "java": """        String s = Integer.toString(num);
        long mod = 1;
        for (int i = 0; i < k; i++) mod *= 10;
        long val = 0;
        int count = 0;
        for (int i = 0; i < s.length(); i++) {
            val = (val * 10 + (s.charAt(i) - '0')) % mod;
            if (i >= k - 1 && val != 0 && num % val == 0) {
                count++;
            }
        }
        return count;""",
        "visible": [
            {"num": 240, "k": 2},
            {"num": 430043, "k": 2},
            {"num": 1000, "k": 1},
        ],
        "hidden": [
            {"num": 1, "k": 1},
            {"num": 1000000000, "k": 10},
            {"num": 1000000000, "k": 2},
            {"num": 111111, "k": 2},
            {"num": 120, "k": 2},
            {"num": 30003, "k": 3},
            {"num": 999999937, "k": 3},
            {"num": 12481632, "k": 1},
            {"num": 102030405, "k": 2},
        ],
    },
    {
        "slug": "24-defuse-the-bomb",
        "title": "Defuse the Bomb",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Apple", "Bloomberg"],
        "desc": "You have a circular integer array `code` of length `n` and a key `k`. To decrypt the code, replace every element simultaneously according to the following rules: if `k > 0`, replace `code[i]` with the sum of the next `k` elements; if `k < 0`, replace `code[i]` with the sum of the previous `|k|` elements; if `k == 0`, replace `code[i]` with `0`. Because the array is circular, the next element after `code[n - 1]` is `code[0]`, and the previous element before `code[0]` is `code[n - 1]`. Return the decrypted array.",
        "cons": [
            "1 <= code.length <= 10^4",
            "1 <= code[i] <= 1000",
            "-(code.length - 1) <= k <= code.length - 1",
        ],
        "hints": [
            "If `k == 0`, return an array of `n` zeros immediately.",
            "Otherwise, compute the initial window sum for index `0` (`[1..k]` if `k > 0`, or `[n + k..n - 1]` if `k < 0`), then slide both window endpoints forward by 1 modulo `n` for each index `i`.",
        ],
        "explanations": [
            "With k = 3, each index sums the next 3 circular elements: [7+1+4, 1+4+5, 4+5+7, 5+7+1] = [12, 10, 16, 13].",
            "With k = 0, every element is replaced with 0.",
            "With k = -2, each index sums the previous 2 circular elements: [3+9, 2+3, 4+2, 9+4] = [12, 5, 6, 13].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "decrypt",
        "params": [("code", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(code)
        ans = [0] * n
        if k == 0:
            return ans
        start = 1 if k > 0 else n + k
        end = k if k > 0 else n - 1
        window_sum = 0
        for idx in range(start, end + 1):
            window_sum += code[idx % n]
        for i in range(n):
            ans[i] = window_sum
            window_sum -= code[start % n]
            start += 1
            end += 1
            window_sum += code[end % n]
        return ans""",
        "java": """        int n = code.length;
        int[] ans = new int[n];
        if (k == 0) return ans;
        int start = k > 0 ? 1 : n + k;
        int end = k > 0 ? k : n - 1;
        int windowSum = 0;
        for (int idx = start; idx <= end; idx++) {
            windowSum += code[idx % n];
        }
        for (int i = 0; i < n; i++) {
            ans[i] = windowSum;
            windowSum -= code[start % n];
            start++;
            end++;
            windowSum += code[end % n];
        }
        return ans;""",
        "visible": [
            {"code": [5, 7, 1, 4], "k": 3},
            {"code": [1, 2, 3, 4], "k": 0},
            {"code": [2, 4, 9, 3], "k": -2},
        ],
        "hidden": [
            {"code": [42], "k": 0},
            {"code": [10, 20], "k": 1},
            {"code": [10, 20], "k": -1},
            {"code": [1, 2, 3, 4, 5], "k": 4},
            {"code": [1, 2, 3, 4, 5], "k": -4},
            {"code": [1000] * 10, "k": 5},
            {"code": [3, 1, 4, 1, 5, 9, 2], "k": -3},
            {"code": _rng_ints(2401, 1500, 1, 1000), "k": 400},
            {"code": _rng_ints(2402, 2000, 1, 1000), "k": -750},
        ],
    },
    {
        "slug": "25-minimum-swaps-to-group-all-ones-together-ii",
        "title": "Minimum Swaps to Group All 1s Together II",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Uber"],
        "desc": "A swap is defined as taking two distinct positions in an array and swapping the values in them. A circular array is defined as an array where the first element and the last element are considered adjacent. Given a binary circular array `nums` (containing only `0`s and `1`s), return the minimum number of swaps required to group all `1`s present in the array together at any location.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is either 0 or 1.",
        ],
        "hints": [
            "Let `k` be the total number of `1`s in `nums`. In the final state, all `1`s must occupy some circular contiguous window of length `k`.",
            "The minimum swaps for a given length-`k` window equals the number of `0`s in it (`k - onesInWindow`). Slide a circular window of size `k` over `nums` using `i % n` to maximize `onesInWindow`.",
        ],
        "explanations": [
            "There are 3 ones; the window [0, 1, 1] already has 2 ones, so only 1 swap is needed.",
            "There are 5 ones; the best circular window of length 5 contains 3 ones, requiring 5 - 3 = 2 swaps.",
            "The 3 ones at indices 4, 0, and 1 are already contiguous circularly, so 0 swaps are needed.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minSwaps",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        k = sum(nums)
        if k <= 1 or k == n:
            return 0
        ones = sum(nums[:k])
        max_ones = ones
        for i in range(k, n + k - 1):
            ones += nums[i % n] - nums[(i - k) % n]
            if ones > max_ones:
                max_ones = ones
        return k - max_ones""",
        "java": """        int n = nums.length;
        int k = 0;
        for (int v : nums) k += v;
        if (k <= 1 || k == n) return 0;
        int ones = 0;
        for (int i = 0; i < k; i++) ones += nums[i];
        int maxOnes = ones;
        for (int i = k; i < n + k - 1; i++) {
            ones += nums[i % n] - nums[(i - k) % n];
            if (ones > maxOnes) maxOnes = ones;
        }
        return k - maxOnes;""",
        "visible": [
            {"nums": [0, 1, 0, 1, 1, 0, 0]},
            {"nums": [0, 1, 1, 1, 0, 0, 1, 1, 0]},
            {"nums": [1, 1, 0, 0, 1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 1, 1, 1]},
            {"nums": [1, 0, 1, 0, 1, 0]},
            {"nums": [0, 0, 1, 0, 0]},
            {"nums": [1, 0, 0, 0, 1, 1, 0, 1]},
            {"nums": _rng_ints(2501, 2000, 0, 1)},
            {"nums": _rng_ints(2502, 3500, 0, 1)},
        ],
    },
    {
        "slug": "26-sliding-subarray-beauty",
        "title": "Sliding Subarray Beauty",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": "Given an integer array `nums` containing `n` integers, find the beauty of each contiguous subarray of size `k`. The beauty of a subarray is its `x`-th smallest integer (1-indexed) if that integer is negative, or `0` if there are fewer than `x` negative integers in the subarray. Return an integer array of length `n - k + 1` containing the beauty of every length-`k` subarray in order.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "1 <= x <= k",
            "-50 <= nums[i] <= 50",
        ],
        "hints": [
            "Notice the tight value range `-50 <= nums[i] <= 50`: only 50 possible negative values exist!",
            "Maintain a fixed-size frequency array of length 101 (offset by +50) as the window slides, and scan indices `0..49` in O(50) time per window to find the `x`-th smallest negative integer.",
        ],
        "explanations": [
            "Length-3 windows are [1,-1,-3] (2nd smallest -1), [-1,-3,-2] (2nd smallest -2), and [-3,-2,3] (2nd smallest -2).",
            "Each length-2 window has two negative numbers; the 2nd smallest values are -1, -2, -3, -4.",
            "The 1st smallest negatives in each length-2 window are -3, 0 (window [1,2] has no negatives), -3, -3, -3.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "getSubarrayBeauty",
        "params": [("nums", "int[]"), ("k", "int"), ("x", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        cnt = [0] * 101
        ans = [0] * (n - k + 1)
        for i, val in enumerate(nums):
            cnt[val + 50] += 1
            if i >= k:
                cnt[nums[i - k] + 50] -= 1
            if i >= k - 1:
                acc = 0
                beauty = 0
                for v in range(50):
                    acc += cnt[v]
                    if acc >= x:
                        beauty = v - 50
                        break
                ans[i - k + 1] = beauty
        return ans""",
        "java": """        int n = nums.length;
        int[] cnt = new int[101];
        int[] ans = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            cnt[nums[i] + 50]++;
            if (i >= k) {
                cnt[nums[i - k] + 50]--;
            }
            if (i >= k - 1) {
                int acc = 0;
                int beauty = 0;
                for (int v = 0; v < 50; v++) {
                    acc += cnt[v];
                    if (acc >= x) {
                        beauty = v - 50;
                        break;
                    }
                }
                ans[i - k + 1] = beauty;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, -1, -3, -2, 3], "k": 3, "x": 2},
            {"nums": [-1, -2, -3, -4, -5], "k": 2, "x": 2},
            {"nums": [-3, 1, 2, -3, 0, -3], "k": 2, "x": 1},
        ],
        "hidden": [
            {"nums": [0], "k": 1, "x": 1},
            {"nums": [-50], "k": 1, "x": 1},
            {"nums": [5, 10, 15, 20], "k": 2, "x": 1},
            {"nums": [-50, -50, -50, 50, 50], "k": 3, "x": 3},
            {"nums": [-1, 0, -1, 0, -1], "k": 3, "x": 2},
            {"nums": [-10, -20, -30, -40, -50], "k": 5, "x": 3},
            {"nums": [50, -1, -2, 0, -50, 49, -1], "k": 4, "x": 2},
            {"nums": _rng_ints(2601, 1500, -50, 50), "k": 100, "x": 30},
            {"nums": _rng_ints(2602, 2500, -50, 50), "k": 250, "x": 120},
        ],
    },
    {
        "slug": "27-maximum-sum-of-almost-unique-subarray",
        "title": "Maximum Sum of Almost Unique Subarray",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": "You are given an integer array `nums` of positive integers and two positive integers `m` and `k`. A contiguous subarray of `nums` is called almost unique if it contains at least `m` distinct elements. Return the maximum sum of all almost unique subarrays of `nums` of length `k`, or `0` if no such subarray exists.",
        "cons": [
            "1 <= nums.length <= 2 * 10^4",
            "1 <= m <= k <= nums.length",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Maintain a fixed-size sliding window of length `k` along with a running 64-bit sum and a frequency map of elements in the window.",
            "Remove keys from the frequency map whenever their count drops to 0 so `len(freq) >= m` directly tests whether the window is almost unique.",
        ],
        "explanations": [
            "Length-4 subarrays with >= 3 distinct elements are [2, 6, 7, 3] (sum 18), [6, 7, 3, 1] (sum 17), and [7, 3, 1, 7] (sum 18); maximum is 18.",
            "With m = 1, every length-3 window qualifies; [5, 9, 9] has the largest sum 23.",
            "Every length-3 subarray contains only 2 distinct values (1 and 2) < 3, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "maxSum",
        "params": [("nums", "int[]"), ("m", "int"), ("k", "int")],
        "ret": "long",
        "py": """        freq: dict[int, int] = {}
        window_sum = 0
        best = 0
        for i, val in enumerate(nums):
            window_sum += val
            freq[val] = freq.get(val, 0) + 1
            if i >= k:
                out = nums[i - k]
                window_sum -= out
                freq[out] -= 1
                if freq[out] == 0:
                    del freq[out]
            if i >= k - 1 and len(freq) >= m and window_sum > best:
                best = window_sum
        return best""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        long windowSum = 0;
        long best = 0;
        for (int i = 0; i < nums.length; i++) {
            int val = nums[i];
            windowSum += val;
            freq.merge(val, 1, Integer::sum);
            if (i >= k) {
                int out = nums[i - k];
                windowSum -= out;
                int c = freq.get(out) - 1;
                if (c == 0) {
                    freq.remove(out);
                } else {
                    freq.put(out, c);
                }
            }
            if (i >= k - 1 && freq.size() >= m && windowSum > best) {
                best = windowSum;
            }
        }
        return best;""",
        "visible": [
            {"nums": [2, 6, 7, 3, 1, 7], "m": 3, "k": 4},
            {"nums": [5, 9, 9, 2, 4, 5, 4], "m": 1, "k": 3},
            {"nums": [1, 2, 1, 2, 1, 2, 1], "m": 3, "k": 3},
        ],
        "hidden": [
            {"nums": [1000000000], "m": 1, "k": 1},
            {"nums": [1000000000, 1000000000, 999999999], "m": 2, "k": 3},
            {"nums": [1000000000, 1000000000, 1000000000], "m": 2, "k": 2},
            {"nums": [4, 4, 4, 5, 6, 7], "m": 3, "k": 4},
            {"nums": [1, 1, 1, 3], "m": 2, "k": 2},
            {"nums": [9, 8, 7, 6, 5], "m": 5, "k": 5},
            {"nums": [10, 20, 10, 20, 30, 10, 40], "m": 3, "k": 4},
            {"nums": _rng_ints(2701, 2000, 1, 50), "m": 35, "k": 80},
            {"nums": _rng_ints(2702, 2500, 1, 1000000000), "m": 200, "k": 300},
        ],
    },
    {
        "slug": "28-find-subarray-with-minimum-sum-of-size-k",
        "title": "Minimum Sum Subarray of Size K",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs", "Oracle"],
        "desc": "Given an integer array `nums` and a positive integer `k`, find the contiguous subarray of length `k` with the smallest possible sum and return that minimum sum.",
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Compute the sum of the first `k` elements using a 64-bit integer (`long` in Java) to avoid overflow.",
            "Slide the window across the array by adding `nums[i]` and subtracting `nums[i - k]`, updating the minimum sum at each step.",
        ],
        "explanations": [
            "Among length-3 subarrays, [1, 3, 2] has the smallest sum 1 + 3 + 2 = 6.",
            "The length-2 subarray [-2, -5] has the minimum sum -7.",
            "With k = 3 and length 3, the only subarray is the whole array with sum 60.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minSumSubarray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        window_sum = sum(nums[:k])
        best = window_sum
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            if window_sum < best:
                best = window_sum
        return best""",
        "java": """        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += nums[i];
        }
        long best = windowSum;
        for (int i = k; i < nums.length; i++) {
            windowSum += nums[i] - nums[i - k];
            if (windowSum < best) {
                best = windowSum;
            }
        }
        return best;""",
        "visible": [
            {"nums": [2, 1, 5, 1, 3, 2], "k": 3},
            {"nums": [-2, -5, 4, -1, -3], "k": 2},
            {"nums": [10, 20, 30], "k": 3},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [-1000000000, -1000000000, -1000000000], "k": 3},
            {"nums": [1000000000, 1000000000, 1000000000], "k": 2},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [-1, 1, -1, 1, -1], "k": 3},
            {"nums": [100, -50, -50, 100, -99, -2], "k": 2},
            {"nums": _rng_ints(2801, 2000, -1000000000, 1000000000), "k": 200},
            {"nums": _rng_ints(2802, 3000, -100000, 100000), "k": 500},
        ],
    },
    {
        "slug": "29-count-alternating-groups-of-size-k",
        "title": "Alternating Groups II",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Google", "Amazon", "Meta", "Apple"],
        "desc": "There is a circle of red and blue tiles represented by a binary integer array `colors` where `colors[i] == 0` means tile `i` is red and `colors[i] == 1` means tile `i` is blue. An alternating group is any `k` contiguous tiles in the circle with alternating colors (every tile in the group except the first and last has a different color from both its left and right neighbors). Note that since `colors` represents a circle, the first and last tiles are adjacent. Return the number of alternating groups of size `k`.",
        "cons": [
            "3 <= colors.length <= 10^5",
            "0 <= colors[i] <= 1",
            "3 <= k <= colors.length",
        ],
        "hints": [
            "To handle wrap-around cleanly without allocating a doubled array, iterate `i` from `0` to `n + k - 2` and access `colors[i % n]`.",
            "Track `alt`, the length of the current consecutive alternating run ending at `i`. Whenever `alt >= k`, the length-`k` window ending at `i` is a valid alternating group.",
        ],
        "explanations": [
            "The 3 alternating groups of size 3 start at indices 0 ([0,1,0]), 1 ([1,0,1]), and 2 ([0,1,0]).",
            "Wrapping around the circle, groups starting at index 3 ([0,1,0,1,0,1]) and index 4 ([1,0,1,0,1,0]) are valid, giving 2.",
            "No 4 consecutive circular tiles alternate without a repeated adjacent color, so return 0.",
        ],
        "time": "O(n + k)",
        "space": "O(1)",
        "method": "numberOfAlternatingGroups",
        "params": [("colors", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(colors)
        alt = 1
        ans = 0
        for i in range(1, n + k - 1):
            if colors[i % n] != colors[(i - 1) % n]:
                alt += 1
            else:
                alt = 1
            if alt >= k:
                ans += 1
        return ans""",
        "java": """        int n = colors.length;
        int alt = 1;
        int ans = 0;
        for (int i = 1; i < n + k - 1; i++) {
            if (colors[i % n] != colors[(i - 1) % n]) {
                alt++;
            } else {
                alt = 1;
            }
            if (alt >= k) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"colors": [0, 1, 0, 1, 0], "k": 3},
            {"colors": [0, 1, 0, 0, 1, 0, 1], "k": 6},
            {"colors": [1, 1, 0, 1], "k": 4},
        ],
        "hidden": [
            {"colors": [0, 0, 0], "k": 3},
            {"colors": [1, 1, 1], "k": 3},
            {"colors": [0, 1, 0, 1], "k": 3},
            {"colors": [0, 1, 0, 1], "k": 4},
            {"colors": [0, 1, 0, 1, 0, 1], "k": 6},
            {"colors": [0, 1, 0, 1, 1, 0, 1, 0], "k": 4},
            {"colors": [1, 0, 1, 0, 0, 1, 0, 1, 0], "k": 5},
            {"colors": [i % 2 for i in range(2000)], "k": 500},
            {"colors": _rng_ints(2901, 3000, 0, 1), "k": 4},
        ],
    },
    {
        "slug": "30-find-x-sum-of-all-k-long-subarrays",
        "title": "Find X-Sum of All K-Long Subarrays I",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": "You are given an array `nums` of `n` integers and two integers `k` and `x`. The x-sum of a subarray is computed by counting the occurrences of each element in the subarray, keeping only the occurrences of the top `x` most frequent elements (breaking ties in favor of the larger element value), and summing the resulting array. If a subarray has fewer than `x` distinct elements, its x-sum is simply the sum of all its elements. Return an integer array `answer` of length `n - k + 1` where `answer[i]` is the x-sum of `nums[i..i + k - 1]`.",
        "cons": [
            "1 <= nums.length <= 1000",
            "1 <= nums[i] <= 50",
            "1 <= x <= k <= nums.length",
        ],
        "hints": [
            "Maintain a frequency array `freq[1..50]` as a fixed window of size `k` slides across `nums`.",
            "For each window, sort the present `(freq[v], v)` pairs in descending order (frequency first, then value) and sum `freq[v] * v` for the top `x` entries.",
        ],
        "explanations": [
            "Window [1,1,2,2,3,4] keeps 2(x2) and 1(x2) -> 6; [1,2,2,3,4,2] keeps 2(x3) and 4(x1) -> 10; [2,2,3,4,2,3] keeps 2(x3) and 3(x2) -> 12.",
            "Every length-2 window has at most 2 distinct elements, so each x-sum equals the full window sum: [11, 15, 15, 15, 12].",
            "Each window is [5, 5, 5], whose top 1 element contributes 5 * 3 = 15.",
        ],
        "time": "O(n * V log V)",
        "space": "O(n)",
        "method": "findXSum",
        "params": [("nums", "int[]"), ("k", "int"), ("x", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        freq = [0] * 51
        ans = [0] * (n - k + 1)
        for i, val in enumerate(nums):
            freq[val] += 1
            if i >= k:
                freq[nums[i - k]] -= 1
            if i >= k - 1:
                items = [(freq[v], v) for v in range(1, 51) if freq[v] > 0]
                items.sort(reverse=True)
                ans[i - k + 1] = sum(c * v for c, v in items[:x])
        return ans""",
        "java": """        int n = nums.length;
        int[] freq = new int[51];
        int[] ans = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            freq[nums[i]]++;
            if (i >= k) {
                freq[nums[i - k]]--;
            }
            if (i >= k - 1) {
                List<int[]> items = new ArrayList<>();
                for (int v = 1; v <= 50; v++) {
                    if (freq[v] > 0) {
                        items.add(new int[]{freq[v], v});
                    }
                }
                items.sort((a, b) -> a[0] != b[0] ? Integer.compare(b[0], a[0]) : Integer.compare(b[1], a[1]));
                int sum = 0;
                int limit = Math.min(x, items.size());
                for (int j = 0; j < limit; j++) {
                    sum += items.get(j)[0] * items.get(j)[1];
                }
                ans[i - k + 1] = sum;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 1, 2, 2, 3, 4, 2, 3], "k": 6, "x": 2},
            {"nums": [3, 8, 7, 8, 7, 5], "k": 2, "x": 2},
            {"nums": [5, 5, 5, 5], "k": 3, "x": 1},
        ],
        "hidden": [
            {"nums": [50], "k": 1, "x": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 5, "x": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 5, "x": 3},
            {"nums": [2, 2, 1, 1, 3, 3], "k": 4, "x": 1},
            {"nums": [50, 1, 50, 1, 49, 49], "k": 4, "x": 2},
            {"nums": [9, 2, 2], "k": 3, "x": 3},
            {"nums": [10, 10, 20, 20, 30, 30, 10], "k": 5, "x": 2},
            {"nums": _rng_ints(3001, 400, 1, 50), "k": 30, "x": 5},
            {"nums": _rng_ints(3002, 1000, 1, 50), "k": 100, "x": 10},
        ],
    },
    {
        "slug": "31-maximum-sum-of-two-non-overlapping-subarrays",
        "title": "Maximum Sum of Two Non-Overlapping Subarrays",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given an integer array `nums` of non-negative integers and two integers `firstLen` and `secondLen`, return the maximum sum of elements in two non-overlapping contiguous subarrays with lengths `firstLen` and `secondLen`. The subarray of length `firstLen` can occur either before or after the subarray of length `secondLen`, as long as they share no indices.",
        "cons": [
            "1 <= firstLen, secondLen",
            "firstLen + secondLen <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Solve two symmetric cases: length `firstLen` strictly before length `secondLen`, and length `secondLen` strictly before length `firstLen`.",
            "For a helper `best(L, M)`, slide two adjacent windows of lengths `L` and `M` simultaneously while maintaining `maxL`, the maximum sum of any length-`L` window seen before the current length-`M` window.",
        ],
        "explanations": [
            "Choosing [6, 5] (length 2) and [9] (length 1) gives 11 + 9 = 20.",
            "Choosing [3, 8, 1] (length 3) and [8, 9] (length 2) gives 12 + 17 = 29.",
            "Choosing [5, 6, 0, 9] (length 4) and [0, 3, 8] (length 3) gives 20 + 11 = 31.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxSumTwoNoOverlap",
        "params": [("nums", "int[]"), ("firstLen", "int"), ("secondLen", "int")],
        "ret": "int",
        "py": """        def best(L: int, M: int) -> int:
            sum_l = sum(nums[:L])
            sum_m = sum(nums[L : L + M])
            max_l = sum_l
            ans = max_l + sum_m
            for i in range(L + M, len(nums)):
                sum_l += nums[i - M] - nums[i - M - L]
                sum_m += nums[i] - nums[i - M]
                if sum_l > max_l:
                    max_l = sum_l
                if max_l + sum_m > ans:
                    ans = max_l + sum_m
            return ans

        return max(best(firstLen, secondLen), best(secondLen, firstLen))""",
        "java": """        return Math.max(best(nums, firstLen, secondLen), best(nums, secondLen, firstLen));
    }

    private int best(int[] nums, int L, int M) {
        int sumL = 0, sumM = 0;
        for (int i = 0; i < L; i++) sumL += nums[i];
        for (int i = L; i < L + M; i++) sumM += nums[i];
        int maxL = sumL;
        int ans = maxL + sumM;
        for (int i = L + M; i < nums.length; i++) {
            sumL += nums[i - M] - nums[i - M - L];
            sumM += nums[i] - nums[i - M];
            if (sumL > maxL) maxL = sumL;
            if (maxL + sumM > ans) ans = maxL + sumM;
        }
        return ans;""",
        "visible": [
            {"nums": [0, 6, 5, 2, 2, 5, 1, 9, 4], "firstLen": 1, "secondLen": 2},
            {"nums": [3, 8, 1, 3, 2, 1, 8, 9, 0], "firstLen": 3, "secondLen": 2},
            {"nums": [2, 1, 5, 6, 0, 9, 5, 0, 3, 8], "firstLen": 4, "secondLen": 3},
        ],
        "hidden": [
            {"nums": [1, 2], "firstLen": 1, "secondLen": 1},
            {"nums": [0, 0, 0, 0, 0], "firstLen": 2, "secondLen": 3},
            {"nums": [10, 1, 1, 1, 10], "firstLen": 1, "secondLen": 1},
            {"nums": [1, 0, 3], "firstLen": 1, "secondLen": 2},
            {"nums": [8, 20, 6, 2, 20, 17, 6, 3, 20, 8, 12], "firstLen": 5, "secondLen": 4},
            {"nums": [10000] * 10, "firstLen": 4, "secondLen": 6},
            {"nums": [5, 1, 9, 2, 8, 3, 7, 4, 6], "firstLen": 2, "secondLen": 2},
            {"nums": _rng_ints(3101, 1500, 0, 10000), "firstLen": 100, "secondLen": 250},
            {"nums": _rng_ints(3102, 2500, 0, 10000), "firstLen": 400, "secondLen": 300},
        ],
    },
    {
        "slug": "32-maximum-sum-of-three-non-overlapping-subarrays",
        "title": "Maximum Sum of 3 Non-Overlapping Subarrays",
        "difficulty": "Hard",
        "subtopic": "Fixed Window",
        "companies": ["Meta", "Google", "Amazon", "Apple", "Uber"],
        "desc": "Given an integer array `nums` of positive integers and an integer `k`, find three non-overlapping contiguous subarrays of length `k` with the maximum total sum, and return an array of their three starting indices `[i, j, l]` (`i + k <= j` and `j + k <= l`). If multiple answers yield the same maximum sum, return the lexicographically smallest one.",
        "cons": [
            "1 <= nums.length <= 2 * 10^4",
            "1 <= nums[i] <= 65535",
            "1 <= k <= floor(nums.length / 3)",
        ],
        "hints": [
            "First compute the array `w` of all length-`k` window sums (`w[i] = sum(nums[i..i+k-1])`).",
            "Precompute `left[i]` (best index in `0..i` maximizing `w`, keeping the earliest on ties) and `right[i]` (best index in `i..m-1` maximizing `w`, keeping the earliest on ties), then try every valid middle starting index `j` from `k` to `m - 1 - k`.",
        ],
        "explanations": [
            "Subarrays starting at [0, 3, 5] are [1, 2], [2, 6], and [7, 5], giving the maximum sum 3 + 8 + 12 = 23.",
            "Every length-2 subarray sums to 3, so the lexicographically smallest valid triple is [0, 2, 4].",
            "With k = 1, the three largest elements are at indices 4 (11), 5 (17), and 7 (11), giving sum 39.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxSumOfThreeSubarrays",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        m = n - k + 1
        w = [0] * m
        cur = sum(nums[:k])
        w[0] = cur
        for i in range(k, n):
            cur += nums[i] - nums[i - k]
            w[i - k + 1] = cur

        left = [0] * m
        best_idx = 0
        for i in range(m):
            if w[i] > w[best_idx]:
                best_idx = i
            left[i] = best_idx

        right = [0] * m
        best_idx = m - 1
        for i in range(m - 1, -1, -1):
            if w[i] >= w[best_idx]:
                best_idx = i
            right[i] = best_idx

        best_sum = -1
        ans = [0, k, 2 * k]
        for j in range(k, m - k):
            l = left[j - k]
            r = right[j + k]
            total = w[l] + w[j] + w[r]
            if total > best_sum:
                best_sum = total
                ans = [l, j, r]
        return ans""",
        "java": """        int n = nums.length;
        int m = n - k + 1;
        long[] w = new long[m];
        long cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        w[0] = cur;
        for (int i = k; i < n; i++) {
            cur += nums[i] - nums[i - k];
            w[i - k + 1] = cur;
        }

        int[] left = new int[m];
        int bestIdx = 0;
        for (int i = 0; i < m; i++) {
            if (w[i] > w[bestIdx]) bestIdx = i;
            left[i] = bestIdx;
        }

        int[] right = new int[m];
        bestIdx = m - 1;
        for (int i = m - 1; i >= 0; i--) {
            if (w[i] >= w[bestIdx]) bestIdx = i;
            right[i] = bestIdx;
        }

        long bestSum = -1;
        int[] ans = new int[]{0, k, 2 * k};
        for (int j = k; j < m - k; j++) {
            int l = left[j - k];
            int r = right[j + k];
            long total = w[l] + w[j] + w[r];
            if (total > bestSum) {
                bestSum = total;
                ans[0] = l;
                ans[1] = j;
                ans[2] = r;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 1, 2, 6, 7, 5, 1], "k": 2},
            {"nums": [1, 2, 1, 2, 1, 2, 1, 2, 1], "k": 2},
            {"nums": [4, 5, 10, 6, 11, 17, 4, 11, 1, 3], "k": 1},
        ],
        "hidden": [
            {"nums": [5, 5, 5], "k": 1},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 2},
            {"nums": [7, 13, 20, 19, 19, 2, 10, 1, 1, 19], "k": 3},
            {"nums": [65535] * 9, "k": 3},
            {"nums": [1, 1, 1, 10, 10, 1, 1, 10, 10, 1, 10, 10], "k": 2},
            {"nums": [10, 10, 1, 10, 10, 1, 10, 10, 1, 10, 10], "k": 2},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2, 1], "k": 2},
            {"nums": _rng_ints(3201, 1500, 1, 65535), "k": 100},
            {"nums": _rng_ints(3202, 2500, 1, 65535), "k": 300},
        ],
    },
    {
        "slug": "33-find-the-power-of-k-size-subarrays-i",
        "title": "Find the Power of K-Size Subarrays I",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": "You are given an array of integers `nums` of length `n` and a positive integer `k`. The power of a contiguous subarray is defined as its maximum element if all of its elements are consecutive and sorted in strictly ascending order (meaning `sub[j] == sub[j - 1] + 1` for every `j >= 1`), and `-1` otherwise. Return an integer array `results` of length `n - k + 1` where `results[i]` is the power of `nums[i..i + k - 1]`.",
        "cons": [
            "1 <= k <= nums.length <= 10^4",
            "1 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Maintain a counter `consec` recording the length of the current strictly consecutive ascending run (`nums[i] == nums[i - 1] + 1`) ending at index `i`.",
            "For any window ending at `i >= k - 1`, the window is valid if and only if `consec >= k`, in which case its maximum element is simply `nums[i]`.",
        ],
        "explanations": [
            "[1, 2, 3] has power 3 and [2, 3, 4] has power 4; the remaining length-3 subarrays are not consecutive ascending (-1).",
            "No length-4 subarray is strictly consecutive ascending, so return [-1, -1].",
            "Only [2, 3] at indices 1 and 3 are consecutive ascending, giving [-1, 3, -1, 3, -1].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "resultsArray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        ans = [-1] * (n - k + 1)
        consec = 0
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1] + 1:
                consec += 1
            else:
                consec = 1
            if i >= k - 1 and consec >= k:
                ans[i - k + 1] = nums[i]
        return ans""",
        "java": """        int n = nums.length;
        int[] ans = new int[n - k + 1];
        Arrays.fill(ans, -1);
        int consec = 0;
        for (int i = 0; i < n; i++) {
            if (i > 0 && nums[i] == nums[i - 1] + 1) {
                consec++;
            } else {
                consec = 1;
            }
            if (i >= k - 1 && consec >= k) {
                ans[i - k + 1] = nums[i];
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 3, 4, 3, 2, 5], "k": 3},
            {"nums": [2, 2, 2, 2, 2], "k": 4},
            {"nums": [3, 2, 3, 2, 3, 2], "k": 2},
        ],
        "hidden": [
            {"nums": [7], "k": 1},
            {"nums": [5, 1, 9, 2], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
            {"nums": [1, 3, 4, 5, 6, 8, 9, 10], "k": 3},
            {"nums": [10, 11, 12, 12, 13, 14, 15], "k": 3},
            {"nums": [99998, 99999, 100000], "k": 3},
            {"nums": _make_power_arr(3301, 2000), "k": 5},
            {"nums": list(range(1, 3001)), "k": 100},
        ],
    },
    {
        "slug": "34-maximum-fruits-harvested-after-at-most-k-steps",
        "title": "Maximum Fruits Harvested After at Most K Steps",
        "difficulty": "Hard",
        "subtopic": "Fixed Window",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "Fruits are available at some positions on an infinite x-axis. You are given a 2D integer array `fruits` where `fruits[i] = [position_i, amount_i]` denotes `amount_i` fruits at `position_i`. `fruits` is already sorted by `position_i` in strictly ascending order. You are also given an initial position `startPos` and an integer `k`. You can walk left or right along the x-axis by 1 unit per step, taking at most `k` steps in total, and you harvest all fruits at every position you reach. Return the maximum total number of fruits you can harvest.",
        "cons": [
            "1 <= fruits.length <= 10^5",
            "fruits[i].length == 2",
            "0 <= startPos, fruits[i][0] <= 2 * 10^5",
            "fruits[i][0] is strictly increasing.",
            "1 <= fruits[i][1] <= 10^4",
            "0 <= k <= 2 * 10^5",
        ],
        "hints": [
            "Any optimal walk visits a contiguous range of fruit positions `[pos_l, pos_r]`, changing direction at most once.",
            "The minimum steps needed from `startPos` to cover `[pos_l, pos_r]` is `(pos_r - pos_l) + min(|startPos - pos_l|, |startPos - pos_r|)`. Maintain a sliding window `[l, r]` over `fruits` shrinking `l` whenever the minimum steps exceed `k`.",
        ],
        "explanations": [
            "Moving right from 5 to 6 and 8 takes 3 <= 4 steps and harvests 3 + 6 = 9 fruits.",
            "Harvest at 5 (+7), walk left to 4 (+1), then right to 6 (+2) and 7 (+4): 1 + 3 = 4 steps for 14 fruits.",
            "The nearest fruit positions (0 and 6) are 3 steps away from 3, exceeding k = 2, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxTotalFruits",
        "params": [("fruits", "int[][]"), ("startPos", "int"), ("k", "int")],
        "ret": "int",
        "py": """        def min_steps(l: int, r: int) -> int:
            pl, pr = fruits[l][0], fruits[r][0]
            return (pr - pl) + min(abs(startPos - pl), abs(startPos - pr))

        l = 0
        total = 0
        best = 0
        for r in range(len(fruits)):
            total += fruits[r][1]
            while l <= r and min_steps(l, r) > k:
                total -= fruits[l][1]
                l += 1
            if total > best:
                best = total
        return best""",
        "java": """        int l = 0;
        int total = 0;
        int best = 0;
        for (int r = 0; r < fruits.length; r++) {
            total += fruits[r][1];
            while (l <= r && minSteps(fruits[l][0], fruits[r][0], startPos) > k) {
                total -= fruits[l][1];
                l++;
            }
            if (total > best) {
                best = total;
            }
        }
        return best;
    }

    private int minSteps(int pl, int pr, int startPos) {
        return (pr - pl) + Math.min(Math.abs(startPos - pl), Math.abs(startPos - pr));""",
        "visible": [
            {"fruits": [[2, 8], [6, 3], [8, 6]], "startPos": 5, "k": 4},
            {"fruits": [[0, 9], [4, 1], [5, 7], [6, 2], [7, 4], [10, 9]], "startPos": 5, "k": 4},
            {"fruits": [[0, 3], [6, 4], [8, 5]], "startPos": 3, "k": 2},
        ],
        "hidden": [
            {"fruits": [[5, 10]], "startPos": 5, "k": 0},
            {"fruits": [[5, 10]], "startPos": 6, "k": 0},
            {"fruits": [[0, 100], [200000, 100]], "startPos": 100000, "k": 100000},
            {"fruits": [[0, 100], [200000, 100]], "startPos": 100000, "k": 200000},
            {"fruits": [[1, 5], [2, 5], [3, 5], [4, 5]], "startPos": 10, "k": 8},
            {"fruits": [[10, 5], [12, 6], [15, 7], [20, 8]], "startPos": 0, "k": 15},
            {"fruits": [[1, 10], [4, 2], [5, 3], [6, 2], [9, 10]], "startPos": 5, "k": 4},
            {"fruits": _make_fruits(3401, 1200, 200000, 10000), "startPos": 100000, "k": 40000},
            {"fruits": _make_fruits(3402, 2000, 200000, 10000), "startPos": 75000, "k": 60000},
        ],
    },
    {
        "slug": "35-minimum-number-of-flips-to-make-binary-string-alternating",
        "title": "Minimum Number of Flips to Make the Binary String Alternating",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "You are given a binary string `s`. You are allowed to perform two types of operations any number of times: Type-1 removes the first character of `s` and appends it to the end (cyclic rotation) at zero cost; Type-2 picks any character in `s` and flips it (`'0'` to `'1'` or `'1'` to `'0'`) at cost 1. Return the minimum number of Type-2 operations needed to make `s` alternating (no two adjacent characters are equal).",
        "cons": [
            "1 <= s.length <= 10^5",
            "s[i] is either '0' or '1'.",
        ],
        "hints": [
            "Every cyclic rotation of `s` is a length-`n` contiguous window of the doubled string `s + s`.",
            "Slide a fixed window of size `n` across `i = 0 .. 2*n - 2` (indexing `s[i % n]`), tracking mismatches `diff` against the alternating pattern `010101...`. The mismatches against `101010...` is `n - diff`, so take `min(diff, n - diff)`.",
        ],
        "explanations": [
            "Rotating twice gives '100011', which can be turned into '101010' with 2 bit flips.",
            "'010' is already alternating, so 0 flips are required.",
            "Flipping index 1 turns '1110' into '1010' in 1 flip.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minFlips",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        diff = 0
        ans = n
        for i in range(2 * n - 1):
            expected = "0" if (i & 1) == 0 else "1"
            if s[i % n] != expected:
                diff += 1
            if i >= n:
                old_exp = "0" if ((i - n) & 1) == 0 else "1"
                if s[(i - n) % n] != old_exp:
                    diff -= 1
            if i >= n - 1:
                flips = diff if diff < n - diff else n - diff
                if flips < ans:
                    ans = flips
        return ans""",
        "java": """        int n = s.length();
        int diff = 0;
        int ans = n;
        for (int i = 0; i < 2 * n - 1; i++) {
            char expected = (i & 1) == 0 ? '0' : '1';
            if (s.charAt(i % n) != expected) {
                diff++;
            }
            if (i >= n) {
                char oldExp = ((i - n) & 1) == 0 ? '0' : '1';
                if (s.charAt((i - n) % n) != oldExp) {
                    diff--;
                }
            }
            if (i >= n - 1) {
                int flips = Math.min(diff, n - diff);
                if (flips < ans) ans = flips;
            }
        }
        return ans;""",
        "visible": [
            {"s": "111000"},
            {"s": "010"},
            {"s": "1110"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "1"},
            {"s": "00"},
            {"s": "01001001101"},
            {"s": "00000"},
            {"s": "111111"},
            {"s": "1001001"},
            {"s": _rng_str(3501, 2000, "01")},
            {"s": _rng_str(3502, 3501, "01")},
        ],
    },
    {
        "slug": "36-diet-plan-performance",
        "title": "Diet Plan Performance",
        "difficulty": "Easy",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Apple"],
        "desc": "A dieter consumes `calories[i]` calories on the `i`-th day. Given an integer `k`, for every contiguous sequence of `k` consecutive days (`calories[i..i + k - 1]` for `0 <= i <= n - k`), let `T` be the total calories consumed during those `k` days: if `T < lower`, the dieter loses `1` point; if `T > upper`, the dieter gains `1` point; otherwise there is no change. Starting from `0` points, return the total number of points after evaluating all length-`k` windows.",
        "cons": [
            "1 <= k <= calories.length <= 10^5",
            "0 <= calories[i] <= 20000",
            "0 <= lower <= upper",
        ],
        "hints": [
            "Maintain the running sum of a fixed-size sliding window of length `k` using a 64-bit integer (`long` in Java).",
            "For each completed window, decrement `points` if `windowSum < lower` and increment `points` if `windowSum > upper`.",
        ],
        "explanations": [
            "Length-1 windows are 1 (-1), 2 (-1), 3 (0), 4 (+1), and 5 (+1), summing to 0 points.",
            "The single window [3, 2] has sum 5 > 1, earning +1 point.",
            "Length-2 window sums are 11 (+1), 5 (0), and 0 (-1), giving 0 total points.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "dietPlanPerformance",
        "params": [("calories", "int[]"), ("k", "int"), ("lower", "int"), ("upper", "int")],
        "ret": "int",
        "py": """        window_sum = sum(calories[:k])
        points = 0
        if window_sum < lower:
            points -= 1
        elif window_sum > upper:
            points += 1
        for i in range(k, len(calories)):
            window_sum += calories[i] - calories[i - k]
            if window_sum < lower:
                points -= 1
            elif window_sum > upper:
                points += 1
        return points""",
        "java": """        long windowSum = 0;
        for (int i = 0; i < k; i++) {
            windowSum += calories[i];
        }
        int points = 0;
        if (windowSum < lower) points--;
        else if (windowSum > upper) points++;
        for (int i = k; i < calories.length; i++) {
            windowSum += calories[i] - calories[i - k];
            if (windowSum < lower) points--;
            else if (windowSum > upper) points++;
        }
        return points;""",
        "visible": [
            {"calories": [1, 2, 3, 4, 5], "k": 1, "lower": 3, "upper": 3},
            {"calories": [3, 2], "k": 2, "lower": 0, "upper": 1},
            {"calories": [6, 5, 0, 0], "k": 2, "lower": 1, "upper": 5},
        ],
        "hidden": [
            {"calories": [0], "k": 1, "lower": 0, "upper": 0},
            {"calories": [0, 0, 0, 0], "k": 2, "lower": 1, "upper": 10},
            {"calories": [20000, 20000, 20000], "k": 3, "lower": 50000, "upper": 59999},
            {"calories": [10, 10, 10, 10, 10], "k": 3, "lower": 30, "upper": 30},
            {"calories": [1, 100, 1, 100, 1], "k": 2, "lower": 100, "upper": 101},
            {"calories": [5, 10, 15, 20, 25, 30], "k": 3, "lower": 35, "upper": 55},
            {"calories": [100, 200, 300, 400], "k": 4, "lower": 1001, "upper": 2000},
            {"calories": _rng_ints(3601, 2000, 0, 20000), "k": 100, "lower": 950000, "upper": 1050000},
            {"calories": _rng_ints(3602, 3000, 0, 20000), "k": 500, "lower": 4900000, "upper": 5100000},
        ],
    },
    {
        "slug": "37-maximum-number-of-occurrences-of-a-substring",
        "title": "Maximum Number of Occurrences of a Substring",
        "difficulty": "Medium",
        "subtopic": "Fixed Window",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs"],
        "desc": "Given a string `s` of lowercase English letters, return the maximum number of occurrences of any contiguous substring under the following rules: the number of unique characters in the substring must be less than or equal to `maxLetters`, and the substring length must be between `minSize` and `maxSize` inclusive. If no substring satisfies the rules, return `0`.",
        "cons": [
            "1 <= s.length <= 10^5",
            "1 <= maxLetters <= 26",
            "1 <= minSize <= maxSize <= min(26, s.length)",
            "s consists of only lowercase English letters.",
        ],
        "hints": [
            "Any valid substring of length greater than `minSize` contains a prefix of length `minSize` that has at most as many distinct letters and occurs at least as many times.",
            "Therefore you only need to slide a fixed window of size `minSize`, track the count of distinct letters in O(1) per step, and count occurrences of valid length-`minSize` substrings in a hash map.",
        ],
        "explanations": [
            "Substring 'aab' has 2 unique letters (<= 2) and length 3, occurring twice in 'aababcaab'.",
            "Substring 'aaa' has 1 unique letter and length 3, appearing twice (at indices 0 and 1).",
            "Every length-3 substring of 'abcde' has 3 distinct letters > 2, so return 0.",
        ],
        "time": "O(n * minSize)",
        "space": "O(n * minSize)",
        "method": "maxFreq",
        "params": [("s", "String"), ("maxLetters", "int"), ("minSize", "int"), ("maxSize", "int")],
        "ret": "int",
        "py": """        cnt = [0] * 26
        distinct = 0
        sub_counts: dict[str, int] = {}
        best = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= minSize:
                out_idx = ord(s[i - minSize]) - 97
                cnt[out_idx] -= 1
                if cnt[out_idx] == 0:
                    distinct -= 1
            if i >= minSize - 1 and distinct <= maxLetters:
                sub = s[i - minSize + 1 : i + 1]
                c = sub_counts.get(sub, 0) + 1
                sub_counts[sub] = c
                if c > best:
                    best = c
        return best""",
        "java": """        int[] cnt = new int[26];
        int distinct = 0;
        Map<String, Integer> subCounts = new HashMap<>();
        int best = 0;
        for (int i = 0; i < s.length(); i++) {
            int idx = s.charAt(i) - 'a';
            if (cnt[idx] == 0) distinct++;
            cnt[idx]++;
            if (i >= minSize) {
                int outIdx = s.charAt(i - minSize) - 'a';
                cnt[outIdx]--;
                if (cnt[outIdx] == 0) distinct--;
            }
            if (i >= minSize - 1 && distinct <= maxLetters) {
                String sub = s.substring(i - minSize + 1, i + 1);
                int c = subCounts.getOrDefault(sub, 0) + 1;
                subCounts.put(sub, c);
                if (c > best) best = c;
            }
        }
        return best;""",
        "visible": [
            {"s": "aababcaab", "maxLetters": 2, "minSize": 3, "maxSize": 4},
            {"s": "aaaa", "maxLetters": 1, "minSize": 3, "maxSize": 3},
            {"s": "abcde", "maxLetters": 2, "minSize": 3, "maxSize": 3},
        ],
        "hidden": [
            {"s": "a", "maxLetters": 1, "minSize": 1, "maxSize": 1},
            {"s": "aabcabcab", "maxLetters": 2, "minSize": 2, "maxSize": 3},
            {"s": "abcde", "maxLetters": 2, "minSize": 3, "maxSize": 5},
            {"s": "ababababab", "maxLetters": 2, "minSize": 2, "maxSize": 6},
            {"s": "bccaabac", "maxLetters": 2, "minSize": 2, "maxSize": 2},
            {"s": "zzzzzzzzzz", "maxLetters": 1, "minSize": 4, "maxSize": 8},
            {"s": "abacabadabacaba", "maxLetters": 2, "minSize": 3, "maxSize": 5},
            {"s": _rng_str(3701, 2000, "abcd"), "maxLetters": 2, "minSize": 4, "maxSize": 8},
            {"s": _rng_str(3702, 3500, "abc"), "maxLetters": 2, "minSize": 5, "maxSize": 12},
        ],
    },
    {
        "slug": "38-longest-subarray-of-ones-after-deleting-one-element",
        "title": "Longest Subarray of 1s After Deleting One Element",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": "Given a binary array `nums`, you must delete exactly one element from it. Return the length of the longest non-empty contiguous subarray containing only `1`s in the resulting array. Return `0` if there is no such subarray.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is either 0 or 1.",
        ],
        "hints": [
            "Maintain a dynamic sliding window `[l, r]` that contains at most one `0`.",
            "Because exactly one element must always be deleted (either the single `0` inside the window, or one `1` if there are no zeros), the resulting all-ones length for window `[l, r]` is always `r - l`.",
        ],
        "explanations": [
            "Deleting the 0 at index 2 leaves [1, 1, 1], giving length 3.",
            "Deleting the 0 at index 4 merges the two groups of ones into 5 consecutive 1s.",
            "You must delete one element even though all elements are 1, leaving length 2.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        l = 0
        zeros = 0
        best = 0
        for r, val in enumerate(nums):
            if val == 0:
                zeros += 1
            while zeros > 1:
                if nums[l] == 0:
                    zeros -= 1
                l += 1
            if r - l > best:
                best = r - l
        return best""",
        "java": """        int l = 0, zeros = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            if (nums[r] == 0) zeros++;
            while (zeros > 1) {
                if (nums[l] == 0) zeros--;
                l++;
            }
            if (r - l > best) best = r - l;
        }
        return best;""",
        "visible": [
            {"nums": [1, 1, 0, 1]},
            {"nums": [0, 1, 1, 1, 0, 1, 1, 0, 1]},
            {"nums": [1, 1, 1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 0, 0, 0, 0]},
            {"nums": [0, 0, 1, 1]},
            {"nums": [1, 1, 0, 0, 1, 1, 1, 0, 1]},
            {"nums": [1, 0, 1, 0, 1, 0, 1]},
            {"nums": _rng_ints(3801, 2000, 0, 1)},
            {"nums": [1 if i % 7 != 0 else 0 for i in range(3000)]},
        ],
    },
    {
        "slug": "39-maximize-the-confusion-of-an-exam",
        "title": "Maximize the Confusion of an Exam",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": "A teacher is writing a test with `n` true/false questions represented by a string `answerKey`, where `answerKey[i]` is either `'T'` or `'F'`. You are also given an integer `k`, the maximum number of times you may flip a character (`'T'` to `'F'` or `'F'` to `'T'`). Return the maximum number of consecutive `'T'`s or `'F'`s in the answer key after performing at most `k` flips.",
        "cons": [
            "1 <= answerKey.length <= 10^5",
            "answerKey[i] is either 'T' or 'F'.",
            "1 <= k <= answerKey.length",
        ],
        "hints": [
            "A window `[l, r]` can be made all `'T'` or all `'F'` in at most `k` flips if and only if `min(countT, countF) <= k`.",
            "Expand `r` across `answerKey` and shrink `l` whenever `min(countT, countF) > k`, tracking the maximum window length `r - l + 1`.",
        ],
        "explanations": [
            "Flipping both 'F's to 'T' (or both 'T's to 'F') produces 4 consecutive identical answers.",
            "Flipping one 'T' or one 'F' yields 'TTFT' or 'TFFF' with 3 consecutive identical answers.",
            "Flipping the middle 'F' at index 5 yields 'TTFT' + 'TTTT' = 5 consecutive 'T's (or index 2 gives 'TTTTTFTT', also 5).",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxConsecutiveAnswers",
        "params": [("answerKey", "String"), ("k", "int")],
        "ret": "int",
        "py": """        l = 0
        cnt_t = cnt_f = 0
        best = 0
        for r, ch in enumerate(answerKey):
            if ch == "T":
                cnt_t += 1
            else:
                cnt_f += 1
            while cnt_t > k and cnt_f > k:
                if answerKey[l] == "T":
                    cnt_t -= 1
                else:
                    cnt_f -= 1
                l += 1
            if r - l + 1 > best:
                best = r - l + 1
        return best""",
        "java": """        int l = 0, cntT = 0, cntF = 0, best = 0;
        for (int r = 0; r < answerKey.length(); r++) {
            if (answerKey.charAt(r) == 'T') cntT++;
            else cntF++;
            while (cntT > k && cntF > k) {
                if (answerKey.charAt(l) == 'T') cntT--;
                else cntF--;
                l++;
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;""",
        "visible": [
            {"answerKey": "TTFF", "k": 2},
            {"answerKey": "TFFT", "k": 1},
            {"answerKey": "TTFTTFTT", "k": 1},
        ],
        "hidden": [
            {"answerKey": "T", "k": 1},
            {"answerKey": "FFFFF", "k": 2},
            {"answerKey": "TFTFTFTF", "k": 1},
            {"answerKey": "TFTFTFTF", "k": 3},
            {"answerKey": "TTTFFFTTTFFF", "k": 3},
            {"answerKey": "FTFFTFTFTTFTTFTTFFTTFFTTTTTFTTTFTFFTTFFFFFTTTTFTTTTTTTTTFTTFFTTFTFFTTTFFFFFTTTFFTTTTFTFTFFTTFTTTTTTF", "k": 32},
            {"answerKey": "TTFTFFTTFT", "k": 10},
            {"answerKey": _rng_str(3901, 2500, "TF"), "k": 150},
            {"answerKey": _rng_str(3902, 4000, "TTF"), "k": 400},
        ],
    },
    {
        "slug": "40-longest-window-with-max-at-most-twice-min",
        "title": "Longest Subarray Where Max Is At Most Twice Min",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": "Given an array of positive integers `nums`, return the length of the longest contiguous subarray such that the maximum element in the subarray is at most twice the minimum element in the subarray (`max(subarray) <= 2 * min(subarray)`).",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "As a window `[l, r]` shrinks from the left, its maximum can only decrease and its minimum can only increase, so the condition `max <= 2 * min` is monotonic and amenable to a sliding window.",
            "Maintain two monotonic deques storing indices for the current window maximum and minimum in O(1) amortized time per step; use 64-bit arithmetic (`2L * min`) in Java to prevent overflow when `nums[i]` is near `10^9`.",
        ],
        "explanations": [
            "The subarray [9, 10, 11, 12, 15] has min = 9 and max = 15 <= 2 * 9 = 18, giving length 5.",
            "Every adjacent pair (e.g., [1, 2] or [8, 16]) satisfies max == 2 * min, but any 3 elements violate it, so return 2.",
            "No pair of adjacent elements satisfies max <= 2 * min, so the longest valid subarray has length 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestValidSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        max_d = deque()
        min_d = deque()
        l = 0
        best = 0
        for r, val in enumerate(nums):
            while max_d and nums[max_d[-1]] <= val:
                max_d.pop()
            max_d.append(r)
            while min_d and nums[min_d[-1]] >= val:
                min_d.pop()
            min_d.append(r)
            while nums[max_d[0]] > 2 * nums[min_d[0]]:
                l += 1
                if max_d[0] < l:
                    max_d.popleft()
                if min_d[0] < l:
                    min_d.popleft()
            if r - l + 1 > best:
                best = r - l + 1
        return best""",
        "java": """        Deque<Integer> maxD = new ArrayDeque<>();
        Deque<Integer> minD = new ArrayDeque<>();
        int l = 0, best = 0;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            while (!maxD.isEmpty() && nums[maxD.peekLast()] <= val) {
                maxD.pollLast();
            }
            maxD.offerLast(r);
            while (!minD.isEmpty() && nums[minD.peekLast()] >= val) {
                minD.pollLast();
            }
            minD.offerLast(r);
            while (nums[maxD.peekFirst()] > 2L * nums[minD.peekFirst()]) {
                l++;
                if (maxD.peekFirst() < l) maxD.pollFirst();
                if (minD.peekFirst() < l) minD.pollFirst();
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;""",
        "visible": [
            {"nums": [4, 5, 100, 9, 10, 11, 12, 15, 200]},
            {"nums": [1, 2, 4, 8, 16]},
            {"nums": [20, 4, 1, 3]},
        ],
        "hidden": [
            {"nums": [1000000000]},
            {"nums": [500000000, 1000000000, 500000000, 1000000000]},
            {"nums": [499999999, 1000000000, 500000000]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [10, 20, 10, 5, 10, 9, 8, 16, 15]},
            {"nums": [100, 50, 51, 99, 100, 49, 50]},
            {"nums": [2, 4, 3, 6, 5, 10, 9, 18]},
            {"nums": _rng_ints(4001, 2000, 100, 300)},
            {"nums": _rng_ints(4002, 3000, 1, 1000000000)},
        ],
    },
    {
        "slug": "41-shortest-subarray-containing-all-unique-elements",
        "title": "Shortest Subarray Containing All Distinct Elements",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Bloomberg"],
        "desc": "Given a non-empty integer array `nums`, return the length of the shortest contiguous subarray of `nums` that contains at least one occurrence of every distinct integer value present in `nums`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "First count `totalDistinct`, the number of unique values in the entire array `nums`.",
            "Expand a dynamic sliding window `[l, r]` with a frequency map; whenever the window contains all `totalDistinct` values, shrink `l` as far as possible while maintaining validity and record the minimum length.",
        ],
        "explanations": [
            "The distinct values are {1, 3, 4, 7}; the shortest subarray containing all four is [7, 3, 1, 3, 4] of length 5.",
            "The distinct values are {1, 2}; [1, 2] and [2, 1] both have length 2.",
            "There is only 1 distinct value (5), so any single-element subarray of length 1 suffices.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "shortestSubarrayWithAllDistinct",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        need = len(set(nums))
        freq: dict[int, int] = {}
        have = 0
        l = 0
        best = len(nums)
        for r, val in enumerate(nums):
            c = freq.get(val, 0)
            if c == 0:
                have += 1
            freq[val] = c + 1
            while have == need:
                if r - l + 1 < best:
                    best = r - l + 1
                out = nums[l]
                freq[out] -= 1
                if freq[out] == 0:
                    have -= 1
                l += 1
        return best""",
        "java": """        Set<Integer> uniq = new HashSet<>();
        for (int v : nums) uniq.add(v);
        int need = uniq.size();
        Map<Integer, Integer> freq = new HashMap<>();
        int have = 0, l = 0, best = nums.length;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            int c = freq.getOrDefault(val, 0);
            if (c == 0) have++;
            freq.put(val, c + 1);
            while (have == need) {
                if (r - l + 1 < best) best = r - l + 1;
                int out = nums[l];
                int nc = freq.get(out) - 1;
                freq.put(out, nc);
                if (nc == 0) have--;
                l++;
            }
        }
        return best;""",
        "visible": [
            {"nums": [7, 3, 7, 3, 1, 3, 4, 1]},
            {"nums": [1, 2, 2, 1, 1]},
            {"nums": [5, 5, 5, 5]},
        ],
        "hidden": [
            {"nums": [-1000000000]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-1, 0, 1, -1, 0, -1, 1]},
            {"nums": [10, 20, 30, 10, 20, 30, 40]},
            {"nums": [40, 10, 20, 30, 10, 20, 30]},
            {"nums": [1, 1, 2, 2, 3, 3, 2, 1]},
            {"nums": [-1000000000, 1000000000, 0, -1000000000, 1000000000]},
            {"nums": _rng_ints(4101, 2000, -25, 25)},
            {"nums": _rng_ints(4102, 3000, 1, 80)},
        ],
    },
    {
        "slug": "42-frequency-of-the-most-frequent-element",
        "title": "Frequency of the Most Frequent Element",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Uber"],
        "desc": "The frequency of an element is the number of times it occurs in an array. You are given an integer array `nums` of positive integers and an integer `k`. In one operation, you can choose any index of `nums` and increment the element at that index by `1`. Return the maximum possible frequency of an element after performing at most `k` operations.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Sort `nums` in ascending order: to maximize the frequency of target value `nums[r]`, it is always optimal to increment a contiguous block of elements immediately to its left.",
            "Maintain a sliding window `[l, r]` and its 64-bit `windowSum`. The operations required to raise every element in `[l, r]` to `nums[r]` is `nums[r] * (r - l + 1) - windowSum`; shrink `l` whenever this cost exceeds `k`.",
        ],
        "explanations": [
            "Increment 1 three times and 2 two times (5 operations total) to get [4, 4, 4], frequency 3.",
            "Using at most 5 operations, we can make [4, 4], [8, 8], or [13, 13], giving maximum frequency 2.",
            "The smallest difference between any two elements is 3 > 2, so the maximum achievable frequency is 1.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maxFrequency",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        nums.sort()
        l = 0
        window_sum = 0
        best = 1
        for r, val in enumerate(nums):
            window_sum += val
            while val * (r - l + 1) - window_sum > k:
                window_sum -= nums[l]
                l += 1
            if r - l + 1 > best:
                best = r - l + 1
        return best""",
        "java": """        Arrays.sort(nums);
        int l = 0, best = 1;
        long windowSum = 0;
        for (int r = 0; r < nums.length; r++) {
            windowSum += nums[r];
            while ((long) nums[r] * (r - l + 1) - windowSum > k) {
                windowSum -= nums[l];
                l++;
            }
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;""",
        "visible": [
            {"nums": [1, 2, 4], "k": 5},
            {"nums": [1, 4, 8, 13], "k": 5},
            {"nums": [3, 9, 6], "k": 2},
        ],
        "hidden": [
            {"nums": [10], "k": 1},
            {"nums": [5, 5, 5, 5], "k": 1},
            {"nums": [1, 1, 1, 2, 2, 4], "k": 2},
            {"nums": [1, 100000], "k": 99999},
            {"nums": [1, 100000], "k": 99998},
            {"nums": [10, 20, 30, 40, 50], "k": 100},
            {"nums": [99999, 100000] * 100, "k": 100},
            {"nums": _rng_ints(4201, 2000, 1, 100000), "k": 50000},
            {"nums": _rng_ints(4202, 3000, 1, 10000), "k": 100000},
        ],
    },
    {
        "slug": "43-longest-nice-subarray",
        "title": "Longest Nice Subarray",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "You are given an array `nums` consisting of positive integers. A contiguous subarray of `nums` is called nice if the bitwise AND of every pair of elements at different positions in the subarray is equal to `0`. Return the length of the longest nice subarray. Note that subarrays of length `1` are always considered nice.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Every pair of elements in a window has bitwise AND equal to 0 if and only if no two elements in the window share a set bit.",
            "Maintain `usedBits`, the bitwise OR of all elements currently in `[l, r]`. While `(usedBits & nums[r]) != 0`, remove `nums[l]` with `usedBits ^= nums[l]` and advance `l`, then include `nums[r]` with `usedBits |= nums[r]`.",
        ],
        "explanations": [
            "The subarray [3, 8, 48] has binary representations 000011, 001000, and 110000 with no overlapping set bits, giving length 3.",
            "Every adjacent pair shares at least bit 0 (all are odd), so the longest nice subarray has length 1.",
            "All 5 elements are distinct powers of two with completely disjoint bits, giving length 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestNiceSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        used_bits = 0
        l = 0
        best = 1
        for r, val in enumerate(nums):
            while (used_bits & val) != 0:
                used_bits ^= nums[l]
                l += 1
            used_bits |= val
            if r - l + 1 > best:
                best = r - l + 1
        return best""",
        "java": """        int usedBits = 0, l = 0, best = 1;
        for (int r = 0; r < nums.length; r++) {
            int val = nums[r];
            while ((usedBits & val) != 0) {
                usedBits ^= nums[l];
                l++;
            }
            usedBits |= val;
            if (r - l + 1 > best) best = r - l + 1;
        }
        return best;""",
        "visible": [
            {"nums": [1, 3, 8, 48, 10]},
            {"nums": [3, 1, 5, 11, 13]},
            {"nums": [1, 2, 4, 8, 16]},
        ],
        "hidden": [
            {"nums": [1000000000]},
            {"nums": [1 << i for i in range(30)]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [1, 2, 4, 1, 8, 16, 32]},
            {"nums": [5, 2, 8, 16, 4, 1]},
            {"nums": [536870912, 268435456, 134217728, 67108864, 1]},
            {"nums": [1, 2, 3, 4, 8, 16, 32, 3]},
            {"nums": _make_nice_arr(4301, 2000)},
            {"nums": _make_nice_arr(4302, 3000)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(16, 44))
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

        # Ensure all 12 test inputs are distinct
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

    print(f"Generated {len(TASKS)} sliding-window problems (16-43) cleanly.")


if __name__ == "__main__":
    main()
