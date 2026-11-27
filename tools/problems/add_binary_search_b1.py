#!/usr/bin/env python3
"""Generate binary-search problems 17-44 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "binary-search"

ALLOWED_SUBTOPICS = {
    "Standard Bisect",
    "Rotated Array",
    "Search on Answer Space",
    "Matrix Binary Search",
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


def _rng_sorted_letters(seed: int, n: int, alpha: str = "abcdefghijklmnopqrstuvwxyz") -> list[str]:
    r = random.Random(seed)
    chars = [r.choice(alpha) for _ in range(n)]
    chars[0] = alpha[0]
    chars[-1] = alpha[-1]
    chars.sort()
    return chars


def _rng_single_non_dup(seed: int, pairs: int, single_pos_frac: float) -> list[int]:
    r = random.Random(seed)
    vals = sorted(r.sample(range(0, 100000), pairs + 1))
    single_idx = max(0, min(pairs, int(pairs * single_pos_frac)))
    out: list[int] = []
    for i, v in enumerate(vals):
        out.append(v)
        if i != single_idx:
            out.append(v)
    return out


def _rng_strict_inc(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return sorted(r.sample(range(lo, hi + 1), n))


def _rng_non_dec(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return sorted(r.randint(lo, hi) for _ in range(n))


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_mountain(seed: int, n: int, peak_idx: int) -> list[int]:
    r = random.Random(seed)
    left = sorted(r.sample(range(0, 900000), peak_idx))
    right = sorted(r.sample(range(0, 900000), n - 1 - peak_idx), reverse=True)
    peak = max(left[-1] if left else 0, right[0] if right else 0) + r.randint(1, 50000)
    return left + [peak] + right


def _rng_intervals_unique_starts(seed: int, n: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    starts = r.sample(range(lo, hi - 100), n)
    out = []
    for s in starts:
        e = s + r.randint(0, min(500, hi - s))
        out.append([s, e])
    return out


def _rng_majority(seed: int, n: int, target: int, make_maj: bool) -> list[int]:
    r = random.Random(seed)
    count = (n // 2) + (1 if make_maj else 0)
    others = n - count
    arr = [target] * count
    for _ in range(others):
        v = r.randint(1, 1000000)
        if v == target:
            v += 1
        arr.append(v)
    arr.sort()
    return arr


def _rng_snapshot(seed: int, length: int, u_count: int, q_count: int) -> dict:
    r = random.Random(seed)
    seen: set[tuple[int, int]] = set()
    updates: list[list[int]] = []
    snap = 0
    for _ in range(u_count):
        if r.random() < 0.35:
            snap += r.randint(1, 15)
        idx = r.randint(0, length - 1)
        if (snap, idx) in seen:
            snap += 1
        seen.add((snap, idx))
        val = r.randint(-100000, 100000)
        updates.append([snap, idx, val])
    max_snap = snap + 10
    queries: list[list[int]] = []
    for _ in range(q_count):
        idx = r.randint(0, length - 1)
        qs = r.randint(0, max_snap)
        queries.append([idx, qs])
    return {"length": length, "updates": updates, "queries": queries}


def _rotate_right(arr: list[int], k: int) -> list[int]:
    n = len(arr)
    if n == 0:
        return []
    k %= n
    return arr[n - k :] + arr[: n - k]


def _rng_rotated_inc(seed: int, n: int, lo: int, hi: int, k: int) -> list[int]:
    arr = _rng_strict_inc(seed, n, lo, hi)
    return _rotate_right(arr, k)


def _rng_rotated_non_dec(seed: int, n: int, lo: int, hi: int, k: int) -> list[int]:
    arr = _rng_non_dec(seed, n, lo, hi)
    return _rotate_right(arr, k)


def _rng_rotated_desc(seed: int, n: int, lo: int, hi: int, k: int) -> list[int]:
    arr = list(reversed(_rng_strict_inc(seed, n, lo, hi)))
    return _rotate_right(arr, k)


TASKS: list[dict] = [
    # 17
    {
        "slug": "17-find-smallest-letter-greater-than-target",
        "title": "Find Smallest Letter Greater Than Target",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "LinkedIn"],
        "desc": "You are given an array of lowercase English letters `letters` sorted in non-decreasing order, and a target character `target`. There are at least two different characters in `letters`. Return the smallest character in `letters` that is lexicographically strictly greater than `target`. If no such character exists, wrap around and return the first character `letters[0]`. You must write an algorithm with `O(log n)` runtime complexity.",
        "cons": [
            "2 <= letters.length <= 10^4",
            "letters[i] is a lowercase English letter ('a' to 'z').",
            "letters is sorted in non-decreasing order.",
            "letters contains at least two different characters.",
            "target is a lowercase English letter ('a' to 'z').",
        ],
        "hints": [
            "Because `letters` is sorted, use binary search (upper bound) to find the first index `i` where `letters[i] > target`.",
            "If `i == letters.length`, no letter is strictly greater than `target`, so wrap around using `letters[i % letters.length]`.",
        ],
        "explanations": [
            "The smallest character in ['c', 'f', 'j'] strictly greater than 'a' is 'c'.",
            "We need strictly greater than 'c', so 'c' itself does not qualify; the next character is 'f'.",
            "No character in ['x', 'x', 'y', 'y'] is greater than 'z', so we wrap around and return letters[0] = 'x'.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "nextGreatestLetter",
        "params": [("letters", "char[]"), ("target", "char")],
        "ret": "char",
        "py": """        lo, hi = 0, len(letters)
        while lo < hi:
            mid = (lo + hi) // 2
            if letters[mid] <= target:
                lo = mid + 1
            else:
                hi = mid
        return letters[lo % len(letters)]""",
        "java": """        int lo = 0, hi = letters.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (letters[mid] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return letters[lo % letters.length];""",
        "brute": """        for c in letters:
            if c > target:
                return c
        return letters[0]""",
        "visible": [
            {"letters": ["c", "f", "j"], "target": "a"},
            {"letters": ["c", "f", "j"], "target": "c"},
            {"letters": ["x", "x", "y", "y"], "target": "z"},
        ],
        "hidden": [
            {"letters": ["a", "b"], "target": "a"},
            {"letters": ["a", "b"], "target": "b"},
            {"letters": ["c", "f", "j"], "target": "d"},
            {"letters": ["c", "f", "j"], "target": "j"},
            {"letters": ["e", "e", "e", "e", "n", "n"], "target": "e"},
            {"letters": ["b", "b", "b", "m", "m", "z"], "target": "a"},
            {"letters": ["a", "a", "a", "z"], "target": "y"},
            {"letters": _rng_sorted_letters(1701, 2000), "target": "m"},
            {"letters": _rng_sorted_letters(1702, 3000, "abcde"), "target": "e"},
        ],
    },
    # 18
    {
        "slug": "18-single-element-in-a-sorted-array",
        "title": "Single Element in a Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "You are given a sorted integer array `nums` consisting of only integers where every element appears exactly twice, except for one element which appears exactly once. Return the single element that appears only once. Your solution must run in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums.length is odd.",
            "0 <= nums[i] <= 10^5",
            "nums is sorted in non-decreasing order.",
        ],
        "hints": [
            "Before the single element, every pair starts at an even index (`nums[2k] == nums[2k + 1]`). After the single element, pairs start at odd indices.",
            "Force `mid` to be even (decrement by 1 if odd). If `nums[mid] == nums[mid + 1]`, the single element lies to the right (`lo = mid + 2`); otherwise it is at or to the left of `mid` (`hi = mid`).",
        ],
        "explanations": [
            "Every number except 2 appears twice, so 2 is the unique element.",
            "Pairs (3,3), (7,7), and (11,11) surround the single element 10.",
            "With a single-element array [5], the unique element is 5.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "singleNonDuplicate",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if mid % 2 == 1:
                mid -= 1
            if nums[mid] == nums[mid + 1]:
                lo = mid + 2
            else:
                hi = mid
        return nums[lo]""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if ((mid & 1) == 1) {
                mid--;
            }
            if (nums[mid] == nums[mid + 1]) {
                lo = mid + 2;
            } else {
                hi = mid;
            }
        }
        return nums[lo];""",
        "brute": """        ans = 0
        for x in nums:
            ans ^= x
        return ans""",
        "visible": [
            {"nums": [1, 1, 2, 3, 3, 4, 4, 8, 8]},
            {"nums": [3, 3, 7, 7, 10, 11, 11]},
            {"nums": [5]},
        ],
        "hidden": [
            {"nums": [0, 1, 1]},
            {"nums": [1, 1, 2]},
            {"nums": [1, 2, 2, 3, 3, 4, 4]},
            {"nums": [1, 1, 2, 2, 3, 3, 9]},
            {"nums": [0, 0, 5, 5, 6, 7, 7, 8, 8]},
            {"nums": [10, 10, 20, 20, 30, 30, 40, 50, 50, 60, 60]},
            {"nums": [100000]},
            {"nums": _rng_single_non_dup(1801, 1200, 0.27)},
            {"nums": _rng_single_non_dup(1802, 1800, 0.83)},
        ],
    },
    # 19
    {
        "slug": "19-valid-perfect-square",
        "title": "Valid Perfect Square",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Amazon", "Google", "LinkedIn", "Apple"],
        "desc": "Given a positive integer `num`, return `true` if `num` is a perfect square, and `false` otherwise. A perfect square is an integer that is the square of an integer (there exists an integer `x` such that `x * x == num`). You must solve this in `O(log num)` time without using any built-in square root library function.",
        "cons": [
            "1 <= num <= 2^31 - 1",
        ],
        "hints": [
            "The square function `f(x) = x * x` is strictly increasing for positive integers `x`, so you can binary search for `x` in `[1, num]`.",
            "In fixed-width integer languages like Java, compute `mid * mid` using 64-bit `long` arithmetic to prevent 32-bit integer overflow.",
        ],
        "explanations": [
            "4 * 4 = 16, so 16 is a perfect square and we return true.",
            "3^2 = 9 < 14 < 16 = 4^2, so no integer squares to 14.",
            "1 * 1 = 1, so 1 is a perfect square.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "isPerfectSquare",
        "params": [("num", "int")],
        "ret": "boolean",
        "py": """        lo, hi = 1, num
        while lo <= hi:
            mid = (lo + hi) // 2
            sq = mid * mid
            if sq == num:
                return True
            if sq < num:
                lo = mid + 1
            else:
                hi = mid - 1
        return False""",
        "java": """        long lo = 1, hi = num;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long sq = mid * mid;
            if (sq == num) {
                return true;
            }
            if (sq < num) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return false;""",
        "brute": """        r = math.isqrt(num)
        return r * r == num""",
        "visible": [
            {"num": 16},
            {"num": 14},
            {"num": 1},
        ],
        "hidden": [
            {"num": 2},
            {"num": 4},
            {"num": 9},
            {"num": 808201},
            {"num": 808202},
            {"num": 100000000},
            {"num": 2147395600},
            {"num": 2147395599},
            {"num": 2147483647},
        ],
    },
    # 20
    {
        "slug": "20-arranging-coins",
        "title": "Arranging Coins",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Amazon", "Google", "Atlassian", "Bloomberg"],
        "desc": "You have `n` coins and want to build a staircase consisting of `k` rows where the `i`-th row (1-indexed) contains exactly `i` coins. The last row of the staircase may be incomplete. Given the integer `n`, return the number of complete rows of the staircase you can build. Solve this in `O(log n)` time using binary search.",
        "cons": [
            "1 <= n <= 2^31 - 1",
        ],
        "hints": [
            "Building `k` complete rows requires `k * (k + 1) / 2` coins, which increases monotonically with `k`.",
            "Binary search for the largest `k` in `[1, n]` such that `k * (k + 1) / 2 <= n`, using 64-bit `long` arithmetic in Java to avoid overflow.",
        ],
        "explanations": [
            "Row 1 uses 1 coin and row 2 uses 2 coins (total 3 <= 5); row 3 needs 3 more coins (total 6 > 5), so 2 complete rows are formed.",
            "Rows 1, 2, and 3 use 1 + 2 + 3 = 6 <= 8 coins; row 4 would need 10 > 8 coins, so 3 complete rows are formed.",
            "A single coin completes exactly 1 row.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "arrangeCoins",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        lo, hi = 1, n
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            need = mid * (mid + 1) // 2
            if need <= n:
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans""",
        "java": """        long lo = 1, hi = n;
        long ans = 0;
        while (lo <= hi) {
            long mid = lo + (hi - lo) / 2;
            long need = mid * (mid + 1) / 2;
            if (need <= n) {
                ans = mid;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return (int) ans;""",
        "brute": """        return (math.isqrt(1 + 8 * n) - 1) // 2""",
        "visible": [
            {"n": 5},
            {"n": 8},
            {"n": 1},
        ],
        "hidden": [
            {"n": 2},
            {"n": 3},
            {"n": 6},
            {"n": 10},
            {"n": 15},
            {"n": 1804289383},
            {"n": 2147450880},
            {"n": 2147450879},
            {"n": 2147483647},
        ],
    },
    # 21
    {
        "slug": "21-kth-missing-positive-number",
        "title": "Kth Missing Positive Number",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Meta", "Amazon", "Google", "Apple", "Microsoft"],
        "desc": "Given an array `arr` of positive integers sorted in strictly increasing order and a positive integer `k`, return the `k`-th positive integer that is missing from `arr`. You must write an algorithm with `O(log n)` runtime complexity.",
        "cons": [
            "1 <= arr.length <= 10^4",
            "1 <= arr[i] <= 10^5",
            "1 <= k <= 10^5",
            "arr[i] < arr[j] for 0 <= i < j < arr.length",
        ],
        "hints": [
            "Before index `i`, there are `arr[i] - (i + 1)` missing positive integers, and this count is non-decreasing with `i`.",
            "Binary search for the first index `lo` where `arr[lo] - (lo + 1) >= k`. Exactly `lo` elements of `arr` are smaller than the answer, so the `k`-th missing positive integer is `lo + k`.",
        ],
        "explanations": [
            "The missing positive integers are [1, 5, 6, 8, 9, 10, ...], and the 5th one is 9.",
            "No positive integers are missing before 4, so the missing ones are [5, 6, 7, ...], making 6 the 2nd missing positive integer.",
            "Positive integers 1, 2, 3, 4 are all missing before 5, so the 3rd missing positive integer is 3.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findKthPositive",
        "params": [("arr", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] - (mid + 1) < k:
                lo = mid + 1
            else:
                hi = mid
        return lo + k""",
        "java": """        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] - (mid + 1) < k) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo + k;""",
        "brute": """        s = set(arr)
        x = 1
        rem = k
        while True:
            if x not in s:
                rem -= 1
                if rem == 0:
                    return x
            x += 1""",
        "visible": [
            {"arr": [2, 3, 4, 7, 11], "k": 5},
            {"arr": [1, 2, 3, 4], "k": 2},
            {"arr": [5, 6, 7], "k": 3},
        ],
        "hidden": [
            {"arr": [1], "k": 1},
            {"arr": [2], "k": 1},
            {"arr": [2], "k": 2},
            {"arr": [1, 3, 5, 7, 9], "k": 4},
            {"arr": [1, 3, 5, 7, 9], "k": 10},
            {"arr": [10, 20, 30], "k": 9},
            {"arr": [10, 20, 30], "k": 10},
            {"arr": _rng_strict_inc(2101, 2000, 1, 20000), "k": 5432},
            {"arr": _rng_strict_inc(2102, 3000, 1, 100000), "k": 99999},
        ],
    },
    # 22
    {
        "slug": "22-peak-index-in-a-mountain-array",
        "title": "Peak Index in a Mountain Array",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Bloomberg"],
        "desc": "You are given an integer mountain array `arr` of length `n >= 3` whose values strictly increase up to a peak element at index `i` (`0 < i < n - 1`) and then strictly decrease afterward (`arr[0] < arr[1] < ... < arr[i - 1] < arr[i] > arr[i + 1] > ... > arr[n - 1]`). Return the peak index `i`. Your solution must run in `O(log n)` time.",
        "cons": [
            "3 <= arr.length <= 10^5",
            "0 <= arr[i] <= 10^6",
            "arr is guaranteed to be a mountain array.",
        ],
        "hints": [
            "Compare `arr[mid]` with `arr[mid + 1]` to determine whether `mid` is on the ascending slope or descending slope.",
            "If `arr[mid] < arr[mid + 1]`, the peak must be strictly to the right (`lo = mid + 1`); otherwise the peak is at or to the left of `mid` (`hi = mid`).",
        ],
        "explanations": [
            "The peak value 1 is at index 1.",
            "The array rises from 0 to 2 at index 1 and then strictly decreases.",
            "The values strictly increase up to 12 at index 3 and strictly decrease afterward.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "peakIndexInMountainArray",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(arr) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] < arr[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        return lo""",
        "java": """        int lo = 0, hi = arr.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] < arr[mid + 1]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;""",
        "brute": """        best = 0
        for i in range(1, len(arr)):
            if arr[i] > arr[best]:
                best = i
        return best""",
        "visible": [
            {"arr": [0, 1, 0]},
            {"arr": [0, 2, 1, 0]},
            {"arr": [1, 4, 7, 12, 9, 3]},
        ],
        "hidden": [
            {"arr": [0, 10, 5, 2]},
            {"arr": [1, 2, 3, 4, 5, 0]},
            {"arr": [0, 100, 90, 80, 70, 60]},
            {"arr": [3, 5, 3, 2, 0]},
            {"arr": [24, 69, 100, 99, 79, 78, 67, 36, 26, 19]},
            {"arr": [0, 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1, 0]},
            {"arr": [10, 20, 30, 1000000, 999999]},
            {"arr": _rng_mountain(2201, 2000, 317)},
            {"arr": _rng_mountain(2202, 3000, 2411)},
        ],
    },
    # 23
    {
        "slug": "23-missing-element-in-sorted-array",
        "title": "Missing Element in Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Meta", "Google", "Amazon", "Microsoft"],
        "desc": "Given an integer array `nums` sorted in strictly increasing order and a positive integer `k`, return the `k`-th missing integer starting from the leftmost number `nums[0]` of the array (that is, the `k`-th integer strictly greater than `nums[0]` that does not appear in `nums`). You must solve this in `O(log n)` time.",
        "cons": [
            "1 <= nums.length <= 5 * 10^4",
            "-10^7 <= nums[i] <= 10^7",
            "nums is sorted in strictly increasing order.",
            "1 <= k <= 10^8",
        ],
        "hints": [
            "Define `missing(i) = nums[i] - nums[0] - i`, which gives the exact count of missing integers strictly between `nums[0]` and `nums[i]`.",
            "Binary search for the smallest index `lo` in `[0, n]` such that `missing(lo) >= k` (treating `lo == n` as infinity). Since `lo` elements of `nums` precede the answer, return `nums[0] + lo - 1 + k`.",
        ],
        "explanations": [
            "Starting from 4, the missing numbers are 5, 6, 8, 11, ...; the 1st missing number is 5.",
            "Starting from 4, the 3rd missing number in [5, 6, 8, 11, ...] is 8.",
            "Starting from 1, the missing numbers are 3, 5, 6, ...; the 3rd missing number is 6.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "missingElement",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums)
        base = nums[0]
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] - base - mid < k:
                lo = mid + 1
            else:
                hi = mid
        return base + lo - 1 + k""",
        "java": """        int lo = 0, hi = nums.length;
        long base = nums[0];
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            long missing = (long) nums[mid] - base - mid;
            if (missing < k) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return (int) (base + lo - 1 + k);""",
        "brute": """        rem = k
        for i in range(1, len(nums)):
            gap = nums[i] - nums[i - 1] - 1
            if rem <= gap:
                return nums[i - 1] + rem
            rem -= gap
        return nums[-1] + rem""",
        "visible": [
            {"nums": [4, 7, 9, 10], "k": 1},
            {"nums": [4, 7, 9, 10], "k": 3},
            {"nums": [1, 2, 4], "k": 3},
        ],
        "hidden": [
            {"nums": [10], "k": 1},
            {"nums": [10], "k": 50},
            {"nums": [-5, -2, 0, 4], "k": 2},
            {"nums": [-5, -2, 0, 4], "k": 5},
            {"nums": [-10000000, 10000000], "k": 10000000},
            {"nums": [2, 3, 4, 5, 6], "k": 4},
            {"nums": [1, 100, 200], "k": 98},
            {"nums": _rng_strict_inc(2301, 2000, -50000, 50000), "k": 12345},
            {"nums": _rng_strict_inc(2302, 3000, -1000000, 1000000), "k": 100000000},
        ],
    },
    # 24
    {
        "slug": "24-h-index-ii",
        "title": "H-Index II",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": "Given an integer array `citations` sorted in non-decreasing order where `citations[i]` is the number of citations a researcher received for their `i`-th paper, return the researcher's h-index. A researcher has index `h` if at least `h` of their `n` papers have at least `h` citations each, and `h` is as large as possible. You must write an algorithm that runs in `O(log n)` time.",
        "cons": [
            "1 <= citations.length <= 10^5",
            "0 <= citations[i] <= 10^5",
            "citations is sorted in non-decreasing order.",
        ],
        "hints": [
            "At index `i`, there are `n - i` papers with citations at least `citations[i]`.",
            "Binary search for the smallest index `lo` in `[0, n]` where `citations[lo] >= n - lo`. The h-index is then `n - lo`.",
        ],
        "explanations": [
            "Papers with citations [3, 5, 6] give 3 papers with at least 3 citations each, so h-index is 3.",
            "Papers with citations [2, 100] give 2 papers with at least 2 citations each, so h-index is 2.",
            "All papers have 0 citations, so the h-index is 0.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "hIndex",
        "params": [("citations", "int[]")],
        "ret": "int",
        "py": """        n = len(citations)
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if citations[mid] >= n - mid:
                hi = mid
            else:
                lo = mid + 1
        return n - lo""",
        "java": """        int n = citations.length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (citations[mid] >= n - mid) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return n - lo;""",
        "brute": """        n = len(citations)
        for i, c in enumerate(citations):
            if c >= n - i:
                return n - i
        return 0""",
        "visible": [
            {"citations": [0, 1, 3, 5, 6]},
            {"citations": [1, 2, 100]},
            {"citations": [0, 0, 0]},
        ],
        "hidden": [
            {"citations": [0]},
            {"citations": [1]},
            {"citations": [100]},
            {"citations": [1, 1, 1, 1]},
            {"citations": [4, 4, 4, 4]},
            {"citations": [0, 0, 4, 4]},
            {"citations": [0, 1, 2, 3, 4, 5, 6, 7]},
            {"citations": _rng_non_dec(2401, 2000, 0, 1500)},
            {"citations": _rng_non_dec(2402, 3000, 0, 5000)},
        ],
    },
    # 25
    {
        "slug": "25-find-right-interval",
        "title": "Find Right Interval",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Salesforce", "Oracle"],
        "desc": "You are given an array of `intervals`, where `intervals[i] = [start_i, end_i]` and each `start_i` is unique. The right interval for an interval `i` is an interval `j` (note that `j` may equal `i`) such that `start_j >= end_i` and `start_j` is minimized. Return an array of right interval indices for each interval `i`. If no right interval exists for interval `i`, put `-1` at index `i`.",
        "cons": [
            "1 <= intervals.length <= 2 * 10^4",
            "intervals[i].length == 2",
            "-10^6 <= start_i <= end_i <= 10^6",
            "The start point of each interval is unique.",
        ],
        "hints": [
            "Record each interval's `(start_i, originalIndex)` and sort these pairs by `start_i`.",
            "For every interval `i`, binary search the sorted start points for the smallest `start_j >= end_i` and output its original index (or `-1` if none exists).",
        ],
        "explanations": [
            "Only one interval [1, 2] exists and its start 1 < 2, so its right interval is -1.",
            "For [3, 4] there is none (-1); for [2, 3], [3, 4] at index 0 has start 3 >= 3; for [1, 2], [2, 3] at index 1 has start 2 >= 2.",
            "Only [2, 3] has a right interval, namely [3, 4] at index 2; the others have no interval starting at or after 4.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "findRightInterval",
        "params": [("intervals", "int[][]")],
        "ret": "int[]",
        "py": """        n = len(intervals)
        starts = sorted((intervals[i][0], i) for i in range(n))
        keys = [s for s, _ in starts]
        ans = [-1] * n
        for i, (_, end) in enumerate(intervals):
            pos = bisect.bisect_left(keys, end)
            if pos < n:
                ans[i] = starts[pos][1]
        return ans""",
        "java": """        int n = intervals.length;
        int[][] starts = new int[n][2];
        for (int i = 0; i < n; i++) {
            starts[i][0] = intervals[i][0];
            starts[i][1] = i;
        }
        Arrays.sort(starts, Comparator.comparingInt(a -> a[0]));
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) {
            int target = intervals[i][1];
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (starts[mid][0] < target) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            ans[i] = lo < n ? starts[lo][1] : -1;
        }
        return ans;""",
        "brute": """        n = len(intervals)
        ans = [-1] * n
        for i in range(n):
            end = intervals[i][1]
            best_s = None
            best_j = -1
            for j in range(n):
                if intervals[j][0] >= end:
                    if best_s is None or intervals[j][0] < best_s:
                        best_s = intervals[j][0]
                        best_j = j
            ans[i] = best_j
        return ans""",
        "visible": [
            {"intervals": [[1, 2]]},
            {"intervals": [[3, 4], [2, 3], [1, 2]]},
            {"intervals": [[1, 4], [2, 3], [3, 4]]},
        ],
        "hidden": [
            {"intervals": [[5, 5]]},
            {"intervals": [[-10, -5], [-5, 0], [0, 5]]},
            {"intervals": [[10, 20], [1, 2], [3, 4], [5, 6]]},
            {"intervals": [[1, 1], [3, 4], [2, 2]]},
            {"intervals": [[-1000000, -1000000], [1000000, 1000000]]},
            {"intervals": [[4, 5], [2, 3], [1, 2], [5, 5], [3, 4]]},
            {"intervals": [[0, 10], [2, 5], [6, 8], [9, 9], [11, 12]]},
            {"intervals": _rng_intervals_unique_starts(2501, 600, -5000, 5000)},
            {"intervals": _rng_intervals_unique_starts(2502, 1200, -100000, 100000)},
        ],
    },
    # 26
    {
        "slug": "26-successful-pairs-of-spells-and-potions",
        "title": "Successful Pairs of Spells and Potions",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Amazon", "Google", "Microsoft", "Meta", "Uber"],
        "desc": "You are given two positive integer arrays `spells` and `potions` of lengths `n` and `m` respectively, where `spells[i]` represents the strength of the `i`-th spell and `potions[j]` represents the strength of the `j`-th potion. You are also given a 64-bit integer `success`. A spell and potion pair `(i, j)` is considered successful if `spells[i] * potions[j] >= success`. Return an integer array `pairs` of length `n` where `pairs[i]` is the number of potions that will form a successful pair with the `i`-th spell.",
        "cons": [
            "1 <= spells.length, potions.length <= 10^5",
            "1 <= spells[i], potions[i] <= 10^5",
            "1 <= success <= 10^10",
        ],
        "hints": [
            "Sort a copy of `potions` in ascending order so that for any spell strength `s`, the valid potions form a suffix of the sorted array.",
            "For each spell `s`, binary search for the smallest index `lo` where `s * sortedPotions[lo] >= success` (using 64-bit `long` multiplication in Java). The count of successful potions is `m - lo`.",
        ],
        "explanations": [
            "For spell 5, products are [5, 10, 15, 20, 25] (4 >= 7); for 1, [1..5] (0 >= 7); for 3, [3, 6, 9, 12, 15] (3 >= 7).",
            "For spell 3, products [24, 15, 24] have 2 >= 16; for 1, 0 >= 16; for 2, [16, 10, 16] has 2 >= 16.",
            "Products with spell 10 are [10, 50, 100], of which 2 are >= 50.",
        ],
        "time": "O((n + m) log m)",
        "space": "O(m)",
        "method": "successfulPairs",
        "params": [("spells", "int[]"), ("potions", "int[]"), ("success", "long")],
        "ret": "int[]",
        "py": """        sorted_potions = sorted(potions)
        m = len(sorted_potions)
        ans = []
        for s in spells:
            need = (success + s - 1) // s
            idx = bisect.bisect_left(sorted_potions, need)
            ans.append(m - idx)
        return ans""",
        "java": """        int m = potions.length;
        int[] sorted = Arrays.copyOf(potions, m);
        Arrays.sort(sorted);
        int[] ans = new int[spells.length];
        for (int i = 0; i < spells.length; i++) {
            long s = spells[i];
            int lo = 0, hi = m;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (s * sorted[mid] >= success) {
                    hi = mid;
                } else {
                    lo = mid + 1;
                }
            }
            ans[i] = m - lo;
        }
        return ans;""",
        "brute": """        ans = []
        for s in spells:
            c = 0
            for p in potions:
                if s * p >= success:
                    c += 1
            ans.append(c)
        return ans""",
        "visible": [
            {"spells": [5, 1, 3], "potions": [1, 2, 3, 4, 5], "success": 7},
            {"spells": [3, 1, 2], "potions": [8, 5, 8], "success": 16},
            {"spells": [10], "potions": [1, 5, 10], "success": 50},
        ],
        "hidden": [
            {"spells": [1], "potions": [1], "success": 1},
            {"spells": [1], "potions": [1], "success": 2},
            {"spells": [100000, 99999], "potions": [100000, 99999, 100000], "success": 10000000000},
            {"spells": [100000, 50000], "potions": [50000, 100000], "success": 5000000000},
            {"spells": [2, 2, 2], "potions": [5, 5, 5, 5], "success": 10},
            {"spells": [2, 2, 2], "potions": [5, 5, 5, 5], "success": 11},
            {"spells": [1, 2, 3, 4, 5], "potions": [10, 20, 30], "success": 1},
            {"spells": _rng_ints(2601, 600, 1, 100000), "potions": _rng_ints(2602, 800, 1, 100000), "success": 2500000000},
            {"spells": _rng_ints(2603, 1000, 1, 100000), "potions": _rng_ints(2604, 1000, 1, 100000), "success": 7500000000},
        ],
    },
    # 27
    {
        "slug": "27-special-array-with-x-elements-gte-x",
        "title": "Special Array With X Elements Greater Than or Equal X",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Amazon", "Google", "Microsoft", "Adobe"],
        "desc": "You are given an array `nums` of non-negative integers. `nums` is considered special if there exists a number `x` such that there are exactly `x` numbers in `nums` that are greater than or equal to `x`. Notice that `x` does not have to be an element in `nums`. Return `x` if the array is special, otherwise return `-1`. It can be proven that if `nums` is special, the value for `x` is unique.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Sort a copy of `nums`. For any candidate `x` in `[1, n]`, the count of elements `>= x` is `n - lower_bound(nums, x)`.",
            "As `x` increases, `count(x)` is non-increasing while `x` strictly increases, so you can binary search `x` in `[1, n]` to check whether `count(x) == x`.",
        ],
        "explanations": [
            "There are 2 values (3 and 5) that are greater than or equal to 2, so x = 2.",
            "For x = 0 there are 2 elements >= 0, and for x >= 1 there are 0 elements >= x, so no valid x exists.",
            "There are exactly 3 values (4, 3, and 4) greater than or equal to 3, so x = 3.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "specialArray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        arr = sorted(nums)
        n = len(arr)
        lo, hi = 1, n
        while lo <= hi:
            mid = (lo + hi) // 2
            cnt = n - bisect.bisect_left(arr, mid)
            if cnt == mid:
                return mid
            if cnt > mid:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        int lo = 1, hi = n;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int l = 0, r = n;
            while (l < r) {
                int m = (l + r) >>> 1;
                if (arr[m] < mid) {
                    l = m + 1;
                } else {
                    r = m;
                }
            }
            int cnt = n - l;
            if (cnt == mid) {
                return mid;
            }
            if (cnt > mid) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1;""",
        "brute": """        n = len(nums)
        for x in range(n + 1):
            if sum(1 for v in nums if v >= x) == x:
                return x
        return -1""",
        "visible": [
            {"nums": [3, 5]},
            {"nums": [0, 0]},
            {"nums": [0, 4, 3, 0, 4]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [100]},
            {"nums": [3, 6, 7, 7, 0]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [0, 0, 1, 2, 2]},
            {"nums": [500] * 500 + [0] * 1000},
            {"nums": _rng_ints(2701, 2000, 0, 3000)},
        ],
    },
    # 28
    {
        "slug": "28-maximum-count-of-positive-and-negative-integer",
        "title": "Maximum Count of Positive Integer and Negative Integer",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "Given an array `nums` sorted in non-decreasing order, return the maximum between the number of positive integers and the number of negative integers. Note that `0` is neither positive nor negative. Solve this in `O(log n)` time.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^6 <= nums[i] <= 10^6",
            "nums is sorted in non-decreasing order.",
        ],
        "hints": [
            "Because `nums` is sorted, all negative numbers appear as a prefix and all positive numbers appear as a suffix, separated by any zeros.",
            "Use lower bound for `0` to get the count of negative integers (`bisect_left(nums, 0)`) and upper bound for `0` to get the count of positive integers (`n - bisect_right(nums, 0)`).",
        ],
        "explanations": [
            "There are 3 negative integers (-2, -1, -1) and 3 positive integers (1, 2, 3), so max(3, 3) = 3.",
            "There are 3 negative integers and 2 positive integers (zeros are excluded), so max(3, 2) = 3.",
            "All 4 integers are positive and 0 are negative, so max(4, 0) = 4.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "maximumCount",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        neg = bisect.bisect_left(nums, 0)
        pos = len(nums) - bisect.bisect_right(nums, 0)
        return max(neg, pos)""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] < 0) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int neg = lo;
        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] <= 0) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pos = n - lo;
        return Math.max(neg, pos);""",
        "brute": """        neg = sum(1 for x in nums if x < 0)
        pos = sum(1 for x in nums if x > 0)
        return max(neg, pos)""",
        "visible": [
            {"nums": [-2, -1, -1, 1, 2, 3]},
            {"nums": [-3, -2, -1, 0, 0, 1, 2]},
            {"nums": [5, 20, 66, 1314]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [-1]},
            {"nums": [1]},
            {"nums": [-10, -5, -1, 0, 0]},
            {"nums": [0, 0, 1, 2, 3, 4]},
            {"nums": [-1000000, -1, 0, 1000000]},
            {"nums": _rng_non_dec(2801, 2000, -50, 50)},
            {"nums": _rng_non_dec(2802, 3000, -1000, 1000)},
        ],
    },
    # 29
    {
        "slug": "29-fixed-point-in-sorted-array",
        "title": "Fixed Point in Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Uber", "Amazon", "Google", "Apple"],
        "desc": "Given an array of distinct integers `arr` sorted in strictly increasing order, return the smallest 0-based index `i` that satisfies `arr[i] == i`. If no such index exists, return `-1`. You must write an algorithm with `O(log n)` runtime complexity.",
        "cons": [
            "1 <= arr.length <= 10^5",
            "-10^9 <= arr[i] <= 10^9",
            "arr is sorted in strictly increasing order.",
        ],
        "hints": [
            "Because `arr` is strictly increasing with integer values, `arr[i + 1] >= arr[i] + 1`, which implies `arr[i] - i` is monotonically non-decreasing.",
            "Binary search for the smallest index `lo` where `arr[lo] >= lo`. Return `lo` if `lo < n` and `arr[lo] == lo`, otherwise `-1`.",
        ],
        "explanations": [
            "For i = 3, arr[3] = 3, and no earlier index satisfies arr[i] == i.",
            "At index 0, arr[0] = 0, which is the smallest valid fixed point.",
            "No index i satisfies arr[i] == i, so return -1.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "fixedPoint",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if arr[mid] < mid:
                lo = mid + 1
            else:
                hi = mid
        return lo if lo < len(arr) and arr[lo] == lo else -1""",
        "java": """        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] < mid) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return (lo < arr.length && arr[lo] == lo) ? lo : -1;""",
        "brute": """        for i, v in enumerate(arr):
            if v == i:
                return i
        return -1""",
        "visible": [
            {"arr": [-10, -5, 0, 3, 7]},
            {"arr": [0, 2, 5, 8, 17]},
            {"arr": [-10, -5, 3, 4, 7, 9]},
        ],
        "hidden": [
            {"arr": [0]},
            {"arr": [1]},
            {"arr": [-1]},
            {"arr": [-10, -5, 2, 3, 4, 5]},
            {"arr": [-3, -2, -1, 0, 1, 5]},
            {"arr": [0, 1, 2, 3, 4]},
            {"arr": [-1000000000, 1000000000]},
            {"arr": list(range(-500, 1500))},
            {"arr": [-1000 + i for i in range(1000)] + [1000 + i for i in range(1500)]},
        ],
    },
    # 30
    {
        "slug": "30-check-if-majority-element-in-sorted-array",
        "title": "Check If a Number Is Majority Element in a Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Standard Bisect",
        "companies": ["Salesforce", "Amazon", "Google", "Microsoft"],
        "desc": "Given an integer array `nums` sorted in non-decreasing order and an integer `target`, return `true` if `target` is a majority element of `nums`, or `false` otherwise. A majority element in an array `nums` of length `n` is an element that appears strictly more than `floor(n / 2)` times. Solve this in `O(log n)` time.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i], target <= 10^9",
            "nums is sorted in non-decreasing order.",
        ],
        "hints": [
            "Because `nums` is sorted, all occurrences of `target` form a contiguous block starting at `first = lower_bound(nums, target)`.",
            "The block has length strictly greater than `n // 2` if and only if `first + n // 2 < n` and `nums[first + n // 2] == target`.",
        ],
        "explanations": [
            "The value 5 appears 5 times out of 9 elements, and 5 > 9 // 2 = 4, so return true.",
            "The value 101 appears 2 times out of 4 elements, which is not strictly greater than 4 // 2 = 2, so return false.",
            "The value 7 appears 1 time out of 1 element, and 1 > 1 // 2 = 0, so return true.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "isMajorityElement",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "boolean",
        "py": """        n = len(nums)
        first = bisect.bisect_left(nums, target)
        idx = first + n // 2
        return idx < n and nums[idx] == target""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int idx = lo + n / 2;
        return idx < n && nums[idx] == target;""",
        "brute": """        return nums.count(target) > len(nums) // 2""",
        "visible": [
            {"nums": [2, 4, 5, 5, 5, 5, 5, 6, 6], "target": 5},
            {"nums": [10, 100, 101, 101], "target": 101},
            {"nums": [7], "target": 7},
        ],
        "hidden": [
            {"nums": [7], "target": 8},
            {"nums": [1, 1], "target": 1},
            {"nums": [1, 2], "target": 1},
            {"nums": [1, 2, 2], "target": 2},
            {"nums": [2, 2, 3, 4], "target": 2},
            {"nums": [1, 1, 1, 2, 2], "target": 1},
            {"nums": [1000000000, 1000000000, 1000000000], "target": 1000000000},
            {"nums": _rng_majority(3001, 2500, 424242, True), "target": 424242},
            {"nums": _rng_majority(3002, 2500, 424242, False), "target": 424242},
        ],
    },
    # 31
    {
        "slug": "31-batch-snapshot-array-queries",
        "title": "Batch Snapshot Array Queries",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Oracle", "Bloomberg"],
        "desc": "An integer array of size `length` initially has every entry set to `0`. You are given `updates`, where `updates[i] = [snapId, index, val]` sets the entry at `index` to `val` at snapshot `snapId`. The `updates` array is ordered in non-decreasing order of `snapId`, and there is at most one update for any `(snapId, index)` pair. You are also given `queries`, where `queries[j] = [index, snapId]` asks for the value at `index` at snapshot `snapId` — namely, the value from the latest update to `index` with `updateSnapId <= snapId`, or `0` if no such update occurred. Return an integer array containing the result for each query in order.",
        "cons": [
            "1 <= length <= 5 * 10^4",
            "0 <= updates.length <= 2 * 10^4",
            "1 <= queries.length <= 2 * 10^4",
            "0 <= snapId <= 10^9",
            "0 <= index < length",
            "-10^9 <= val <= 10^9",
            "updates is sorted in non-decreasing order of snapId, with unique (snapId, index) pairs.",
        ],
        "hints": [
            "Group updates by `index`, storing each index's timeline as parallel sorted lists of `(snapId, val)`. Since `updates` is already in non-decreasing `snapId` order with unique `(snapId, index)` pairs, each index's snapshot IDs are strictly increasing.",
            "For each query `[index, snapId]`, use binary search (`upper_bound`) on that index's snapshot IDs to locate the last entry with `updateSnapId <= snapId` (returning `0` if none exists).",
        ],
        "explanations": [
            "Index 0 has value 5 at snap 0 and 6 from snap 1 onward; index 1 is never updated (0); index 2 is 0 before snap 2 and 9 at snap 2.",
            "With no updates at all, every index remains at its initial value 0 across all snapshots.",
            "Index 3 is 0 at snap 0, -4 at snaps 1-2, and 7 at snap 3; index 1 becomes 2 at snap 5.",
        ],
        "time": "O(U + Q log U)",
        "space": "O(U)",
        "method": "snapshotQueries",
        "params": [("length", "int"), ("updates", "int[][]"), ("queries", "int[][]")],
        "ret": "int[]",
        "py": """        snaps = defaultdict(list)
        vals = defaultdict(list)
        for snap_id, idx, val in updates:
            snaps[idx].append(snap_id)
            vals[idx].append(val)
        ans = []
        for idx, q_snap in queries:
            s_list = snaps.get(idx)
            if not s_list:
                ans.append(0)
            else:
                pos = bisect.bisect_right(s_list, q_snap) - 1
                ans.append(vals[idx][pos] if pos >= 0 else 0)
        return ans""",
        "java": """        Map<Integer, List<Integer>> snaps = new HashMap<>();
        Map<Integer, List<Integer>> vals = new HashMap<>();
        for (int[] u : updates) {
            snaps.computeIfAbsent(u[1], k -> new ArrayList<>()).add(u[0]);
            vals.computeIfAbsent(u[1], k -> new ArrayList<>()).add(u[2]);
        }
        int[] ans = new int[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int idx = queries[i][0];
            int qSnap = queries[i][1];
            List<Integer> sList = snaps.get(idx);
            if (sList == null) {
                ans[i] = 0;
                continue;
            }
            int lo = 0, hi = sList.size();
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (sList.get(mid) <= qSnap) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            ans[i] = lo > 0 ? vals.get(idx).get(lo - 1) : 0;
        }
        return ans;""",
        "brute": """        ans = []
        for q_idx, q_snap in queries:
            val = 0
            for u_snap, u_idx, u_val in updates:
                if u_snap > q_snap:
                    break
                if u_idx == q_idx:
                    val = u_val
            ans.append(val)
        return ans""",
        "visible": [
            {
                "length": 3,
                "updates": [[0, 0, 5], [1, 0, 6], [2, 2, 9]],
                "queries": [[0, 0], [0, 1], [0, 5], [1, 2], [2, 1], [2, 2]],
            },
            {
                "length": 2,
                "updates": [],
                "queries": [[0, 0], [1, 10]],
            },
            {
                "length": 4,
                "updates": [[1, 3, -4], [3, 3, 7], [5, 1, 2]],
                "queries": [[3, 0], [3, 2], [3, 3], [1, 5]],
            },
        ],
        "hidden": [
            {
                "length": 1,
                "updates": [[0, 0, 100]],
                "queries": [[0, 0], [0, 1000000000]],
            },
            {
                "length": 5,
                "updates": [[10, 2, 42], [20, 2, 0], [30, 2, -99]],
                "queries": [[2, 9], [2, 10], [2, 19], [2, 20], [2, 25], [2, 30], [2, 100]],
            },
            {
                "length": 50000,
                "updates": [[5, 49999, 1000000000], [1000000000, 0, -1000000000]],
                "queries": [[49999, 4], [49999, 5], [0, 999999999], [0, 1000000000]],
            },
            {
                "length": 3,
                "updates": [[0, 0, 1], [0, 1, 2], [0, 2, 3], [1, 0, 4], [1, 2, 6]],
                "queries": [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1]],
            },
            {
                "length": 4,
                "updates": [[2, 1, 10], [4, 1, 20], [6, 1, 30], [8, 1, 40], [10, 1, 50]],
                "queries": [[1, 0], [1, 1], [1, 2], [1, 5], [1, 7], [1, 10], [1, 11]],
            },
            {
                "length": 2,
                "updates": [[100, 0, 7]],
                "queries": [[0, 50], [1, 100], [0, 100]],
            },
            {
                "length": 10,
                "updates": [[i, i % 10, i * 3 - 10] for i in range(0, 40, 2)],
                "queries": [[i % 10, i] for i in range(42)],
            },
            _rng_snapshot(3101, 50, 800, 800),
            _rng_snapshot(3102, 200, 1200, 1200),
        ],
    },
    # 32
    {
        "slug": "32-count-the-number-of-fair-pairs",
        "title": "Count the Number of Fair Pairs",
        "difficulty": "Medium",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs", "Bloomberg"],
        "desc": "Given a 0-indexed integer array `nums` of size `n` and two integers `lower` and `upper`, return the number of fair pairs `(i, j)` such that `0 <= i < j < n` and `lower <= nums[i] + nums[j] <= upper`. Because the answer can exceed a 32-bit signed integer, return it as a 64-bit integer.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= lower <= upper <= 10^9",
        ],
        "hints": [
            "Because addition is commutative, sorting a copy of `nums` does not change the number of unordered pairs `(i, j)` with `i < j` whose sum lies in `[lower, upper]`.",
            "After sorting, for each index `i`, valid partners `j > i` satisfy `lower - nums[i] <= nums[j] <= upper - nums[i]`. Use `lower_bound` and `upper_bound` on the subarray `[i + 1, n)` to count them in `O(log n)` time.",
        ],
        "explanations": [
            "The 6 fair pairs (i, j) are (0,3), (0,4), (0,5), (1,3), (1,4), and (1,5), with sums in [3, 6].",
            "Only pair (2, 3) with values 9 + 2 = 11 satisfies 11 <= sum <= 11.",
            "A single element cannot form any pair (i < j), so the count is 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countFairPairs",
        "params": [("nums", "int[]"), ("lower", "int"), ("upper", "int")],
        "ret": "long",
        "py": """        arr = sorted(nums)
        n = len(arr)
        ans = 0
        for i in range(n - 1):
            lo = bisect.bisect_left(arr, lower - arr[i], i + 1, n)
            hi = bisect.bisect_right(arr, upper - arr[i], i + 1, n)
            ans += hi - lo
        return ans""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        long ans = 0;
        for (int i = 0; i < n - 1; i++) {
            long minNeed = (long) lower - arr[i];
            long maxNeed = (long) upper - arr[i];
            int l = i + 1, r = n;
            while (l < r) {
                int mid = (l + r) >>> 1;
                if (arr[mid] < minNeed) {
                    l = mid + 1;
                } else {
                    r = mid;
                }
            }
            int left = l;
            l = i + 1;
            r = n;
            while (l < r) {
                int mid = (l + r) >>> 1;
                if (arr[mid] <= maxNeed) {
                    l = mid + 1;
                } else {
                    r = mid;
                }
            }
            ans += l - left;
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                s = a + nums[j]
                if lower <= s <= upper:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [0, 1, 7, 4, 4, 5], "lower": 3, "upper": 6},
            {"nums": [1, 7, 9, 2, 5], "lower": 11, "upper": 11},
            {"nums": [5], "lower": 0, "upper": 10},
        ],
        "hidden": [
            {"nums": [0, 0, 0, 0, 0], "lower": 0, "upper": 0},
            {"nums": [-5, -5, -5, -5], "lower": -12, "upper": -12},
            {"nums": [-5, -5, -5, -5], "lower": -10, "upper": -10},
            {"nums": [-1000000000, 1000000000, 0, -1000000000, 1000000000], "lower": -1000000000, "upper": 1000000000},
            {"nums": [1000000000, 1000000000, 1000000000], "lower": 1000000000, "upper": 1000000000},
            {"nums": [-10, -3, 0, 4, 8, 12], "lower": -5, "upper": 5},
            {"nums": [3, 3, 3, 4, 4, 5], "lower": 6, "upper": 8},
            {"nums": _rng_ints(3201, 700, -1000, 1000), "lower": -500, "upper": 500},
            {"nums": _rng_ints(3202, 1200, -100000, 100000), "lower": -50000, "upper": 80000},
        ],
    },
    # 33
    {
        "slug": "33-find-kth-element-of-two-sorted-arrays",
        "title": "Kth Element of Two Sorted Arrays",
        "difficulty": "Hard",
        "subtopic": "Standard Bisect",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Goldman Sachs"],
        "desc": "Given two integer arrays `nums1` and `nums2` of sizes `m` and `n` sorted in non-decreasing order, and a 1-indexed integer `k` (`1 <= k <= m + n`), return the `k`-th smallest element in the combined sorted array of all elements from `nums1` and `nums2`. Your algorithm must run in `O(log(min(m, n)))` time and `O(1)` extra space.",
        "cons": [
            "0 <= nums1.length, nums2.length <= 10^5",
            "1 <= nums1.length + nums2.length <= 2 * 10^5",
            "-10^9 <= nums1[i], nums2[j] <= 10^9",
            "1 <= k <= nums1.length + nums2.length",
            "Both nums1 and nums2 are sorted in non-decreasing order.",
        ],
        "hints": [
            "Ensure `nums1` is the shorter array. Choose a partition taking `i` elements from `nums1` and `j = k - i` elements from `nums2`, with `max(0, k - n) <= i <= min(k, m)`.",
            "The partition is valid when `nums1[i - 1] <= nums2[j]` and `nums2[j - 1] <= nums1[i]` (using `-inf`/`+inf` at boundaries). Then the `k`-th smallest element is `max(nums1[i - 1], nums2[j - 1])`.",
        ],
        "explanations": [
            "The merged array is [1, 2, 3, 4, 6, 7, 8, 9, 10], whose 5th element (1-indexed) is 6.",
            "The merged array begins [72, 86, 100, 112, 113, 119, 256, ...], so the 7th element is 256.",
            "Since nums1 is empty, the 2nd smallest element is nums2[1] = 9.",
        ],
        "time": "O(log(min(m, n)))",
        "space": "O(1)",
        "method": "kthElement",
        "params": [("nums1", "int[]"), ("nums2", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        m, n = len(a), len(b)
        lo = max(0, k - n)
        hi = min(k, m)
        inf = 10**18
        while lo <= hi:
            i = (lo + hi) // 2
            j = k - i
            a_left = a[i - 1] if i > 0 else -inf
            a_right = a[i] if i < m else inf
            b_left = b[j - 1] if j > 0 else -inf
            b_right = b[j] if j < n else inf
            if a_left <= b_right and b_left <= a_right:
                return max(a_left, b_left)
            if a_left > b_right:
                hi = i - 1
            else:
                lo = i + 1
        return -1""",
        "java": """        int[] a = nums1, b = nums2;
        if (a.length > b.length) {
            int[] tmp = a;
            a = b;
            b = tmp;
        }
        int m = a.length, n = b.length;
        int lo = Math.max(0, k - n);
        int hi = Math.min(k, m);
        while (lo <= hi) {
            int i = (lo + hi) >>> 1;
            int j = k - i;
            long aLeft = i > 0 ? a[i - 1] : Long.MIN_VALUE;
            long aRight = i < m ? a[i] : Long.MAX_VALUE;
            long bLeft = j > 0 ? b[j - 1] : Long.MIN_VALUE;
            long bRight = j < n ? b[j] : Long.MAX_VALUE;
            if (aLeft <= bRight && bLeft <= aRight) {
                return (int) Math.max(aLeft, bLeft);
            }
            if (aLeft > bRight) {
                hi = i - 1;
            } else {
                lo = i + 1;
            }
        }
        return -1;""",
        "brute": """        return sorted(nums1 + nums2)[k - 1]""",
        "visible": [
            {"nums1": [2, 3, 6, 7, 9], "nums2": [1, 4, 8, 10], "k": 5},
            {"nums1": [100, 112, 256, 349, 770], "nums2": [72, 86, 113, 119, 265, 445, 892], "k": 7},
            {"nums1": [], "nums2": [4, 9, 12], "k": 2},
        ],
        "hidden": [
            {"nums1": [5], "nums2": [], "k": 1},
            {"nums1": [1, 2, 3], "nums2": [4, 5, 6], "k": 1},
            {"nums1": [1, 2, 3], "nums2": [4, 5, 6], "k": 6},
            {"nums1": [2, 2, 2, 2], "nums2": [2, 2, 2], "k": 4},
            {"nums1": [-1000000000, -5, 0], "nums2": [-10, -5, 1000000000], "k": 3},
            {"nums1": [1, 3, 5, 7, 9], "nums2": [2, 4], "k": 6},
            {"nums1": [10, 20], "nums2": [1, 2, 3, 4, 5], "k": 5},
            {"nums1": _rng_non_dec(3301, 1500, -100000, 100000), "nums2": _rng_non_dec(3302, 2000, -100000, 100000), "k": 1750},
            {"nums1": _rng_non_dec(3303, 1000, -1000000000, 1000000000), "nums2": _rng_non_dec(3304, 2500, -1000000000, 1000000000), "k": 3200},
        ],
    },
    # 34
    {
        "slug": "34-search-in-rotated-sorted-array-ii",
        "title": "Search in Rotated Sorted Array II",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "LinkedIn"],
        "desc": "There is an integer array `nums` sorted in non-decreasing order (not necessarily with distinct values) that has been rotated at an unknown pivot index `k` (`0 <= k < nums.length`), producing `[nums[k], ..., nums[n - 1], nums[0], ..., nums[k - 1]]`. Given the rotated array `nums` and an integer `target`, return `true` if `target` is in `nums`, or `false` if it is not in `nums`. Minimize total operations (`O(log n)` average time, `O(n)` worst-case when duplicates hide the pivot).",
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^4 <= nums[i], target <= 10^4",
            "nums is guaranteed to be rotated at some pivot.",
        ],
        "hints": [
            "As in rotated binary search without duplicates, check whether the left half `[lo, mid]` or right half `[mid, hi]` is sorted and narrow the search range accordingly.",
            "When `nums[lo] == nums[mid] == nums[hi]`, neither half can be guaranteed sorted, so shrink both boundaries (`lo += 1`, `hi -= 1`) and continue.",
        ],
        "explanations": [
            "0 is present at indices 3 and 4, so return true.",
            "3 does not appear anywhere in [2, 5, 6, 0, 0, 1, 2], so return false.",
            "Despite duplicate 1s surrounding the pivot, 0 exists at index 1, so return true.",
        ],
        "time": "O(log n) avg / O(n) worst",
        "space": "O(1)",
        "method": "search",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "boolean",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return True
            if nums[lo] == nums[mid] == nums[hi]:
                lo += 1
                hi -= 1
            elif nums[lo] <= nums[mid]:
                if nums[lo] <= target < nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] < target <= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return False""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] == target) {
                return true;
            }
            if (nums[lo] == nums[mid] && nums[mid] == nums[hi]) {
                lo++;
                hi--;
            } else if (nums[lo] <= nums[mid]) {
                if (nums[lo] <= target && target < nums[mid]) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                if (nums[mid] < target && target <= nums[hi]) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return false;""",
        "brute": """        return target in nums""",
        "visible": [
            {"nums": [2, 5, 6, 0, 0, 1, 2], "target": 0},
            {"nums": [2, 5, 6, 0, 0, 1, 2], "target": 3},
            {"nums": [1, 0, 1, 1, 1], "target": 0},
        ],
        "hidden": [
            {"nums": [1], "target": 1},
            {"nums": [1], "target": 0},
            {"nums": [2, 2, 2, 2, 2], "target": 2},
            {"nums": [2, 2, 2, 2, 2], "target": 3},
            {"nums": [1, 1, 1, 1, 1, 1, 1, 2, 1, 1], "target": 2},
            {"nums": [3, 1, 1], "target": 3},
            {"nums": [-5, -5, -2, 0, 0, -10, -5], "target": -10},
            {"nums": _rng_rotated_non_dec(3401, 2000, -500, 500, 777), "target": 123},
            {"nums": [7] * 1234 + [3] + [7] * 1234, "target": 3},
        ],
    },
    # 35
    {
        "slug": "35-find-minimum-in-rotated-sorted-array-ii",
        "title": "Find Minimum in Rotated Sorted Array II",
        "difficulty": "Hard",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "Suppose an array of length `n` sorted in non-decreasing order (which may contain duplicate elements) is rotated between `1` and `n` times. Given the rotated array `nums`, return the minimum element of this array. Minimize total operations (`O(log n)` average time, `O(n)` worst-case when all elements are equal) using `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^4 <= nums[i] <= 10^4",
            "nums is a non-decreasing array rotated some number of times.",
        ],
        "hints": [
            "Compare `nums[mid]` with `nums[hi]`: if `nums[mid] > nums[hi]`, the minimum lies strictly to the right (`lo = mid + 1`); if `nums[mid] < nums[hi]`, the minimum is at or to the left (`hi = mid`).",
            "When `nums[mid] == nums[hi]`, you cannot tell which side holds the minimum, but `nums[hi]` is safely duplicated at `mid`, so decrement `hi -= 1`.",
        ],
        "explanations": [
            "The array [1, 3, 5] is unrotated (or rotated 3 times), so its minimum is 1.",
            "The minimum element in [2, 2, 2, 0, 1] is 0.",
            "Even with duplicate 3s on both sides of the pivot, the minimum element is 1.",
        ],
        "time": "O(log n) avg / O(n) worst",
        "space": "O(1)",
        "method": "findMin",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            elif nums[mid] < nums[hi]:
                hi = mid
            else:
                hi -= 1
        return nums[lo]""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else if (nums[mid] < nums[hi]) {
                hi = mid;
            } else {
                hi--;
            }
        }
        return nums[lo];""",
        "brute": """        return min(nums)""",
        "visible": [
            {"nums": [1, 3, 5]},
            {"nums": [2, 2, 2, 0, 1]},
            {"nums": [3, 3, 1, 3]},
        ],
        "hidden": [
            {"nums": [10]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [10, 1, 10, 10, 10]},
            {"nums": [10, 10, 10, 1, 10]},
            {"nums": [2, 2, 2, 2, 1]},
            {"nums": [-3, -3, -1, 0, -5, -5, -3]},
            {"nums": [4, 5, 6, 7, 0, 0, 1, 2, 4]},
            {"nums": _rng_rotated_non_dec(3501, 2000, -1000, 1000, 1333)},
            {"nums": [9] * 1000 + [-10000] + [9] * 1500},
        ],
    },
    # 36
    {
        "slug": "36-find-rotation-count-in-sorted-array",
        "title": "Find Rotation Count in Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Microsoft", "Google", "Oracle"],
        "desc": "An array of distinct integers `nums` of length `n` originally sorted in strictly increasing order has been right-rotated `k` times (`0 <= k < n`), where each right rotation moves the last element to the front. Given the rotated array `nums`, return the rotation count `k` (equivalently, the 0-based index of the minimum element). Solve this in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array right-rotated k times (0 <= k < nums.length).",
        ],
        "hints": [
            "Each right rotation shifts the minimum element one position to the right, so the rotation count `k` equals the index of the minimum element.",
            "Binary search with `lo = 0, hi = n - 1`: if `nums[mid] > nums[hi]`, the minimum is strictly to the right (`lo = mid + 1`); otherwise `hi = mid`. Return `lo`.",
        ],
        "explanations": [
            "The minimum element 2 is at index 2, meaning the array was right-rotated 2 times.",
            "The minimum element 5 is at index 4, so the array was right-rotated 4 times.",
            "The array is already sorted with minimum 1 at index 0, so the rotation count is 0.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findRotationCount",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return lo""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;""",
        "brute": """        return nums.index(min(nums))""",
        "visible": [
            {"nums": [15, 18, 2, 3, 6, 12]},
            {"nums": [7, 9, 11, 12, 5]},
            {"nums": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [10, 1, 2, 3, 4, 5]},
            {"nums": [-2, -1, 0, -10, -5]},
            {"nums": [50, 60, 70, 80, 90, 10, 20, 30, 40]},
            {"nums": [1000000000, -1000000000, 0]},
            {"nums": _rng_rotated_inc(3601, 2000, -100000, 100000, 0)},
            {"nums": _rng_rotated_inc(3602, 3000, -1000000, 1000000, 1847)},
        ],
    },
    # 37
    {
        "slug": "37-find-maximum-in-rotated-sorted-array",
        "title": "Find Maximum in Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "A strictly increasing array of distinct integers `nums` of length `n` has been rotated between `0` and `n - 1` times. Given the rotated array `nums`, return the maximum element in `nums`. Your solution must run in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "In a rotated strictly increasing array, the maximum element sits immediately before the minimum element (wrapping around to `n - 1` when the minimum is at index `0`).",
            "Find the index `pivot` of the minimum element in `O(log n)` time, and return `nums[(pivot - 1 + n) % n]`.",
        ],
        "explanations": [
            "The maximum element in [3, 4, 5, 1, 2] is 5.",
            "The maximum element in [4, 5, 6, 7, 0, 1, 2] is 7.",
            "The array is unrotated, so the last element 17 is the maximum.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findMax",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[(lo - 1 + n) % n]""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return nums[(lo - 1 + n) % n];""",
        "brute": """        return max(nums)""",
        "visible": [
            {"nums": [3, 4, 5, 1, 2]},
            {"nums": [4, 5, 6, 7, 0, 1, 2]},
            {"nums": [11, 13, 15, 17]},
        ],
        "hidden": [
            {"nums": [-7]},
            {"nums": [9, 2]},
            {"nums": [2, 9]},
            {"nums": [100, 1, 2, 3, 4]},
            {"nums": [-10, -5, -1, -50, -20]},
            {"nums": [20, 30, 40, 50, 10]},
            {"nums": [-1000000000, 1000000000]},
            {"nums": _rng_rotated_inc(3701, 2000, -100000, 100000, 1)},
            {"nums": _rng_rotated_inc(3702, 3000, -1000000000, 1000000000, 2111)},
        ],
    },
    # 38
    {
        "slug": "38-ceil-in-rotated-sorted-array",
        "title": "Ceiling Value in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": "Given a rotated strictly increasing array `nums` of distinct non-negative integers and an integer `target`, return the ceiling of `target` in `nums` — the smallest element in `nums` that is greater than or equal to `target`. If all elements in `nums` are strictly less than `target`, return `-1`. Solve this in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "First find the rotation pivot `p` (the index of the minimum element) in `O(log n)` time.",
            "View the unrotated sorted array virtually as `A[i] = nums[(p + i) % n]`, and perform standard lower-bound binary search for `target` on `i in [0, n)`.",
        ],
        "explanations": [
            "The elements >= 2 are {3, 4, 5, 6, 8}, and the smallest is 3.",
            "Every element in [5, 6, 8, 1, 3, 4] is smaller than 9, so return -1.",
            "6 itself is in the array, so the smallest element >= 6 is 6.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findCeil",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(pivot + mid) % n] < target:
                lo = mid + 1
            else:
                hi = mid
        return -1 if lo == n else nums[(pivot + lo) % n]""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pivot = lo;
        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[(pivot + mid) % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo == n ? -1 : nums[(pivot + lo) % n];""",
        "brute": """        best = None
        for x in nums:
            if x >= target and (best is None or x < best):
                best = x
        return -1 if best is None else best""",
        "visible": [
            {"nums": [5, 6, 8, 1, 3, 4], "target": 2},
            {"nums": [5, 6, 8, 1, 3, 4], "target": 9},
            {"nums": [5, 6, 8, 1, 3, 4], "target": 6},
        ],
        "hidden": [
            {"nums": [0], "target": 0},
            {"nums": [0], "target": 1},
            {"nums": [10, 20, 30, 0, 5], "target": -100},
            {"nums": [10, 20, 30, 0, 5], "target": 30},
            {"nums": [10, 20, 30, 0, 5], "target": 6},
            {"nums": [1, 3, 5, 7, 9], "target": 4},
            {"nums": [1000000000, 0, 500000000], "target": 500000001},
            {"nums": _rng_rotated_inc(3801, 2000, 0, 1000000, 913), "target": 432100},
            {"nums": _rng_rotated_inc(3802, 3000, 0, 1000000000, 2107), "target": 1000000000},
        ],
    },
    # 39
    {
        "slug": "39-floor-in-rotated-sorted-array",
        "title": "Floor Value in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Meta", "Oracle"],
        "desc": "Given a rotated strictly increasing array `nums` of distinct non-negative integers and an integer `target`, return the floor of `target` in `nums` — the largest element in `nums` that is less than or equal to `target`. If all elements in `nums` are strictly greater than `target`, return `-1`. Solve this in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "First locate the rotation pivot `p` (the index of the minimum element) in `O(log n)` time.",
            "Map sorted index `i` to `nums[(p + i) % n]`, find the upper bound `lo` for `target` (first index with value `> target`), and return `nums[(p + lo - 1) % n]` if `lo > 0` else `-1`.",
        ],
        "explanations": [
            "The elements <= 7 are {1, 3, 4, 5, 6}, and the largest is 6.",
            "All elements in [5, 6, 8, 1, 3, 4] are strictly greater than 0, so return -1.",
            "4 is present in the array, so the largest element <= 4 is 4.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findFloor",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(pivot + mid) % n] <= target:
                lo = mid + 1
            else:
                hi = mid
        return -1 if lo == 0 else nums[(pivot + lo - 1) % n]""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pivot = lo;
        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[(pivot + mid) % n] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo == 0 ? -1 : nums[(pivot + lo - 1) % n];""",
        "brute": """        best = None
        for x in nums:
            if x <= target and (best is None or x > best):
                best = x
        return -1 if best is None else best""",
        "visible": [
            {"nums": [5, 6, 8, 1, 3, 4], "target": 7},
            {"nums": [5, 6, 8, 1, 3, 4], "target": 0},
            {"nums": [5, 6, 8, 1, 3, 4], "target": 4},
        ],
        "hidden": [
            {"nums": [0], "target": 0},
            {"nums": [0], "target": -1},
            {"nums": [10, 20, 30, 2, 5], "target": 100},
            {"nums": [10, 20, 30, 2, 5], "target": 2},
            {"nums": [10, 20, 30, 2, 5], "target": 9},
            {"nums": [1, 3, 5, 7, 9], "target": 6},
            {"nums": [1000000000, 0, 500000000], "target": 499999999},
            {"nums": _rng_rotated_inc(3901, 2000, 0, 1000000, 611), "target": 512345},
            {"nums": _rng_rotated_inc(3902, 3000, 10, 1000000000, 1455), "target": 5},
        ],
    },
    # 40
    {
        "slug": "40-count-elements-less-than-x-in-rotated-array",
        "title": "Count Elements Less Than Target in Rotated Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Adobe", "Uber"],
        "desc": "Given a rotated strictly increasing array `nums` of distinct integers and an integer `target`, return the number of elements in `nums` that are strictly less than `target`. You must solve this in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i], target <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "Find the rotation pivot `p` (index of the minimum element) in `O(log n)` time.",
            "On the virtually unrotated array `A[i] = nums[(p + i) % n]`, binary search for the lower bound of `target`; that index equals the count of elements strictly less than `target`.",
        ],
        "explanations": [
            "The elements strictly less than 4 are 1, 2, and 3, giving a count of 3.",
            "1 is the minimum element, so 0 elements are strictly less than 1.",
            "All 6 elements are strictly less than 10.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "countLessThan",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo
        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(pivot + mid) % n] < target:
                lo = mid + 1
            else:
                hi = mid
        return lo""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pivot = lo;
        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[(pivot + mid) % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;""",
        "brute": """        return sum(1 for x in nums if x < target)""",
        "visible": [
            {"nums": [4, 5, 6, 1, 2, 3], "target": 4},
            {"nums": [4, 5, 6, 1, 2, 3], "target": 1},
            {"nums": [4, 5, 6, 1, 2, 3], "target": 10},
        ],
        "hidden": [
            {"nums": [5], "target": 5},
            {"nums": [5], "target": 6},
            {"nums": [-2, 0, 5, -10, -5], "target": -1},
            {"nums": [-2, 0, 5, -10, -5], "target": -10},
            {"nums": [1, 2, 3, 4, 5], "target": 3},
            {"nums": [100, -100, -50, 0, 50], "target": 100},
            {"nums": [1000000000, -1000000000], "target": 0},
            {"nums": _rng_rotated_inc(4001, 2000, -100000, 100000, 1234), "target": 0},
            {"nums": _rng_rotated_inc(4002, 3000, -1000000, 1000000, 77), "target": 654321},
        ],
    },
    # 41
    {
        "slug": "41-count-elements-in-range-rotated-array",
        "title": "Count Elements in Range in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Meta", "Amazon", "Salesforce"],
        "desc": "Given a rotated strictly increasing array `nums` of distinct integers and two integers `low` and `high` (`low <= high`), return the number of elements `x` in `nums` that satisfy `low <= x <= high`. Solve this in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= low <= high <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "Locate the index `p` of the minimum element in `O(log n)` time so you can index the unrotated sorted order as `nums[(p + i) % n]`.",
            "Compute `left = lower_bound(low)` (first element `>= low`) and `right = upper_bound(high)` (first element `> high`) in virtual sorted coordinates; the answer is `right - left`.",
        ],
        "explanations": [
            "The elements in [3, 9] are 3, 5, 7, and 9, giving a count of 4.",
            "No element in [7, 9, 12, 1, 3, 5] falls in [13, 20], so return 0.",
            "Every element lies between 1 and 12 inclusive, so all 6 elements match.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "countInRange",
        "params": [("nums", "int[]"), ("low", "int"), ("high", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        pivot = lo

        l, r = 0, n
        while l < r:
            mid = (l + r) // 2
            if nums[(pivot + mid) % n] < low:
                l = mid + 1
            else:
                r = mid
        left = l

        l, r = 0, n
        while l < r:
            mid = (l + r) // 2
            if nums[(pivot + mid) % n] <= high:
                l = mid + 1
            else:
                r = mid
        return l - left""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int pivot = lo;

        int l = 0, r = n;
        while (l < r) {
            int mid = (l + r) >>> 1;
            if (nums[(pivot + mid) % n] < low) {
                l = mid + 1;
            } else {
                r = mid;
            }
        }
        int left = l;

        l = 0;
        r = n;
        while (l < r) {
            int mid = (l + r) >>> 1;
            if (nums[(pivot + mid) % n] <= high) {
                l = mid + 1;
            } else {
                r = mid;
            }
        }
        return l - left;""",
        "brute": """        return sum(1 for x in nums if low <= x <= high)""",
        "visible": [
            {"nums": [7, 9, 12, 1, 3, 5], "low": 3, "high": 9},
            {"nums": [7, 9, 12, 1, 3, 5], "low": 13, "high": 20},
            {"nums": [7, 9, 12, 1, 3, 5], "low": 1, "high": 12},
        ],
        "hidden": [
            {"nums": [4], "low": 4, "high": 4},
            {"nums": [4], "low": 5, "high": 10},
            {"nums": [10, 20, 30, -30, -20, -10], "low": -25, "high": 15},
            {"nums": [10, 20, 30, -30, -20, -10], "low": -100, "high": -50},
            {"nums": [1, 2, 3, 4, 5], "low": 2, "high": 4},
            {"nums": [5, 1, 2, 3, 4], "low": 5, "high": 5},
            {"nums": [1000000000, -1000000000, 0], "low": -1000000000, "high": 1000000000},
            {"nums": _rng_rotated_inc(4101, 2000, -100000, 100000, 888), "low": -30000, "high": 40000},
            {"nums": _rng_rotated_inc(4102, 3000, -1000000, 1000000, 2401), "low": 100000, "high": 200000},
        ],
    },
    # 42
    {
        "slug": "42-kth-smallest-in-rotated-sorted-array",
        "title": "Kth Smallest Element in Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Microsoft", "Apple", "Bloomberg"],
        "desc": "Given a rotated strictly increasing array `nums` of `n` distinct integers and a 1-indexed integer `k` (`1 <= k <= n`), return the `k`-th smallest element in `nums`. Your solution must run in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "Find the index `pivot` of the minimum element in `O(log n)` time using binary search.",
            "Once `pivot` is known, the sorted array starts at `pivot` and wraps modulo `n`, so the `k`-th smallest element is simply `nums[(pivot + k - 1) % n]`.",
        ],
        "explanations": [
            "The sorted order is [0, 1, 2, 4, 5, 6, 7], so the 3rd smallest element is 2.",
            "The 1st smallest element is the minimum value 0.",
            "The array is already sorted, so the 4th smallest element is 40.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "kthSmallest",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return nums[(lo + k - 1) % n]""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return nums[(lo + k - 1) % n];""",
        "brute": """        return sorted(nums)[k - 1]""",
        "visible": [
            {"nums": [4, 5, 6, 7, 0, 1, 2], "k": 3},
            {"nums": [4, 5, 6, 7, 0, 1, 2], "k": 1},
            {"nums": [10, 20, 30, 40], "k": 4},
        ],
        "hidden": [
            {"nums": [99], "k": 1},
            {"nums": [5, 1], "k": 1},
            {"nums": [5, 1], "k": 2},
            {"nums": [4, 5, 6, 7, 0, 1, 2], "k": 7},
            {"nums": [-1, 0, 5, -10, -5], "k": 4},
            {"nums": [100, 200, 300, 10, 20, 30, 40], "k": 5},
            {"nums": [1000000000, -1000000000, 0], "k": 2},
            {"nums": _rng_rotated_inc(4201, 2000, -100000, 100000, 1500), "k": 1234},
            {"nums": _rng_rotated_inc(4202, 3000, -1000000000, 1000000000, 42), "k": 2999},
        ],
    },
    # 43
    {
        "slug": "43-search-in-rotated-descending-array",
        "title": "Search in Rotated Descending Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Atlassian"],
        "desc": "An integer array `nums` of `n` distinct elements originally sorted in strictly decreasing order has been rotated at an unknown pivot index `k` (`0 <= k < n`). Given the rotated array `nums` and an integer `target`, return the 0-based index of `target` if it is in `nums`, or `-1` if it is not present. Your solution must run in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i], target <= 10^9",
            "All elements of nums are distinct.",
            "nums was originally sorted in strictly decreasing order and rotated some number of times.",
        ],
        "hints": [
            "At every step of binary search, at least one of the two halves `[lo, mid]` or `[mid, hi]` is strictly decreasing.",
            "If `nums[lo] >= nums[mid]`, the left half is strictly decreasing, so check if `nums[lo] >= target > nums[mid]` to move `hi = mid - 1` (else `lo = mid + 1`). Otherwise the right half is strictly decreasing, so check `nums[mid] > target >= nums[hi]`.",
        ],
        "explanations": [
            "The value 7 is located at index 3 in [3, 1, 9, 7, 5].",
            "4 does not exist in [3, 1, 9, 7, 5], so return -1.",
            "10 is located at index 0 in the unrotated descending array.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "searchRotatedDesc",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[lo] >= nums[mid]:
                if nums[lo] >= target > nums[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if nums[mid] > target >= nums[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] == target) {
                return mid;
            }
            if (nums[lo] >= nums[mid]) {
                if (nums[lo] >= target && target > nums[mid]) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                if (nums[mid] > target && target >= nums[hi]) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return -1;""",
        "brute": """        for i, x in enumerate(nums):
            if x == target:
                return i
        return -1""",
        "visible": [
            {"nums": [3, 1, 9, 7, 5], "target": 7},
            {"nums": [3, 1, 9, 7, 5], "target": 4},
            {"nums": [10, 8, 6, 4, 2], "target": 10},
        ],
        "hidden": [
            {"nums": [5], "target": 5},
            {"nums": [5], "target": 1},
            {"nums": [1, 5], "target": 5},
            {"nums": [1, 5], "target": 1},
            {"nums": [3, 1, 9, 7, 5], "target": 1},
            {"nums": [3, 1, 9, 7, 5], "target": 9},
            {"nums": [-5, -10, 100, 50, 0], "target": -10},
            {"nums": _rng_rotated_desc(4301, 2000, -100000, 100000, 777), "target": _rng_rotated_desc(4301, 2000, -100000, 100000, 777)[1423]},
            {"nums": _rng_rotated_desc(4302, 3000, -1000000, 1000000, 1999), "target": 1000001},
        ],
    },
    # 44
    {
        "slug": "44-index-of-maximum-in-rotated-sorted-array",
        "title": "Index of Maximum in Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Microsoft", "Adobe"],
        "desc": "A strictly increasing array of distinct integers `nums` of length `n` has been rotated between `0` and `n - 1` times. Given the rotated array `nums`, return the 0-based index of the maximum element in `nums`. Your solution must run in `O(log n)` time and `O(1)` extra space.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "All elements of nums are distinct.",
            "nums is a strictly increasing array rotated some number of times.",
        ],
        "hints": [
            "In a rotated strictly increasing array, the maximum element is always directly to the left of the minimum element (wrapping to `n - 1` if the minimum is at index `0`).",
            "Find the index `lo` of the minimum element in `O(log n)` time, then return `(lo - 1 + n) % n`.",
        ],
        "explanations": [
            "The maximum element 5 is at index 2.",
            "The maximum element 7 is at index 3.",
            "The array is unrotated, so the maximum element 5 is at the last index 4.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "indexOfMax",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        return (lo - 1 + n) % n""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return (lo - 1 + n) % n;""",
        "brute": """        return nums.index(max(nums))""",
        "visible": [
            {"nums": [3, 4, 5, 1, 2]},
            {"nums": [4, 5, 6, 7, 0, 1, 2]},
            {"nums": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"nums": [10]},
            {"nums": [9, 1]},
            {"nums": [1, 9]},
            {"nums": [100, 1, 2, 3, 4, 5]},
            {"nums": [-5, -1, 0, -20, -10]},
            {"nums": [2, 3, 4, 5, 6, 1]},
            {"nums": [1000000000, -1000000000, 0]},
            {"nums": _rng_rotated_inc(4401, 2000, -100000, 100000, 0)},
            {"nums": _rng_rotated_inc(4402, 3000, -1000000000, 1000000000, 1234)},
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

    print(f"Generated {len(TASKS)} binary-search problems (17-44) cleanly.")


if __name__ == "__main__":
    main()
