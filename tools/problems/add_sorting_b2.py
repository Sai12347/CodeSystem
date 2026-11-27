#!/usr/bin/env python3
"""Generate sorting problems 42-71 (Batch 2) for AlgoPlay."""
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


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_distinct(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return r.sample(range(lo, hi + 1), n)


def _rng_ksorted(seed: int, n: int, k: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    s = sorted(r.randint(lo, hi) for _ in range(n))
    rem = list(range(n))
    out = [0] * n
    for i in range(n):
        if i - rem[0] == k:
            pick_pos = 0
        else:
            limit = 0
            while limit < len(rem) and rem[limit] <= i + k:
                limit += 1
            pick_pos = r.randrange(limit)
        orig = rem.pop(pick_pos)
        assert abs(i - orig) <= k
        out[i] = s[orig]
    return out


def _rng_min_heap(seed: int, n: int, lo: int, hi: int) -> list[int]:
    import heapq

    r = random.Random(seed)
    a = [r.randint(lo, hi) for _ in range(n)]
    heapq.heapify(a)
    return a


def _rng_broken_min_heap(seed: int, n: int, lo: int, hi: int) -> list[int]:
    a = _rng_min_heap(seed, n, lo, hi)
    # Break one parent-child relationship near the end
    idx = n - 1
    parent = (idx - 1) // 2
    a[idx] = a[parent] - 1
    return a


def _rng_lower_str(seed: int, n: int, alphabet: str = "abcdefghijklmnopqrstuvwxyz") -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


def _rng_stations(seed: int, n: int, target: int, max_fuel: int) -> list[list[int]]:
    r = random.Random(seed)
    positions = sorted(r.sample(range(1, target), n))
    return [[p, r.randint(1, max_fuel)] for p in positions]


def _rng_courses(seed: int, n: int, max_dur: int, max_day: int) -> list[list[int]]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        d = r.randint(1, max_dur)
        end = r.randint(max(1, d // 2), max_day)
        out.append([d, end])
    return out


def _rng_tasks_cpu(seed: int, n: int, max_enq: int, max_proc: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(1, max_enq), r.randint(1, max_proc)] for _ in range(n)]


TASKS: list[dict] = [
    # 42
    {
        "slug": "42-median-of-unsorted-array",
        "title": "Median of an Unsorted Array",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given an unsorted integer array `nums` of length `n >= 1`, return its median as a floating-point "
            "number. If `n` is odd, the median is the middle element when `nums` is sorted in non-decreasing "
            "order. If `n` is even, the median is the arithmetic average `(a + b) / 2.0` of the two middle "
            "elements. Aim for `O(n)` average time complexity using Quickselect."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "You do not need to fully sort the array; finding the `(n - 1) / 2`-th and `n / 2`-th order statistics is sufficient.",
            "Use Quickselect with randomized pivot selection and 3-way (Dutch National Flag) partitioning so arrays with many duplicates still run in `O(n)` expected time.",
        ],
        "explanations": [
            "Sorted array is [1, 2, 3, 4, 5], whose middle element is 3.0.",
            "Sorted array is [1, 2, 3, 4], so the median is (2 + 3) / 2.0 = 2.5.",
            "Sorted array is [-5, -1, 0, 8], so the median is (-1 + 0) / 2.0 = -0.5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "compare": "float",
        "method": "findMedian",
        "params": [("nums", "int[]")],
        "ret": "double",
        "py": """        import random

        a = list(nums)
        n = len(a)
        rng = random.Random(42)

        def quickselect(k: int) -> int:
            lo, hi = 0, n - 1
            while lo <= hi:
                pivot = a[rng.randint(lo, hi)]
                lt, i, gt = lo, lo, hi
                while i <= gt:
                    if a[i] < pivot:
                        a[lt], a[i] = a[i], a[lt]
                        lt += 1
                        i += 1
                    elif a[i] > pivot:
                        a[i], a[gt] = a[gt], a[i]
                        gt -= 1
                    else:
                        i += 1
                if k < lt:
                    hi = lt - 1
                elif k > gt:
                    lo = gt + 1
                else:
                    return a[k]
            return a[k]

        if n % 2 == 1:
            return float(quickselect(n // 2))
        left = quickselect(n // 2 - 1)
        right = quickselect(n // 2)
        return (left + right) / 2.0""",
        "java": """        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        Random rng = new Random(42);
        if (n % 2 == 1) {
            return (double) quickselect(a, n / 2, rng);
        }
        long left = quickselect(a, n / 2 - 1, rng);
        long right = quickselect(a, n / 2, rng);
        return (left + right) / 2.0;""",
        "java_helpers": """
    private int quickselect(int[] a, int k, Random rng) {
        int lo = 0, hi = a.length - 1;
        while (lo <= hi) {
            int pivot = a[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (a[i] < pivot) {
                    int tmp = a[lt]; a[lt] = a[i]; a[i] = tmp;
                    lt++;
                    i++;
                } else if (a[i] > pivot) {
                    int tmp = a[i]; a[i] = a[gt]; a[gt] = tmp;
                    gt--;
                } else {
                    i++;
                }
            }
            if (k < lt) {
                hi = lt - 1;
            } else if (k > gt) {
                lo = gt + 1;
            } else {
                return a[k];
            }
        }
        return a[k];
    }""",
        "brute": """        s = sorted(nums)
        n = len(s)
        if n % 2 == 1:
            return float(s[n // 2])
        return (s[n // 2 - 1] + s[n // 2]) / 2.0""",
        "visible": [
            {"nums": [3, 1, 5, 2, 4]},
            {"nums": [4, 1, 3, 2]},
            {"nums": [0, -5, 8, -1]},
        ],
        "hidden": [
            {"nums": [7]},
            {"nums": [10, 20]},
            {"nums": [5, 5, 5, 5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5, 6, 7]},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2]},
            {"nums": [1000000000, 1000000000]},
            {"nums": [-1000000000, 1000000000, -1000000000, 1000000000]},
            {"nums": _rng_ints(4201, 2001, -1000000000, 1000000000)},
            {"nums": _rng_ints(4202, 2000, -1000000, 1000000)},
        ],
    },
    # 43
    {
        "slug": "43-minimum-absolute-difference-pairs",
        "title": "Minimum Absolute Difference Pairs",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Bloomberg", "Adobe"],
        "desc": (
            "Given an array of distinct integers `arr`, find all pairs of elements with the minimum absolute "
            "difference of any two elements in `arr`. Return a list of pairs `[a, b]` in ascending order "
            "(sorted by `a`), where `a` and `b` are elements from `arr`, `a < b`, and `b - a` equals the "
            "minimum absolute difference."
        ),
        "cons": [
            "2 <= arr.length <= 10^5",
            "-10^6 <= arr[i] <= 10^6",
            "All elements of arr are distinct.",
        ],
        "hints": [
            "After sorting `arr` in ascending order, the minimum absolute difference must occur between two adjacent elements.",
            "Sort `arr`, compute the minimum adjacent difference `minDiff`, then collect all adjacent pairs `[arr[i], arr[i + 1]]` with difference equal to `minDiff`.",
        ],
        "explanations": [
            "Sorted array is [1, 2, 3, 4]. Minimum difference is 1, achieved by [1, 2], [2, 3], and [3, 4].",
            "Sorted array is [1, 3, 6, 10, 15]. Minimum difference is 2, achieved only by [1, 3].",
            "Sorted array is [-14, -10, -4, 3, 8, 19, 23, 27]. Minimum difference is 4, achieved by [-14, -10], [19, 23], and [23, 27].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minimumAbsDifference",
        "params": [("arr", "int[]")],
        "ret": "List<List<Integer>>",
        "py": """        s = sorted(arr)
        min_diff = min(s[i + 1] - s[i] for i in range(len(s) - 1))
        return [[s[i], s[i + 1]] for i in range(len(s) - 1) if s[i + 1] - s[i] == min_diff]""",
        "java": """        int[] s = Arrays.copyOf(arr, arr.length);
        Arrays.sort(s);
        int minDiff = Integer.MAX_VALUE;
        for (int i = 0; i < s.length - 1; i++) {
            int diff = s[i + 1] - s[i];
            if (diff < minDiff) {
                minDiff = diff;
            }
        }
        List<List<Integer>> res = new ArrayList<>();
        for (int i = 0; i < s.length - 1; i++) {
            if (s[i + 1] - s[i] == minDiff) {
                res.add(Arrays.asList(s[i], s[i + 1]));
            }
        }
        return res;""",
        "brute": """        n = len(arr)
        min_diff = float("inf")
        for i in range(n):
            for j in range(i + 1, n):
                d = abs(arr[i] - arr[j])
                if d < min_diff:
                    min_diff = d
        res = []
        for i in range(n):
            for j in range(i + 1, n):
                if abs(arr[i] - arr[j]) == min_diff:
                    a, b = (arr[i], arr[j]) if arr[i] < arr[j] else (arr[j], arr[i])
                    res.append([a, b])
        res.sort()
        return res""",
        "visible": [
            {"arr": [4, 2, 1, 3]},
            {"arr": [1, 3, 6, 10, 15]},
            {"arr": [3, 8, -10, 23, 19, -4, -14, 27]},
        ],
        "hidden": [
            {"arr": [5, 1]},
            {"arr": [-1000000, 1000000]},
            {"arr": [10, 20, 30, 40, 50]},
            {"arr": [50, 40, 30, 20, 10]},
            {"arr": [-5, -4, -2, 0, 3, 7]},
            {"arr": [100, 101, 200, 201, 300, 301]},
            {"arr": [-3, -1, 1, 3, 5]},
            {"arr": _rng_distinct(4301, 350, -10000, 10000)},
            {"arr": _rng_distinct(4302, 500, -1000000, 1000000)},
        ],
    },
    # 44
    {
        "slug": "44-array-partition-max-min-sum",
        "title": "Array Partition",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Apple", "Microsoft"],
        "desc": (
            "Given an integer array `nums` of length `2n`, group these integers into `n` disjoint pairs "
            "`(a_1, b_1), (a_2, b_2), ..., (a_n, b_n)` such that the sum `min(a_1, b_1) + min(a_2, b_2) + ... + min(a_n, b_n)` "
            "is as large as possible. Return the maximized sum."
        ),
        "cons": [
            "2 <= nums.length <= 2 * 10^4",
            "nums.length is even.",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Every pair sacrifices its larger element; to minimize wasted value, pair each number with another number as close to it as possible.",
            "Sort `nums` in non-decreasing order and sum the elements at all even indices `0, 2, 4, ...`.",
        ],
        "explanations": [
            "Optimal pairing is (1, 2) and (3, 4), giving min(1, 2) + min(3, 4) = 1 + 3 = 4.",
            "Optimal pairing is (1, 2), (2, 5), (6, 6), giving 1 + 2 + 6 = 9.",
            "Optimal pairing is (-5, -3) and (0, 2), giving -5 + 0 = -5.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "arrayPairSum",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        s = sorted(nums)
        return sum(s[0::2])""",
        "java": """        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int total = 0;
        for (int i = 0; i < s.length; i += 2) {
            total += s[i];
        }
        return total;""",
        "brute": """        n = len(nums)
        if n <= 12:
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def dp(mask: int) -> int:
                if mask == 0:
                    return 0
                first = (mask & -mask).bit_length() - 1
                rem = mask ^ (1 << first)
                best = -10**18
                for j in range(first + 1, n):
                    if rem & (1 << j):
                        val = min(nums[first], nums[j]) + dp(rem ^ (1 << j))
                        if val > best:
                            best = val
                return best

            return dp((1 << n) - 1)
        # Repeatedly remove the two largest elements (O(n^2))
        rem = list(nums)
        total = 0
        while rem:
            m1 = max(rem)
            rem.remove(m1)
            m2 = max(rem)
            rem.remove(m2)
            total += m2
        return total""",
        "visible": [
            {"nums": [1, 4, 3, 2]},
            {"nums": [6, 2, 6, 5, 1, 2]},
            {"nums": [-5, 2, -3, 0]},
        ],
        "hidden": [
            {"nums": [5, 5]},
            {"nums": [-10000, 10000]},
            {"nums": [7, 7, 7, 7, 7, 7]},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8]},
            {"nums": [8, 7, 6, 5, 4, 3, 2, 1]},
            {"nums": [-10, -20, -30, -40, -50, -60]},
            {"nums": [10000, 10000, 10000, 10000, -10000, -10000]},
            {"nums": _rng_ints(4401, 400, -10000, 10000)},
            {"nums": _rng_ints(4402, 800, -10000, 10000)},
        ],
    },
    # 45
    {
        "slug": "45-partition-array-max-difference-k",
        "title": "Partition Array Such That Maximum Difference Is K",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given an integer array `nums` and a non-negative integer `k`. You may partition `nums` "
            "into one or more subsequences such that each element in `nums` appears in exactly one subsequence, "
            "and the difference between the maximum and minimum values in every subsequence is at most `k`. "
            "Return the minimum number of subsequences needed."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^5",
            "0 <= k <= 10^5",
        ],
        "hints": [
            "Because subsequences do not need to be contiguous, the original order of elements in `nums` does not matter.",
            "Sort `nums` ascending and greedily pack as many elements as possible into the current group until `x - groupMin > k`.",
        ],
        "explanations": [
            "Sorting gives [1, 2, 3, 5, 6]. We can partition into [1, 2, 3] (diff 2 <= 2) and [5, 6] (diff 1 <= 2), needing 2 subsequences.",
            "Sorting gives [1, 2, 3]. We can form [1, 2] and [3], needing 2 subsequences.",
            "With k = 0, each distinct value must be in its own group: [2, 2], [4], [5] gives 3 subsequences.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "partitionArray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        s = sorted(nums)
        groups = 1
        start = s[0]
        for x in s:
            if x - start > k:
                groups += 1
                start = x
        return groups""",
        "java": """        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int groups = 1;
        int start = s[0];
        for (int x : s) {
            if (x - start > k) {
                groups++;
                start = x;
            }
        }
        return groups;""",
        "brute": """        rem = list(nums)
        groups = 0
        while rem:
            m = min(rem)
            rem = [x for x in rem if x > m + k]
            groups += 1
        return groups""",
        "visible": [
            {"nums": [3, 6, 1, 2, 5], "k": 2},
            {"nums": [1, 2, 3], "k": 1},
            {"nums": [2, 2, 4, 5], "k": 0},
        ],
        "hidden": [
            {"nums": [42], "k": 0},
            {"nums": [5, 5, 5, 5, 5], "k": 0},
            {"nums": [0, 100000], "k": 100000},
            {"nums": [0, 100000], "k": 99999},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "k": 3},
            {"nums": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], "k": 2},
            {"nums": [0, 10, 20, 30, 40, 50], "k": 9},
            {"nums": _rng_ints(4501, 1000, 0, 10000), "k": 250},
            {"nums": _rng_ints(4502, 1500, 0, 100000), "k": 5000},
        ],
    },
    # 46
    {
        "slug": "46-minimum-number-of-moves-to-seat-everyone",
        "title": "Minimum Number of Moves to Seat Everyone",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Microsoft", "Uber"],
        "desc": (
            "There are `n` seats and `n` students in a room. You are given two integer arrays `seats` and "
            "`students` of length `n`, where `seats[i]` is the position of the `i`-th seat and `students[j]` "
            "is the position of the `j`-th student. In one move, you can increase or decrease the position "
            "of any student by `1`. Return the minimum total number of moves required to assign each student "
            "to a distinct seat so that no two students occupy the same seat."
        ),
        "cons": [
            "1 <= seats.length <= 10^5",
            "seats.length == students.length",
            "1 <= seats[i], students[j] <= 10^4",
        ],
        "hints": [
            "Think about whether two matched pairs should ever cross each other on the number line.",
            "Sorting both `seats` and `students` ascending and matching `seats[i]` with `students[i]` minimizes the total absolute distance.",
        ],
        "explanations": [
            "Sorted seats [1, 3, 5] and students [2, 4, 7] require |1-2| + |3-4| + |5-7| = 1 + 1 + 2 = 4 moves.",
            "Sorted seats [1, 4, 5, 9] and students [1, 2, 3, 6] require 0 + 2 + 2 + 3 = 7 moves.",
            "Sorted seats [2, 2, 6, 6] and students [1, 2, 3, 6] require 1 + 0 + 3 + 0 = 4 moves.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "minMovesToSeat",
        "params": [("seats", "int[]"), ("students", "int[]")],
        "ret": "int",
        "py": """        a = sorted(seats)
        b = sorted(students)
        return sum(abs(x - y) for x, y in zip(a, b))""",
        "java": """        int[] a = Arrays.copyOf(seats, seats.length);
        int[] b = Arrays.copyOf(students, students.length);
        Arrays.sort(a);
        Arrays.sort(b);
        int moves = 0;
        for (int i = 0; i < a.length; i++) {
            moves += Math.abs(a[i] - b[i]);
        }
        return moves;""",
        "brute": """        n = len(seats)
        if n <= 10:
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def dp(idx: int, mask: int) -> int:
                if idx == n:
                    return 0
                best = 10**18
                for j in range(n):
                    if not (mask & (1 << j)):
                        cost = abs(seats[idx] - students[j]) + dp(idx + 1, mask | (1 << j))
                        if cost < best:
                            best = cost
                return best

            return dp(0, 0)
        rem_seats = list(seats)
        rem_studs = list(students)
        total = 0
        while rem_seats:
            s = min(rem_seats)
            rem_seats.remove(s)
            t = min(rem_studs)
            rem_studs.remove(t)
            total += abs(s - t)
        return total""",
        "visible": [
            {"seats": [3, 1, 5], "students": [2, 7, 4]},
            {"seats": [4, 1, 5, 9], "students": [1, 3, 2, 6]},
            {"seats": [2, 2, 6, 6], "students": [1, 3, 2, 6]},
        ],
        "hidden": [
            {"seats": [10], "students": [10]},
            {"seats": [1], "students": [10000]},
            {"seats": [5, 5, 5, 5], "students": [5, 5, 5, 5]},
            {"seats": [1, 2, 3, 4, 5], "students": [1, 2, 3, 4, 5]},
            {"seats": [1, 2, 3, 4, 5], "students": [5, 4, 3, 2, 1]},
            {"seats": [100, 100, 100], "students": [1, 50, 200]},
            {"seats": [1, 10000, 1, 10000], "students": [10000, 1, 10000, 1]},
            {"seats": _rng_ints(4601, 400, 1, 10000), "students": _rng_ints(4602, 400, 1, 10000)},
            {"seats": _rng_ints(4603, 700, 1, 10000), "students": _rng_ints(4604, 700, 1, 10000)},
        ],
    },
    # 47
    {
        "slug": "47-maximum-number-of-coins-you-can-get",
        "title": "Maximum Number of Coins You Can Get",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Uber"],
        "desc": (
            "There are `3n` piles of coins of varying size, represented by an integer array `piles`. In each "
            "round, you choose any 3 remaining piles: Alice takes the pile with the maximum number of coins, "
            "you take the pile with the next maximum number of coins, and Bob takes the remaining pile. Repeat "
            "until no piles are left, and return the maximum total number of coins you can collect."
        ),
        "cons": [
            "3 <= piles.length <= 10^5",
            "piles.length % 3 == 0",
            "1 <= piles[i] <= 10^9",
        ],
        "hints": [
            "Always give Bob the smallest remaining piles, and pair the two largest remaining piles together for Alice and yourself.",
            "Sort `piles` ascending: Bob gets the first `n` piles, and you collect every second pile from index `n` through `3n - 2`.",
        ],
        "explanations": [
            "Choose (2, 7, 8) -> you get 7, then (1, 2, 4) -> you get 2. Total = 9.",
            "Only one triplet (2, 4, 5): Alice gets 5, you get 4, Bob gets 2.",
            "Sorted [1, 2, 3, 4, 5, 6, 7, 8, 9]: Bob gets 1, 2, 3; you get 4, 6, 8 -> total 18.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maxCoins",
        "params": [("piles", "int[]")],
        "ret": "long",
        "py": """        s = sorted(piles)
        n = len(s) // 3
        return sum(s[n::2])""",
        "java": """        int[] s = Arrays.copyOf(piles, piles.length);
        Arrays.sort(s);
        int n = s.length / 3;
        long total = 0;
        for (int i = n; i < s.length; i += 2) {
            total += s[i];
        }
        return total;""",
        "brute": """        rem = list(piles)
        total = 0
        while rem:
            m1 = max(rem)
            rem.remove(m1)
            m2 = max(rem)
            rem.remove(m2)
            lo = min(rem)
            rem.remove(lo)
            total += m2
        return total""",
        "visible": [
            {"piles": [2, 4, 1, 2, 7, 8]},
            {"piles": [2, 4, 5]},
            {"piles": [9, 8, 7, 6, 5, 1, 2, 3, 4]},
        ],
        "hidden": [
            {"piles": [1, 1, 1]},
            {"piles": [1000000000, 1000000000, 1000000000, 1000000000, 1000000000, 1000000000]},
            {"piles": [5, 5, 5, 5, 5, 5, 5, 5, 5]},
            {"piles": [1, 2, 3, 4, 5, 6]},
            {"piles": [6, 5, 4, 3, 2, 1]},
            {"piles": [1, 1, 1, 100, 100, 100]},
            {"piles": [10, 1000000000, 999999999, 1, 1000000000, 999999998]},
            {"piles": _rng_ints(4701, 450, 1, 1000000000)},
            {"piles": _rng_ints(4702, 750, 1, 1000000000)},
        ],
    },
    # 48
    {
        "slug": "48-maximum-element-after-decreasing-and-rearranging",
        "title": "Maximum Element After Decreasing and Rearranging",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": (
            "You are given an array of positive integers `arr`. You may rearrange the elements of `arr` in "
            "any order and decrease the value of any element to a smaller positive integer any number of times. "
            "The resulting array must satisfy `arr[0] == 1` and `abs(arr[i] - arr[i - 1]) <= 1` for every "
            "`1 <= i < arr.length`. Return the maximum possible value of an element in `arr` after satisfying "
            "these conditions."
        ),
        "cons": [
            "1 <= arr.length <= 10^5",
            "1 <= arr[i] <= 10^9",
        ],
        "hints": [
            "To maximize the largest value, build a non-decreasing sequence starting from `1` that rises by at most `1` at each step.",
            "Sort `arr` ascending, initialize `ans = 0`, and for each element `x` increment `ans` by `1` whenever `x > ans`.",
        ],
        "explanations": [
            "Rearrange to [1, 1, 2, 2, 2]; the maximum element is 2.",
            "Rearrange and decrease [1, 100, 1000] to [1, 2, 3]; the maximum element is 3.",
            "Already satisfies all conditions with maximum element 5.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maximumElementAfterDecrementingAndRearranging",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        s = sorted(arr)
        ans = 0
        for x in s:
            if x > ans:
                ans += 1
        return ans""",
        "java": """        int[] s = Arrays.copyOf(arr, arr.length);
        Arrays.sort(s);
        int ans = 0;
        for (int x : s) {
            if (x > ans) {
                ans++;
            }
        }
        return ans;""",
        "brute": """        n = len(arr)
        cnt = [0] * (n + 1)
        for x in arr:
            cnt[min(x, n)] += 1
        ans = 0
        for v in range(1, n + 1):
            ans = min(ans + cnt[v], v)
        return ans""",
        "visible": [
            {"arr": [2, 2, 1, 2, 1]},
            {"arr": [100, 1, 1000]},
            {"arr": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"arr": [1000000000]},
            {"arr": [1]},
            {"arr": [1, 1, 1, 1, 1]},
            {"arr": [10, 10, 10, 10, 10]},
            {"arr": [5, 4, 3, 2, 1]},
            {"arr": [1, 1, 1, 100]},
            {"arr": [2, 2, 2, 100, 100]},
            {"arr": _rng_ints(4801, 2000, 1, 1000)},
            {"arr": _rng_ints(4802, 3000, 1, 1000000000)},
        ],
    },
    # 49
    {
        "slug": "49-count-quicksort-pivot-candidates",
        "title": "Count Quicksort Pivot Candidates",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "Given an integer array `nums` of length `n`, return the number of indices `i` (`0 <= i < n`) "
            "that could be a final Quicksort pivot position: every element strictly to the left of `i` "
            "(`0 <= j < i`) must satisfy `nums[j] < nums[i]`, and every element strictly to the right of `i` "
            "(`i < j < n`) must satisfy `nums[j] > nums[i]`. For `i = 0` the left condition holds vacuously, "
            "and for `i = n - 1` the right condition holds vacuously."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Index `i` satisfies the left condition if and only if `nums[i]` is strictly greater than `max(nums[0..i-1])`.",
            "Precompute suffix minimums from right to left and scan left to right tracking the running prefix maximum in `O(n)` time.",
        ],
        "explanations": [
            "Only index 0 (1), index 3 (4), and index 4 (5) have all smaller elements to the left and all larger to the right, so 3 candidates.",
            "In a strictly decreasing array, no element has all smaller elements on its left and all larger on its right (except none here), giving 0.",
            "Duplicates cannot be strictly smaller/greater than each other: only index 0 (1) and index 3 (3) qualify, giving 2.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countPivotCandidates",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = nums[i] if nums[i] < suffix_min[i + 1] else suffix_min[i + 1]
        count = 0
        prefix_max = -10**18
        for i, x in enumerate(nums):
            left_ok = i == 0 or prefix_max < x
            right_ok = i == n - 1 or x < suffix_min[i + 1]
            if left_ok and right_ok:
                count += 1
            if x > prefix_max:
                prefix_max = x
        return count""",
        "java": """        int n = nums.length;
        int[] suffixMin = new int[n];
        suffixMin[n - 1] = nums[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            suffixMin[i] = Math.min(nums[i], suffixMin[i + 1]);
        }
        int count = 0;
        int prefixMax = Integer.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            boolean leftOk = (i == 0) || (prefixMax < nums[i]);
            boolean rightOk = (i == n - 1) || (nums[i] < suffixMin[i + 1]);
            if (leftOk && rightOk) {
                count++;
            }
            if (nums[i] > prefixMax) {
                prefixMax = nums[i];
            }
        }
        return count;""",
        "brute": """        n = len(nums)
        count = 0
        for i in range(n):
            if all(nums[j] < nums[i] for j in range(i)) and all(nums[j] > nums[i] for j in range(i + 1, n)):
                count += 1
        return count""",
        "visible": [
            {"nums": [1, 3, 2, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [1, 2, 2, 3]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [-1000000000, 0, 1000000000]},
            {"nums": [2, 1, 3, 5, 4, 6]},
            {"nums": [-5, -10, -2, -1, 0, 10, 5]},
            {"nums": [1, 1, 2, 3, 3]},
            {"nums": _rng_ints(4901, 500, -1000, 1000)},
            {"nums": list(range(200)) + [201, 200] + list(range(202, 500))},
        ],
    },
    # 50
    {
        "slug": "50-sort-a-k-sorted-array",
        "title": "Sort a K-Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Uber"],
        "desc": (
            "Given an integer array `nums` and an integer `k` (`0 <= k < nums.length`) such that every element "
            "in `nums` is at most `k` positions away from its target index in the ascending sorted array, "
            "return the fully sorted array. Aim for `O(n log(k + 1))` time and `O(k)` auxiliary space using "
            "a min-heap."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= k < nums.length",
            "-10^9 <= nums[i] <= 10^9",
            "Every element in nums is at most k positions away from its sorted index.",
        ],
        "hints": [
            "The smallest element of the entire array must appear among the first `k + 1` elements.",
            "Maintain a min-heap of size `k + 1`: push the first `k + 1` elements, then repeatedly pop the minimum into the result and push the next element.",
        ],
        "explanations": [
            "Each element is within 3 positions of its sorted index; sorting yields [2, 3, 5, 6, 8, 9, 10].",
            "With k = 0 the array is already sorted: [1, 4, 7, 9].",
            "Negative and duplicate values are sorted cleanly within distance 2: [-5, -2, -2, 0, 3, 4].",
        ],
        "time": "O(n log k)",
        "space": "O(k)",
        "method": "sortKSortedArray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        heap = nums[: min(k + 1, n)]
        heapq.heapify(heap)
        res = []
        for i in range(k + 1, n):
            res.append(heapq.heappushpop(heap, nums[i]))
        while heap:
            res.append(heapq.heappop(heap))
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        int init = Math.min(k + 1, n);
        for (int i = 0; i < init; i++) {
            pq.offer(nums[i]);
        }
        int out = 0;
        for (int i = init; i < n; i++) {
            res[out++] = pq.poll();
            pq.offer(nums[i]);
        }
        while (!pq.isEmpty()) {
            res[out++] = pq.poll();
        }
        return res;""",
        "brute": """        return sorted(nums)""",
        "visible": [
            {"nums": [6, 5, 3, 2, 8, 10, 9], "k": 3},
            {"nums": [1, 4, 7, 9], "k": 0},
            {"nums": [-2, -5, 0, -2, 4, 3], "k": 2},
        ],
        "hidden": [
            {"nums": [10], "k": 0},
            {"nums": [2, 1], "k": 1},
            {"nums": [5, 5, 5, 5, 5], "k": 2},
            {"nums": [5, 4, 3, 2, 1], "k": 4},
            {"nums": [-1000000000, 1000000000, 0], "k": 2},
            {"nums": [2, 1, 4, 3, 6, 5, 8, 7], "k": 1},
            {"nums": [3, 2, 1, 6, 5, 4, 9, 8, 7], "k": 2},
            {"nums": _rng_ksorted(5001, 1500, 15, -100000, 100000), "k": 15},
            {"nums": _rng_ksorted(5002, 2000, 50, -1000000000, 1000000000), "k": 50},
        ],
    },
    # 51
    {
        "slug": "51-build-max-heap-bottom-up",
        "title": "Build Max Heap Bottom-Up",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Microsoft", "Google", "Oracle"],
        "desc": (
            "Given an integer array `nums`, transform it into a 0-indexed binary max-heap using Floyd's "
            "bottom-up heap construction algorithm. Iterate `i` from `floor(n / 2) - 1` down to `0` and sift "
            "down index `i`: while a child has a strictly greater value than the current node, swap the "
            "current node with its larger child and continue sifting down. If both children (`2*idx + 1` and "
            "`2*idx + 2`) exist and have equal values strictly greater than the parent, choose the left child. "
            "Return the resulting array."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "All indices `>= floor(n / 2)` are leaves and already satisfy the max-heap property trivially.",
            "Sift down from `n // 2 - 1` down to `0` in `O(n)` total time; check `right < n and a[right] > a[left]` strictly so ties favor the left child.",
        ],
        "explanations": [
            "Sifting down i=2 (3->7), i=1 (2->5), i=0 (1->7->6) produces [7, 5, 6, 4, 2, 1, 3].",
            "Already a valid max-heap, so no swaps occur.",
            "Both children of index 0 equal 5 (> 1), so tie-breaking picks left child (index 1), giving [5, 1, 5].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "buildMaxHeap",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        a = list(nums)
        n = len(a)
        for start in range(n // 2 - 1, -1, -1):
            i = start
            while True:
                left = 2 * i + 1
                if left >= n:
                    break
                best = left
                right = left + 1
                if right < n and a[right] > a[left]:
                    best = right
                if a[best] > a[i]:
                    a[i], a[best] = a[best], a[i]
                    i = best
                else:
                    break
        return a""",
        "java": """        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        for (int start = n / 2 - 1; start >= 0; start--) {
            int i = start;
            while (true) {
                int left = 2 * i + 1;
                if (left >= n) {
                    break;
                }
                int best = left;
                int right = left + 1;
                if (right < n && a[right] > a[left]) {
                    best = right;
                }
                if (a[best] > a[i]) {
                    int tmp = a[i];
                    a[i] = a[best];
                    a[best] = tmp;
                    i = best;
                } else {
                    break;
                }
            }
        }
        return a;""",
        "brute": """        a = list(nums)
        n = len(a)

        def sift_down(i: int) -> None:
            left, right = 2 * i + 1, 2 * i + 2
            best = i
            if left < n and a[left] > a[best]:
                best = left
            if right < n and a[right] > a[best]:
                best = right
            if best != i:
                a[i], a[best] = a[best], a[i]
                sift_down(best)

        for i in range(n // 2 - 1, -1, -1):
            sift_down(i)
        return a""",
        "visible": [
            {"nums": [1, 2, 3, 4, 5, 6, 7]},
            {"nums": [10, 8, 9, 4, 5, 1]},
            {"nums": [1, 5, 5]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [42]},
            {"nums": [1, 2]},
            {"nums": [5, 5, 5, 5, 5, 5]},
            {"nums": [-10, -5, -1, -20, -3, -2, -100]},
            {"nums": [1, 10, 10, 2, 3, 10, 10]},
            {"nums": [-1000000000, 0, 1000000000, 1000000000]},
            {"nums": _rng_ints(5101, 1500, -10000, 10000)},
            {"nums": _rng_ints(5102, 2500, -1000000000, 1000000000)},
        ],
    },
    # 52
    {
        "slug": "52-validate-min-heap-array",
        "title": "Validate Binary Min-Heap Array",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Microsoft", "Google", "Adobe"],
        "desc": (
            "Given an integer array `nums`, return `true` if `nums` represents a valid 0-indexed binary "
            "min-heap, and `false` otherwise. An array satisfies the binary min-heap property if for every "
            "index `i`, `nums[i] <= nums[2*i + 1]` whenever `2*i + 1 < nums.length` and "
            "`nums[i] <= nums[2*i + 2]` whenever `2*i + 2 < nums.length`. Empty and single-element arrays "
            "are valid min-heaps."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Only indices `0` through `floor(n / 2) - 1` have children in a 0-indexed binary heap.",
            "Verify every parent is less than or equal to its existing left and right children in one linear pass.",
        ],
        "explanations": [
            "Every parent is <= its children: 1 <= (3, 2), 3 <= (7, 5), 2 <= 4.",
            "Parent at index 1 has value 5, which is greater than its left child 2 at index 3.",
            "All equal elements satisfy parent <= child everywhere.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "isMinHeap",
        "params": [("nums", "int[]")],
        "ret": "boolean",
        "py": """        n = len(nums)
        for i in range(n // 2):
            left = 2 * i + 1
            right = left + 1
            if nums[i] > nums[left]:
                return False
            if right < n and nums[i] > nums[right]:
                return False
        return True""",
        "java": """        int n = nums.length;
        for (int i = 0; i < n / 2; i++) {
            int left = 2 * i + 1;
            int right = left + 1;
            if (nums[i] > nums[left]) {
                return false;
            }
            if (right < n && nums[i] > nums[right]) {
                return false;
            }
        }
        return true;""",
        "brute": """        for j in range(1, len(nums)):
            if nums[(j - 1) // 2] > nums[j]:
                return False
        return True""",
        "visible": [
            {"nums": [1, 3, 2, 7, 5, 4]},
            {"nums": [1, 5, 3, 2, 6]},
            {"nums": [4, 4, 4, 4]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [99]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [1, 2, 3, 4, 5, 6, 7]},
            {"nums": [10, 9, 8, 7, 6, 5]},
            {"nums": [-1000000000, -500, 0, 1000000000, -500, 1]},
            {"nums": _rng_min_heap(5201, 2500, -1000000000, 1000000000)},
            {"nums": _rng_broken_min_heap(5202, 2500, -100000, 100000)},
        ],
    },
    # 53
    {
        "slug": "53-count-floyd-min-heapify-swaps",
        "title": "Count Floyd Min-Heapify Swaps",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Google", "Oracle", "Salesforce"],
        "desc": (
            "Given an integer array `nums`, perform Floyd's bottom-up binary min-heap construction iterating "
            "`i` from `floor(n / 2) - 1` down to `0`. During each sift-down step, compare the current node "
            "with its existing children (`2*idx + 1` and `2*idx + 2`); if the smaller child (breaking ties "
            "in favor of the left child) is strictly less than the current node, swap them and continue "
            "sifting down. Return the total number of swaps performed."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Floyd's bottom-up min-heapify takes `O(n)` time and performs strictly fewer than `n` swaps.",
            "When comparing left and right children, only switch `smallest` to `right` if `a[right] < a[left]` strictly, and only swap with parent if `a[smallest] < a[i]` strictly.",
        ],
        "explanations": [
            "i=1: swap(4,1) -> [5,1,3,4,2]; i=0: swap(5,1) then swap(5,2) -> [1,2,3,4,5]. Total 3 swaps.",
            "Already a valid min-heap, so 0 swaps are performed.",
            "i=0: left and right children both equal 1 (< 5), tie picks left child, 1 swap total.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countHeapifySwaps",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        a = list(nums)
        n = len(a)
        swaps = 0
        for start in range(n // 2 - 1, -1, -1):
            i = start
            while True:
                left = 2 * i + 1
                if left >= n:
                    break
                best = left
                right = left + 1
                if right < n and a[right] < a[left]:
                    best = right
                if a[best] < a[i]:
                    a[i], a[best] = a[best], a[i]
                    swaps += 1
                    i = best
                else:
                    break
        return swaps""",
        "java": """        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        int swaps = 0;
        for (int start = n / 2 - 1; start >= 0; start--) {
            int i = start;
            while (true) {
                int left = 2 * i + 1;
                if (left >= n) {
                    break;
                }
                int best = left;
                int right = left + 1;
                if (right < n && a[right] < a[left]) {
                    best = right;
                }
                if (a[best] < a[i]) {
                    int tmp = a[i];
                    a[i] = a[best];
                    a[best] = tmp;
                    swaps++;
                    i = best;
                } else {
                    break;
                }
            }
        }
        return swaps;""",
        "brute": """        a = list(nums)
        n = len(a)
        swaps = 0

        def sift(i: int) -> None:
            nonlocal swaps
            left, right = 2 * i + 1, 2 * i + 2
            best = i
            if left < n and a[left] < a[best]:
                best = left
            if right < n and a[right] < a[best]:
                best = right
            if best != i:
                a[i], a[best] = a[best], a[i]
                swaps += 1
                sift(best)

        for i in range(n // 2 - 1, -1, -1):
            sift(i)
        return swaps""",
        "visible": [
            {"nums": [5, 4, 3, 1, 2]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 1, 1]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [10]},
            {"nums": [2, 1]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [7, 6, 5, 4, 3, 2, 1]},
            {"nums": [10, 5, 5, 1, 2, 10, 10]},
            {"nums": [1000000000, 0, -1000000000, -1000000000]},
            {"nums": _rng_ints(5301, 1500, -10000, 10000)},
            {"nums": _rng_ints(5302, 2500, -1000000000, 1000000000)},
        ],
    },
    # 54
    {
        "slug": "54-running-kth-smallest-element",
        "title": "Running Kth Smallest Element",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given an integer array `nums` and a positive integer `k`, return an integer array `res` of the "
            "same length where `res[i]` is the `k`-th smallest element (1-indexed, counting duplicates) among "
            "the prefix `nums[0..i]`. If `i + 1 < k`, set `res[i] = -1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "To track the `k`-th smallest element as numbers arrive, you only need to keep the `k` smallest elements seen so far.",
            "Store those `k` smallest elements in a max-heap: the top of the max-heap is always the `k`-th smallest element.",
        ],
        "explanations": [
            "For k = 2: prefixes have 2nd smallest elements [-1, 5, 3, 3, 2, 2].",
            "For k = 1: each entry is simply the running minimum [4, 2, 2, -1].",
            "For k = 3: duplicates count separately, so prefixes give [-1, -1, 5, 5, 5].",
        ],
        "time": "O(n log k)",
        "space": "O(k)",
        "method": "runningKthSmallest",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        max_heap: List[int] = []
        res: List[int] = []
        for x in nums:
            if len(max_heap) < k:
                heapq.heappush(max_heap, -x)
            elif x < -max_heap[0]:
                heapq.heapreplace(max_heap, -x)
            res.append(-max_heap[0] if len(max_heap) == k else -1)
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            if (maxHeap.size() < k) {
                maxHeap.offer(x);
            } else if (x < maxHeap.peek()) {
                maxHeap.poll();
                maxHeap.offer(x);
            }
            res[i] = maxHeap.size() == k ? maxHeap.peek() : -1;
        }
        return res;""",
        "brute": """        res = []
        for i in range(len(nums)):
            if i + 1 < k:
                res.append(-1)
            else:
                res.append(sorted(nums[: i + 1])[k - 1])
        return res""",
        "visible": [
            {"nums": [5, 1, 3, 6, 2, 4], "k": 2},
            {"nums": [4, 2, 9, -1], "k": 1},
            {"nums": [5, 5, 5, 1, 5], "k": 3},
        ],
        "hidden": [
            {"nums": [7], "k": 1},
            {"nums": [3, 1, 2], "k": 3},
            {"nums": [-10, -20, -30, -40], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 4},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 3},
            {"nums": [1000000000, -1000000000, 0, -1000000000], "k": 2},
            {"nums": [9, 9, 9, 9, 9], "k": 5},
            {"nums": _rng_ints(5401, 400, -100000, 100000), "k": 25},
            {"nums": _rng_ints(5402, 500, -1000000000, 1000000000), "k": 100},
        ],
    },
    # 55
    {
        "slug": "55-k-closest-elements-in-unsorted-array",
        "title": "K Closest Elements in an Unsorted Array",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Meta", "Google", "Uber", "LinkedIn"],
        "desc": (
            "Given an unsorted integer array `nums`, a positive integer `k`, and an integer `target`, return "
            "the `k` elements from `nums` that are closest to `target`, sorted in non-decreasing order. "
            "Distance is measured by `abs(x - target)`; if two elements have equal distance to `target`, "
            "the smaller value is considered closer."
        ),
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^9 <= nums[i], target <= 10^9",
        ],
        "hints": [
            "Use a max-heap of size `k` ordered by `(abs(x - target), x)` largest-first so the worst candidate is always at the top.",
            "Be careful to compute `abs(x - target)` using 64-bit integers in Java to avoid signed 32-bit overflow.",
        ],
        "explanations": [
            "Distances to 5 are: 10->5, 2->3, 14->9, 4->1, 7->2, 6->1. The 3 closest are 4, 6, 7.",
            "Distances to 3 are 1 for both 2 and 4; tie-breaking prefers the smaller value 2, giving [2, 3].",
            "Distances to 0 are [1, 1, 2, 2]; the 2 closest are -1 and 1.",
        ],
        "time": "O(n log k)",
        "space": "O(k)",
        "method": "kClosestElements",
        "params": [("nums", "int[]"), ("k", "int"), ("target", "int")],
        "ret": "int[]",
        "py": """        heap: List[tuple[int, int]] = []
        for x in nums:
            entry = (-abs(x - target), -x)
            if len(heap) < k:
                heapq.heappush(heap, entry)
            elif entry > heap[0]:
                heapq.heapreplace(heap, entry)
        res = [-x for _, x in heap]
        res.sort()
        return res""",
        "java": """        PriorityQueue<Integer> maxHeap = new PriorityQueue<>((a, b) -> {
            long da = Math.abs((long) a - (long) target);
            long db = Math.abs((long) b - (long) target);
            if (da != db) {
                return Long.compare(db, da);
            }
            return Integer.compare(b, a);
        });
        for (int x : nums) {
            if (maxHeap.size() < k) {
                maxHeap.offer(x);
            } else {
                int top = maxHeap.peek();
                long dx = Math.abs((long) x - (long) target);
                long dt = Math.abs((long) top - (long) target);
                if (dx < dt || (dx == dt && x < top)) {
                    maxHeap.poll();
                    maxHeap.offer(x);
                }
            }
        }
        int[] res = new int[k];
        for (int i = 0; i < k; i++) {
            res[i] = maxHeap.poll();
        }
        Arrays.sort(res);
        return res;""",
        "brute": """        chosen = sorted(nums, key=lambda x: (abs(x - target), x))[:k]
        chosen.sort()
        return chosen""",
        "visible": [
            {"nums": [10, 2, 14, 4, 7, 6], "k": 3, "target": 5},
            {"nums": [4, 2, 3, 5, 1], "k": 2, "target": 3},
            {"nums": [2, -2, 1, -1], "k": 2, "target": 0},
        ],
        "hidden": [
            {"nums": [42], "k": 1, "target": -100},
            {"nums": [5, 5, 5, 5], "k": 3, "target": 5},
            {"nums": [1, 2, 3, 4, 5], "k": 5, "target": 3},
            {"nums": [10, 0], "k": 1, "target": 5},
            {"nums": [-1000000000, 1000000000, 0], "k": 2, "target": 1000000000},
            {"nums": [-1000000000, 1000000000, -999999999], "k": 2, "target": -1000000000},
            {"nums": [8, 4, 6, 2, 6, 4], "k": 3, "target": 5},
            {"nums": _rng_ints(5501, 1500, -10000, 10000), "k": 50, "target": 123},
            {"nums": _rng_ints(5502, 2000, -1000000000, 1000000000), "k": 200, "target": -500000000},
        ],
    },
    # 56
    {
        "slug": "56-reduce-array-size-to-the-half",
        "title": "Reduce Array Size to the Half",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an integer array `arr`. You may choose a set of integers and remove all occurrences "
            "of those integers from `arr`. Return the minimum size of the chosen set such that at least half "
            "of the elements in `arr` (i.e. `ceil(arr.length / 2)`) are removed."
        ),
        "cons": [
            "2 <= arr.length <= 10^5",
            "arr.length is even.",
            "1 <= arr[i] <= 10^5",
        ],
        "hints": [
            "To remove at least half the array using the fewest distinct values, always remove the most frequent values first.",
            "Count the frequency of each value and extract frequencies from a max-heap until the removed count reaches `n / 2`.",
        ],
        "explanations": [
            "Frequencies are 3:4, 5:3, 2:2, 7:1. Removing {3, 5} removes 7 >= 5 elements, so minimum set size is 2.",
            "All 6 elements are 7, so removing {7} removes all 6 >= 3 elements; answer is 1.",
            "All 4 elements are distinct, so any 2 distinct elements remove 2 >= 2 elements; answer is 2.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minSetSize",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        counts = Counter(arr)
        max_heap = [-c for c in counts.values()]
        heapq.heapify(max_heap)
        target = (len(arr) + 1) // 2
        removed = 0
        sets = 0
        while removed < target:
            removed += -heapq.heappop(max_heap)
            sets += 1
        return sets""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) {
            freq.merge(x, 1, Integer::sum);
        }
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        maxHeap.addAll(freq.values());
        int target = (arr.length + 1) / 2;
        int removed = 0;
        int sets = 0;
        while (removed < target) {
            removed += maxHeap.poll();
            sets++;
        }
        return sets;""",
        "brute": """        counts = Counter(arr)
        target = (len(arr) + 1) // 2
        removed = 0
        sets = 0
        while removed < target:
            best_k = max(counts, key=counts.get)
            removed += counts.pop(best_k)
            sets += 1
        return sets""",
        "visible": [
            {"arr": [3, 3, 3, 3, 5, 5, 5, 2, 2, 7]},
            {"arr": [7, 7, 7, 7, 7, 7]},
            {"arr": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"arr": [1, 2]},
            {"arr": [5, 5]},
            {"arr": [1, 9, 1, 9, 1, 9, 2, 3]},
            {"arr": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
            {"arr": [10, 10, 10, 10, 10, 1, 2, 3, 4, 5]},
            {"arr": [100000, 100000, 1, 1, 2, 3]},
            {"arr": [4, 4, 4, 3, 3, 3, 2, 2, 1, 1]},
            {"arr": _rng_ints(5601, 1000, 1, 50)},
            {"arr": _rng_ints(5602, 1500, 1, 400)},
        ],
    },
    # 57
    {
        "slug": "57-last-stone-weight",
        "title": "Last Stone Weight",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Apple"],
        "desc": (
            "You are given an array of positive integers `stones` where `stones[i]` is the weight of the "
            "`i`-th stone. On each turn, choose the two heaviest remaining stones with weights `x <= y` and "
            "smash them together: if `x == y`, both stones are destroyed; if `x < y`, the stone of weight `x` "
            "is destroyed and the stone of weight `y` now has weight `y - x`. Repeat until at most one stone "
            "remains, and return the weight of that last stone, or `0` if no stones remain."
        ),
        "cons": [
            "1 <= stones.length <= 10^4",
            "1 <= stones[i] <= 10^9",
        ],
        "hints": [
            "You repeatedly need the two largest elements and occasionally insert their difference back.",
            "A max-heap supports both extracting the two largest weights and inserting the remainder in `O(log n)` time per turn.",
        ],
        "explanations": [
            "Smash 8 & 7 -> 1; 4 & 2 -> 2; 2 & 1 -> 1; 1 & 1 -> 0; remaining stone has weight 1.",
            "Only one stone of weight 5 remains immediately.",
            "4 & 4 smash to 0, leaving 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "lastStoneWeight",
        "params": [("stones", "int[]")],
        "ret": "int",
        "py": """        heap = [-x for x in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            y = -heapq.heappop(heap)
            x = -heapq.heappop(heap)
            if y > x:
                heapq.heappush(heap, -(y - x))
        return -heap[0] if heap else 0""",
        "java": """        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        for (int s : stones) {
            pq.offer(s);
        }
        while (pq.size() > 1) {
            int y = pq.poll();
            int x = pq.poll();
            if (y > x) {
                pq.offer(y - x);
            }
        }
        return pq.isEmpty() ? 0 : pq.poll();""",
        "brute": """        a = list(stones)
        while len(a) > 1:
            a.sort()
            y = a.pop()
            x = a.pop()
            if y > x:
                a.append(y - x)
        return a[0] if a else 0""",
        "visible": [
            {"stones": [2, 7, 4, 1, 8, 1]},
            {"stones": [5]},
            {"stones": [4, 4]},
        ],
        "hidden": [
            {"stones": [1, 3]},
            {"stones": [10, 10, 10, 10]},
            {"stones": [10, 10, 10]},
            {"stones": [1, 2, 3, 4, 5, 6, 7]},
            {"stones": [1000000000, 1000000000, 999999999]},
            {"stones": [100, 1, 1, 1, 1, 1]},
            {"stones": [31, 26, 33, 21, 40]},
            {"stones": _rng_ints(5701, 400, 1, 100000)},
            {"stones": _rng_ints(5702, 600, 1, 1000000000)},
        ],
    },
    # 58
    {
        "slug": "58-final-array-state-after-k-multiplications",
        "title": "Final Array State After K Multiplications",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "desc": (
            "You are given an integer array `nums`, an integer `k`, and an integer `multiplier`. Perform the "
            "following operation exactly `k` times: find the minimum value in `nums` (if multiple indices share "
            "the minimum value, pick the one with the smallest index) and replace it with `value * multiplier`. "
            "Return the final array of 64-bit integers after all `k` operations."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "1 <= nums[i] <= 10^5",
            "1 <= k <= 10^4",
            "1 <= multiplier <= 5",
            "Every intermediate and final value in nums is guaranteed not to exceed 10^18.",
        ],
        "hints": [
            "Maintain a min-heap of `(currentValue, index)` pairs so ties automatically resolve to the smallest index.",
            "In each of the `k` steps, pop the smallest `(val, idx)`, multiply `val` by `multiplier`, write it back, and push `(val * multiplier, idx)` back onto the heap.",
        ],
        "explanations": [
            "Steps: [2,1,3,5,6]->[2,2,3,5,6]->[4,2,3,5,6]->[4,4,3,5,6]->[4,4,6,5,6]->[8,4,6,5,6].",
            "Steps: [1,2]->[3,2]->[3,6]->[9,6].",
            "With multiplier = 1, the array never changes.",
        ],
        "time": "O(n + k log n)",
        "space": "O(n)",
        "method": "getFinalState",
        "params": [("nums", "int[]"), ("k", "int"), ("multiplier", "int")],
        "ret": "long[]",
        "py": """        res = [int(x) for x in nums]
        heap = [(res[i], i) for i in range(len(res))]
        heapq.heapify(heap)
        for _ in range(k):
            val, idx = heapq.heappop(heap)
            val *= multiplier
            res[idx] = val
            heapq.heappush(heap, (val, idx))
        return res""",
        "java": """        int n = nums.length;
        long[] res = new long[n];
        PriorityQueue<long[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Long.compare(a[0], b[0]);
            }
            return Long.compare(a[1], b[1]);
        });
        for (int i = 0; i < n; i++) {
            res[i] = nums[i];
            pq.offer(new long[]{res[i], i});
        }
        for (int step = 0; step < k; step++) {
            long[] top = pq.poll();
            top[0] *= multiplier;
            res[(int) top[1]] = top[0];
            pq.offer(top);
        }
        return res;""",
        "brute": """        res = [int(x) for x in nums]
        for _ in range(k):
            best = 0
            for i in range(1, len(res)):
                if res[i] < res[best]:
                    best = i
            res[best] *= multiplier
        return res""",
        "visible": [
            {"nums": [2, 1, 3, 5, 6], "k": 5, "multiplier": 2},
            {"nums": [1, 2], "k": 3, "multiplier": 3},
            {"nums": [4, 2, 4], "k": 4, "multiplier": 1},
        ],
        "hidden": [
            {"nums": [7], "k": 10, "multiplier": 5},
            {"nums": [5, 5, 5, 5], "k": 6, "multiplier": 2},
            {"nums": [10, 9, 8, 7, 6], "k": 5, "multiplier": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 1, "multiplier": 5},
            {"nums": [100000, 100000], "k": 10, "multiplier": 5},
            {"nums": [3, 1, 1, 3, 1], "k": 7, "multiplier": 3},
            {"nums": [1, 100, 10000], "k": 8, "multiplier": 4},
            {"nums": _rng_ints(5801, 300, 1, 10000), "k": 600, "multiplier": 2},
            {"nums": _rng_ints(5802, 500, 1, 100000), "k": 1000, "multiplier": 3},
        ],
    },
    # 59
    {
        "slug": "59-take-gifts-from-the-richest-pile",
        "title": "Take Gifts From the Richest Pile",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Amazon", "Google", "Meta", "Adobe"],
        "desc": (
            "You are given an integer array `gifts` denoting the number of gifts in each pile, and a positive "
            "integer `k`. Every second for `k` seconds, pick a pile with the maximum number of gifts `x` and "
            "replace it with `floor(sqrt(x))`. Return the total number of gifts remaining across all piles "
            "after `k` seconds."
        ),
        "cons": [
            "1 <= gifts.length <= 10^5",
            "1 <= gifts[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Maintain a max-heap of pile sizes so you can always extract the richest pile in `O(log n)` time.",
            "In each of the `k` seconds, pop `x`, push `floor(sqrt(x))` back, and sum all remaining values using a 64-bit integer.",
        ],
        "explanations": [
            "After 4 seconds: 100->10, 64->8, 25->5, 10->3. Remaining piles [5, 8, 9, 4, 3] sum to 29.",
            "Every pile is already 1, and floor(sqrt(1)) == 1, so sum stays 4.",
            "16 -> 4 -> 2 after 2 seconds, leaving 2.",
        ],
        "time": "O(n + k log n)",
        "space": "O(n)",
        "method": "pickGifts",
        "params": [("gifts", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        heap = [-x for x in gifts]
        heapq.heapify(heap)
        for _ in range(k):
            top = -heap[0]
            if top == 1:
                break
            heapq.heapreplace(heap, -math.isqrt(top))
        return -sum(heap)""",
        "java": """        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());
        for (int g : gifts) {
            pq.offer(g);
        }
        for (int i = 0; i < k; i++) {
            int top = pq.peek();
            if (top == 1) {
                break;
            }
            pq.poll();
            pq.offer((int) Math.sqrt(top));
        }
        long total = 0;
        for (int g : pq) {
            total += g;
        }
        return total;""",
        "brute": """        a = list(gifts)
        for _ in range(k):
            best = 0
            for i in range(1, len(a)):
                if a[i] > a[best]:
                    best = i
            if a[best] == 1:
                break
            a[best] = math.isqrt(a[best])
        return sum(a)""",
        "visible": [
            {"gifts": [25, 64, 9, 4, 100], "k": 4},
            {"gifts": [1, 1, 1, 1], "k": 4},
            {"gifts": [16], "k": 2},
        ],
        "hidden": [
            {"gifts": [1000000000], "k": 1},
            {"gifts": [1000000000], "k": 100},
            {"gifts": [999999999, 1000000000, 999999998], "k": 2},
            {"gifts": [2, 3, 4, 5, 6], "k": 5},
            {"gifts": [100, 100, 100, 100], "k": 4},
            {"gifts": [1000000000, 1000000000, 1000000000, 1000000000], "k": 1},
            {"gifts": [81, 49, 36, 25, 16, 9], "k": 10},
            {"gifts": _rng_ints(5901, 400, 1, 1000000), "k": 500},
            {"gifts": _rng_ints(5902, 500, 1, 1000000000), "k": 600},
        ],
    },
    # 60
    {
        "slug": "60-relative-ranks",
        "title": "Relative Ranks",
        "difficulty": "Easy",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Apple", "LinkedIn"],
        "desc": (
            "You are given an integer array `score` of length `n`, where `score[i]` is the score of the "
            "`i`-th athlete in a competition. All scores are unique. Athletes are ranked in descending order "
            "of score: 1st place receives `\"Gold Medal\"`, 2nd place receives `\"Silver Medal\"`, 3rd place "
            "receives `\"Bronze Medal\"`, and the `r`-th place athlete (`r >= 4`) receives the string "
            "representation of `r`. Return a string array `answer` of length `n` where `answer[i]` is the "
            "rank of the `i`-th athlete."
        ),
        "cons": [
            "1 <= score.length <= 10^4",
            "0 <= score[i] <= 10^6",
            "All values in score are unique.",
        ],
        "hints": [
            "Pair each score with its original index so you can place the rank string back in the right position.",
            "Push `(-score[i], i)` into a heap (or sort indices by descending score) and assign ranks `1..n` as you pop.",
        ],
        "explanations": [
            "Scores [5, 4, 3, 2, 1] are already descending, giving Gold, Silver, Bronze, '4', '5'.",
            "Order of scores is 10(idx 0), 9(idx 3), 8(idx 2), 4(idx 4), 3(idx 1).",
            "Single athlete receives 'Gold Medal'.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "findRelativeRanks",
        "params": [("score", "int[]")],
        "ret": "String[]",
        "py": """        n = len(score)
        heap = [(-score[i], i) for i in range(n)]
        heapq.heapify(heap)
        medals = ("Gold Medal", "Silver Medal", "Bronze Medal")
        ans = [""] * n
        for rank in range(1, n + 1):
            _, idx = heapq.heappop(heap)
            ans[idx] = medals[rank - 1] if rank <= 3 else str(rank)
        return ans""",
        "java": """        int n = score.length;
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        for (int i = 0; i < n; i++) {
            pq.offer(new int[]{score[i], i});
        }
        String[] ans = new String[n];
        for (int rank = 1; rank <= n; rank++) {
            int idx = pq.poll()[1];
            if (rank == 1) {
                ans[idx] = "Gold Medal";
            } else if (rank == 2) {
                ans[idx] = "Silver Medal";
            } else if (rank == 3) {
                ans[idx] = "Bronze Medal";
            } else {
                ans[idx] = String.valueOf(rank);
            }
        }
        return ans;""",
        "brute": """        medals = ("Gold Medal", "Silver Medal", "Bronze Medal")
        ans = []
        for x in score:
            rank = 1 + sum(1 for y in score if y > x)
            ans.append(medals[rank - 1] if rank <= 3 else str(rank))
        return ans""",
        "visible": [
            {"score": [5, 4, 3, 2, 1]},
            {"score": [10, 3, 8, 9, 4]},
            {"score": [100]},
        ],
        "hidden": [
            {"score": [0, 1]},
            {"score": [3, 1, 2]},
            {"score": [1, 2, 3, 4, 5, 6]},
            {"score": [1000000, 0, 500000, 250000]},
            {"score": [42, 7, 99, 13, 88]},
            {"score": [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]},
            {"score": [50, 10, 40, 20, 30]},
            {"score": _rng_distinct(6001, 400, 0, 100000)},
            {"score": _rng_distinct(6002, 600, 0, 1000000)},
        ],
    },
    # 61
    {
        "slug": "61-lexicographically-smallest-reorganized-string",
        "title": "Lexicographically Smallest Reorganized String",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Microsoft"],
        "desc": (
            "Given a string `s` consisting only of lowercase English letters, rearrange its characters so "
            "that no two adjacent characters are identical. Among all valid rearrangements, return the "
            "lexicographically smallest string. If no valid rearrangement exists, return the empty string `\"\"`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of lowercase English letters ('a' through 'z').",
        ],
        "hints": [
            "A valid rearrangement exists if and only if the maximum character frequency does not exceed `ceil(n / 2)`.",
            "Build the answer left to right with `rem` characters left: if `rem` is odd and some character has frequency `(rem + 1) / 2`, you MUST place that character next; otherwise, place the lexicographically smallest available character different from the previous character.",
        ],
        "explanations": [
            "Only valid rearrangement of 'aab' is 'aba'.",
            "'a' appears 3 times in length 4 (> ceil(4/2) = 2), so no valid rearrangement exists; return ''.",
            "Among valid rearrangements of 'aabbcc', 'ababcc' has adjacent 'c's (invalid), while 'abacbc' is valid and lexicographically smallest.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "lexSmallestReorganize",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if max(cnt) > (n + 1) // 2:
            return ""
        # Max-heap of (-count, char_idx) with lazy invalidation
        max_heap = [(-cnt[c], c) for c in range(26) if cnt[c] > 0]
        heapq.heapify(max_heap)
        res: List[str] = []
        prev = -1
        for pos in range(n):
            rem = n - pos
            while max_heap and -max_heap[0][0] != cnt[max_heap[0][1]]:
                heapq.heappop(max_heap)
            forced = -1
            if rem % 2 == 1 and max_heap and -max_heap[0][0] == (rem + 1) // 2:
                forced = max_heap[0][1]
            if forced != -1:
                pick = forced
            else:
                pick = -1
                for c in range(26):
                    if cnt[c] > 0 and c != prev:
                        pick = c
                        break
            res.append(chr(97 + pick))
            cnt[pick] -= 1
            if cnt[pick] > 0:
                heapq.heappush(max_heap, (-cnt[pick], pick))
            prev = pick
        return "".join(res)""",
        "java": """        int n = s.length();
        int[] cnt = new int[26];
        int maxFreq = 0;
        for (int i = 0; i < n; i++) {
            int c = s.charAt(i) - 'a';
            cnt[c]++;
            if (cnt[c] > maxFreq) {
                maxFreq = cnt[c];
            }
        }
        if (maxFreq > (n + 1) / 2) {
            return "";
        }
        PriorityQueue<int[]> maxHeap = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(b[0], a[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        for (int c = 0; c < 26; c++) {
            if (cnt[c] > 0) {
                maxHeap.offer(new int[]{cnt[c], c});
            }
        }
        StringBuilder sb = new StringBuilder(n);
        int prev = -1;
        for (int pos = 0; pos < n; pos++) {
            int rem = n - pos;
            while (!maxHeap.isEmpty() && maxHeap.peek()[0] != cnt[maxHeap.peek()[1]]) {
                maxHeap.poll();
            }
            int pick = -1;
            if ((rem & 1) == 1 && !maxHeap.isEmpty() && maxHeap.peek()[0] == (rem + 1) / 2) {
                pick = maxHeap.peek()[1];
            } else {
                for (int c = 0; c < 26; c++) {
                    if (cnt[c] > 0 && c != prev) {
                        pick = c;
                        break;
                    }
                }
            }
            sb.append((char) ('a' + pick));
            cnt[pick]--;
            if (cnt[pick] > 0) {
                maxHeap.offer(new int[]{cnt[pick], pick});
            }
            prev = pick;
        }
        return sb.toString();""",
        "brute": """        n = len(s)
        cnt = [0] * 26
        for ch in s:
            cnt[ord(ch) - 97] += 1
        if n <= 8:
            best = []

            def backtrack(prev: int, path: List[str]) -> bool:
                if len(path) == n:
                    best.append("".join(path))
                    return True
                for c in range(26):
                    if cnt[c] > 0 and c != prev:
                        cnt[c] -= 1
                        path.append(chr(97 + c))
                        if backtrack(c, path):
                            return True
                        path.pop()
                        cnt[c] += 1
                return False

            backtrack(-1, [])
            return best[0] if best else ""
        # Direct feasibility-oracle greedy: try 'a'..'z' in order and test exact remaining feasibility
        if max(cnt) > (n + 1) // 2:
            return ""
        res = []
        prev = -1
        for pos in range(n):
            rem_after = n - pos - 1
            for c in range(26):
                if cnt[c] == 0 or c == prev:
                    continue
                cnt[c] -= 1
                ok = cnt[c] <= rem_after // 2
                if ok:
                    limit = (rem_after + 1) // 2
                    for d in range(26):
                        if d != c and cnt[d] > limit:
                            ok = False
                            break
                if ok:
                    res.append(chr(97 + c))
                    prev = c
                    break
                cnt[c] += 1
        return "".join(res)""",
        "visible": [
            {"s": "aab"},
            {"s": "aaab"},
            {"s": "aabbcc"},
        ],
        "hidden": [
            {"s": "z"},
            {"s": "aa"},
            {"s": "zzzaa"},
            {"s": "bbccaaa"},
            {"s": "vvvlo"},
            {"s": "aabbccdd"},
            {"s": "zzzzab"},
            {"s": _rng_lower_str(6101, 1500, "abcde")},
            {"s": _rng_lower_str(6102, 2500)},
        ],
    },
    # 62
    {
        "slug": "62-minimum-number-of-refueling-stops",
        "title": "Minimum Number of Refueling Stops",
        "difficulty": "Hard",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Uber", "Microsoft", "Meta"],
        "desc": (
            "A car travels from position `0` to a destination `target` miles east, starting with `startFuel` "
            "liters of fuel (burning 1 liter per mile). Along the route are gas stations given as "
            "`stations[i] = [position_i, fuel_i]` sorted in strictly increasing order of `position_i` "
            "(`0 < position_i < target`). The car has an unlimited tank and may stop at any station to transfer "
            "all of that station's fuel into the tank. Return the minimum number of refueling stops needed to "
            "reach `target`, or `-1` if reaching `target` is impossible."
        ),
        "cons": [
            "1 <= target, startFuel <= 10^9",
            "0 <= stations.length <= 500",
            "0 < stations[i][0] < target",
            "stations[i][0] < stations[i + 1][0]",
            "1 <= stations[i][1] <= 10^9",
        ],
        "hints": [
            "Drive as far as possible without stopping, remembering every station you pass as a potential refueling option.",
            "Whenever your fuel is insufficient to reach the next position (or `target`), retroactively refuel at the passed station with the largest fuel using a max-heap.",
        ],
        "explanations": [
            "Start with 1 liter, already enough to reach target = 1 with 0 stops.",
            "With 1 liter you cannot even reach the first station at mile 10, so return -1.",
            "Stop at mile 10 (+60 -> 70) and mile 60 (+40 -> 110 >= 100), taking 2 stops.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minRefuelStops",
        "params": [("target", "int"), ("startFuel", "int"), ("stations", "int[][]")],
        "ret": "int",
        "py": """        max_heap: List[int] = []
        fuel = startFuel
        stops = 0
        for pos, cap in stations + [[target, 0]]:
            while fuel < pos:
                if not max_heap:
                    return -1
                fuel += -heapq.heappop(max_heap)
                stops += 1
            heapq.heappush(max_heap, -cap)
        return stops""",
        "java": """        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        long fuel = startFuel;
        int stops = 0;
        int n = stations.length;
        for (int i = 0; i <= n; i++) {
            int pos = (i < n) ? stations[i][0] : target;
            int cap = (i < n) ? stations[i][1] : 0;
            while (fuel < pos) {
                if (maxHeap.isEmpty()) {
                    return -1;
                }
                fuel += maxHeap.poll();
                stops++;
            }
            maxHeap.offer(cap);
        }
        return stops;""",
        "brute": """        n = len(stations)
        dp = [startFuel] + [-1] * n
        for i, (pos, cap) in enumerate(stations):
            for t in range(i, -1, -1):
                if dp[t] >= pos:
                    if dp[t] + cap > dp[t + 1]:
                        dp[t + 1] = dp[t] + cap
        for t in range(n + 1):
            if dp[t] >= target:
                return t
        return -1""",
        "visible": [
            {"target": 1, "startFuel": 1, "stations": []},
            {"target": 100, "startFuel": 1, "stations": [[10, 100]]},
            {"target": 100, "startFuel": 10, "stations": [[10, 60], [20, 30], [30, 30], [60, 40]]},
        ],
        "hidden": [
            {"target": 100, "startFuel": 100, "stations": [[10, 50], [50, 50]]},
            {"target": 100, "startFuel": 50, "stations": [[25, 25], [50, 25], [75, 25]]},
            {"target": 100, "startFuel": 25, "stations": [[25, 25], [50, 25], [75, 25]]},
            {"target": 100, "startFuel": 25, "stations": [[25, 24], [50, 50]]},
            {"target": 1000000000, "startFuel": 100000000, "stations": [[100000000, 500000000], [500000000, 500000000]]},
            {"target": 1000, "startFuel": 83, "stations": [[25, 27], [36, 187], [140, 186], [378, 6], [492, 202], [517, 89], [579, 234], [673, 86], [808, 53], [954, 49]]},
            {"target": 200, "startFuel": 50, "stations": [[25, 30], [50, 10], [60, 100], [150, 50]]},
            {"target": 100000, "startFuel": 500, "stations": _rng_stations(6201, 300, 100000, 1000)},
            {"target": 500000, "startFuel": 2000, "stations": _rng_stations(6202, 500, 500000, 1500)},
        ],
    },
    # 63
    {
        "slug": "63-maximum-performance-of-a-team",
        "title": "Maximum Performance of a Team",
        "difficulty": "Hard",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given two integer arrays `speed` and `efficiency` of length `n`, and an integer `k`. "
            "Choose at most `k` distinct engineers out of the `n` engineers to form a team with maximum "
            "performance. The performance of a team is defined as `(sum of chosen engineers' speeds) * "
            "(minimum efficiency among chosen engineers)`. Return the maximum performance modulo `10^9 + 7`."
        ),
        "cons": [
            "1 <= k <= n <= 10^5",
            "speed.length == n",
            "efficiency.length == n",
            "1 <= speed[i] <= 10^5",
            "1 <= efficiency[i] <= 10^8",
        ],
        "hints": [
            "Sort engineers by `efficiency` in descending order so each engineer considered becomes the minimum efficiency of the current candidate team.",
            "Maintain a min-heap of at most `k` speeds seen so far and their running sum; evict the smallest speed whenever the heap exceeds size `k`.",
        ],
        "explanations": [
            "Choose engineers with (speed=10, efficiency=4) and (speed=5, efficiency=7): (10 + 5) * 4 = 60.",
            "Choose engineers with speeds 2, 10, and 5 (efficiencies 5, 4, 7): (2 + 10 + 5) * 4 = 68.",
            "Choose the 4 engineers with efficiencies 9, 7, 5, and 4 (speeds 1, 5, 2, 10): (1 + 5 + 2 + 10) * 4 = 72.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "maxPerformance",
        "params": [("n", "int"), ("speed", "int[]"), ("efficiency", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        MOD = 10**9 + 7
        engineers = sorted(zip(efficiency, speed), reverse=True)
        min_heap: List[int] = []
        speed_sum = 0
        best = 0
        for eff, spd in engineers:
            if len(min_heap) == k:
                speed_sum -= heapq.heappop(min_heap)
            heapq.heappush(min_heap, spd)
            speed_sum += spd
            perf = speed_sum * eff
            if perf > best:
                best = perf
        return best % MOD""",
        "java": """        int MOD = 1_000_000_007;
        int[][] eng = new int[n][2];
        for (int i = 0; i < n; i++) {
            eng[i][0] = efficiency[i];
            eng[i][1] = speed[i];
        }
        Arrays.sort(eng, (a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        long speedSum = 0;
        long best = 0;
        for (int[] e : eng) {
            if (minHeap.size() == k) {
                speedSum -= minHeap.poll();
            }
            minHeap.offer(e[1]);
            speedSum += e[1];
            long perf = speedSum * (long) e[0];
            if (perf > best) {
                best = perf;
            }
        }
        return (int) (best % MOD);""",
        "brute": """        MOD = 10**9 + 7
        best = 0
        for i in range(n):
            eff = efficiency[i]
            others = sorted((speed[j] for j in range(n) if j != i and efficiency[j] >= eff), reverse=True)
            total_speed = speed[i] + sum(others[: k - 1])
            perf = total_speed * eff
            if perf > best:
                best = perf
        return best % MOD""",
        "visible": [
            {"n": 6, "speed": [2, 10, 3, 1, 5, 8], "efficiency": [5, 4, 3, 9, 7, 2], "k": 2},
            {"n": 6, "speed": [2, 10, 3, 1, 5, 8], "efficiency": [5, 4, 3, 9, 7, 2], "k": 3},
            {"n": 6, "speed": [2, 10, 3, 1, 5, 8], "efficiency": [5, 4, 3, 9, 7, 2], "k": 4},
        ],
        "hidden": [
            {"n": 1, "speed": [100000], "efficiency": [100000000], "k": 1},
            {"n": 3, "speed": [2, 8, 2], "efficiency": [2, 7, 1], "k": 2},
            {"n": 4, "speed": [5, 5, 5, 5], "efficiency": [10, 10, 10, 10], "k": 3},
            {"n": 5, "speed": [1, 2, 3, 4, 5], "efficiency": [5, 4, 3, 2, 1], "k": 1},
            {"n": 5, "speed": [100000, 100000, 100000, 100000, 100000], "efficiency": [100000000, 100000000, 100000000, 100000000, 100000000], "k": 5},
            {"n": 4, "speed": [100, 1, 1, 1], "efficiency": [1, 100, 100, 100], "k": 4},
            {"n": 5, "speed": [10, 20, 30, 40, 50], "efficiency": [10, 10, 10, 10, 10], "k": 5},
            {"n": 300, "speed": _rng_ints(6301, 300, 1, 100000), "efficiency": _rng_ints(6302, 300, 1, 100000000), "k": 30},
            {"n": 450, "speed": _rng_ints(6303, 450, 1, 100000), "efficiency": _rng_ints(6304, 450, 1, 100000000), "k": 100},
        ],
    },
    # 64
    {
        "slug": "64-ipo-maximize-capital",
        "title": "IPO Maximize Capital",
        "difficulty": "Hard",
        "subtopic": "Heap Sort",
        "companies": ["Goldman Sachs", "Google", "Amazon", "Bloomberg", "Meta"],
        "desc": (
            "You start with initial capital `w` and may complete at most `k` distinct projects out of `n` "
            "available projects. Project `i` requires a minimum capital of `capital[i]` to begin and yields "
            "a pure profit of `profits[i]` upon completion (your capital increases by `profits[i]`; the "
            "required capital is not deducted). Return the maximum final capital you can achieve after "
            "completing at most `k` projects."
        ),
        "cons": [
            "1 <= k <= 10^5",
            "0 <= w <= 10^9",
            "1 <= profits.length <= 10^5",
            "profits.length == capital.length",
            "0 <= profits[i] <= 10^4",
            "0 <= capital[i] <= 10^9",
        ],
        "hints": [
            "Whenever you choose the next project, you want the highest-profit project whose required capital does not exceed your current capital `w`.",
            "Sort projects by `capital` ascending and sweep a pointer forward, pushing newly unlocked profits into a max-heap and picking the top profit up to `k` times.",
        ],
        "explanations": [
            "Start w = 0: do project 0 (+1 -> w = 1), then project 2 (+3 -> w = 4). Total = 4.",
            "Start w = 0: do project 0 (+1 -> 1), project 1 (+2 -> 3), project 2 (+3 -> 6). Total = 6.",
            "No project is affordable with w = 0 since all require capital >= 1, so final capital stays 0.",
        ],
        "time": "O(n log n + k log n)",
        "space": "O(n)",
        "method": "findMaximizedCapital",
        "params": [("k", "int"), ("w", "int"), ("profits", "int[]"), ("capital", "int[]")],
        "ret": "int",
        "py": """        projects = sorted(zip(capital, profits))
        max_heap: List[int] = []
        i = 0
        n = len(projects)
        for _ in range(k):
            while i < n and projects[i][0] <= w:
                heapq.heappush(max_heap, -projects[i][1])
                i += 1
            if not max_heap:
                break
            w += -heapq.heappop(max_heap)
        return w""",
        "java": """        int n = profits.length;
        int[][] projects = new int[n][2];
        for (int i = 0; i < n; i++) {
            projects[i][0] = capital[i];
            projects[i][1] = profits[i];
        }
        Arrays.sort(projects, (a, b) -> Integer.compare(a[0], b[0]));
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        int idx = 0;
        for (int step = 0; step < k; step++) {
            while (idx < n && projects[idx][0] <= w) {
                maxHeap.offer(projects[idx][1]);
                idx++;
            }
            if (maxHeap.isEmpty()) {
                break;
            }
            w += maxHeap.poll();
        }
        return w;""",
        "brute": """        n = len(profits)
        used = [False] * n
        for _ in range(min(k, n)):
            best = -1
            for i in range(n):
                if not used[i] and capital[i] <= w:
                    if best == -1 or profits[i] > profits[best]:
                        best = i
            if best == -1:
                break
            used[best] = True
            w += profits[best]
        return w""",
        "visible": [
            {"k": 2, "w": 0, "profits": [1, 2, 3], "capital": [0, 1, 1]},
            {"k": 3, "w": 0, "profits": [1, 2, 3], "capital": [0, 1, 2]},
            {"k": 2, "w": 0, "profits": [5, 10], "capital": [1, 2]},
        ],
        "hidden": [
            {"k": 1, "w": 0, "profits": [10], "capital": [0]},
            {"k": 10, "w": 0, "profits": [1, 2, 3], "capital": [0, 1, 2]},
            {"k": 3, "w": 5, "profits": [0, 0, 0], "capital": [0, 0, 0]},
            {"k": 2, "w": 1000000000, "profits": [10000, 10000, 5000], "capital": [1000000000, 1000000000, 0]},
            {"k": 4, "w": 2, "profits": [5, 1, 8, 3, 2], "capital": [2, 1, 7, 2, 0]},
            {"k": 3, "w": 1, "profits": [10, 10, 10, 10], "capital": [1, 1, 1, 1]},
            {"k": 5, "w": 0, "profits": [1, 1, 1, 100], "capital": [0, 1, 2, 3]},
            {"k": 300, "w": 100, "profits": _rng_ints(6401, 400, 0, 10000), "capital": _rng_ints(6402, 400, 0, 500000)},
            {"k": 400, "w": 50, "profits": _rng_ints(6403, 600, 0, 10000), "capital": _rng_ints(6404, 600, 0, 1000000)},
        ],
    },
    # 65
    {
        "slug": "65-course-schedule-iii",
        "title": "Course Schedule III",
        "difficulty": "Hard",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Salesforce"],
        "desc": (
            "There are `n` different online courses represented by a 2D array `courses`, where "
            "`courses[i] = [duration_i, lastDay_i]` indicates that the `i`-th course takes `duration_i` "
            "continuous days and must be finished on or before day `lastDay_i`. You start on day `1` and "
            "cannot take two or more courses simultaneously. Return the maximum number of courses you can take."
        ),
        "cons": [
            "1 <= courses.length <= 10^4",
            "1 <= duration_i, lastDay_i <= 10^4",
        ],
        "hints": [
            "Sort the courses by their deadline `lastDay` in ascending order (Earliest Deadline First).",
            "Maintain a running total time and a max-heap of durations of chosen courses: whenever adding a course exceeds its deadline, drop the single longest course currently in the heap.",
        ],
        "explanations": [
            "Take [100, 200], [200, 1300], and [1000, 1250] (finishing at 100, 1100, 1300) for 3 courses.",
            "The single course takes 1 day and finishes by day 2, so 1 course.",
            "Both courses require 3 days but must finish by day 2, so 0 courses can be taken.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "scheduleCourse",
        "params": [("courses", "int[][]")],
        "ret": "int",
        "py": """        courses_sorted = sorted(courses, key=lambda c: c[1])
        max_heap: List[int] = []
        total = 0
        for dur, end in courses_sorted:
            total += dur
            heapq.heappush(max_heap, -dur)
            if total > end:
                total -= -heapq.heappop(max_heap)
        return len(max_heap)""",
        "java": """        int[][] sorted = new int[courses.length][2];
        for (int i = 0; i < courses.length; i++) {
            sorted[i][0] = courses[i][0];
            sorted[i][1] = courses[i][1];
        }
        Arrays.sort(sorted, (a, b) -> Integer.compare(a[1], b[1]));
        PriorityQueue<Integer> maxHeap = new PriorityQueue<>(Collections.reverseOrder());
        int total = 0;
        for (int[] c : sorted) {
            total += c[0];
            maxHeap.offer(c[0]);
            if (total > c[1]) {
                total -= maxHeap.poll();
            }
        }
        return maxHeap.size();""",
        "brute": """        cs = sorted(courses, key=lambda c: c[1])
        # O(n^2) DP: dp[j] = minimum total time to complete j courses
        INF = 10**18
        dp = [0]
        for dur, end in cs:
            dp.append(INF)
            for j in range(len(dp) - 1, 0, -1):
                if dp[j - 1] + dur <= end and dp[j - 1] + dur < dp[j]:
                    dp[j] = dp[j - 1] + dur
            while dp[-1] == INF:
                dp.pop()
        return len(dp) - 1""",
        "visible": [
            {"courses": [[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]},
            {"courses": [[1, 2]]},
            {"courses": [[3, 2], [4, 3]]},
        ],
        "hidden": [
            {"courses": [[5, 5]]},
            {"courses": [[6, 5]]},
            {"courses": [[5, 5], [4, 6], [2, 6]]},
            {"courses": [[1, 2], [2, 3], [3, 4], [4, 5]]},
            {"courses": [[10, 10], [2, 12], [2, 12], [2, 12], [2, 12], [2, 12]]},
            {"courses": [[5, 15], [3, 19], [6, 7], [2, 10], [5, 16], [8, 14], [10, 11], [2, 19]]},
            {"courses": [[100, 100], [100, 200], [100, 300], [100, 400]]},
            {"courses": _rng_courses(6501, 250, 200, 5000)},
            {"courses": _rng_courses(6502, 400, 300, 10000)},
        ],
    },
    # 66
    {
        "slug": "66-single-threaded-cpu",
        "title": "Single-Threaded CPU",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": (
            "You are given `n` tasks labeled `0` to `n - 1` represented by a 2D array `tasks`, where "
            "`tasks[i] = [enqueueTime_i, processingTime_i]` means task `i` becomes available at "
            "`enqueueTime_i` and requires `processingTime_i` units of time to finish. A single-threaded CPU "
            "runs non-preemptively: whenever idle and tasks are available, it chooses the available task with "
            "the smallest `processingTime` (breaking ties by smallest original index); if idle and no tasks "
            "are available, time jumps forward to the next task's `enqueueTime`. Return the order of task "
            "indices executed by the CPU."
        ),
        "cons": [
            "1 <= tasks.length <= 10^5",
            "tasks[i].length == 2",
            "1 <= enqueueTime_i, processingTime_i <= 10^9",
        ],
        "hints": [
            "Sort tasks by `enqueueTime` while preserving their original index so you can unlock tasks chronologically.",
            "Maintain a min-heap ordered by `(processingTime, originalIndex)` and use a 64-bit integer for the simulation clock `time`.",
        ],
        "explanations": [
            "At t=1 task 0 runs (1->3); at t=3 tasks 1 & 2 are available, task 2 is shorter (3->7); then task 3 (7->9); finally task 1 (9->13). Order: [0, 2, 3, 1].",
            "At t=7 tasks 0,1,2,3,4 are all available; shortest processing times yield [4, 3, 2, 0, 1].",
            "Tasks arrive with gaps so CPU jumps to each enqueueTime; order is [1, 0].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "getOrder",
        "params": [("tasks", "int[][]")],
        "ret": "int[]",
        "py": """        n = len(tasks)
        indexed = sorted((tasks[i][0], tasks[i][1], i) for i in range(n))
        heap: List[tuple[int, int]] = []
        res: List[int] = []
        t = 0
        i = 0
        while i < n or heap:
            if not heap and t < indexed[i][0]:
                t = indexed[i][0]
            while i < n and indexed[i][0] <= t:
                heapq.heappush(heap, (indexed[i][1], indexed[i][2]))
                i += 1
            proc, idx = heapq.heappop(heap)
            res.append(idx)
            t += proc
        return res""",
        "java": """        int n = tasks.length;
        int[][] indexed = new int[n][3];
        for (int i = 0; i < n; i++) {
            indexed[i][0] = tasks[i][0];
            indexed[i][1] = tasks[i][1];
            indexed[i][2] = i;
        }
        Arrays.sort(indexed, (a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[2], b[2]);
        });
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        long t = 0;
        int i = 0, out = 0;
        while (i < n || !pq.isEmpty()) {
            if (pq.isEmpty() && t < indexed[i][0]) {
                t = indexed[i][0];
            }
            while (i < n && indexed[i][0] <= t) {
                pq.offer(new int[]{indexed[i][1], indexed[i][2]});
                i++;
            }
            int[] top = pq.poll();
            res[out++] = top[1];
            t += top[0];
        }
        return res;""",
        "brute": """        n = len(tasks)
        done = [False] * n
        res = []
        t = 0
        for _ in range(n):
            avail = [i for i in range(n) if not done[i] and tasks[i][0] <= t]
            if not avail:
                t = min(tasks[i][0] for i in range(n) if not done[i])
                avail = [i for i in range(n) if not done[i] and tasks[i][0] <= t]
            best = min(avail, key=lambda i: (tasks[i][1], i))
            done[best] = True
            res.append(best)
            t += tasks[best][1]
        return res""",
        "visible": [
            {"tasks": [[1, 2], [2, 4], [3, 2], [4, 1]]},
            {"tasks": [[7, 10], [7, 12], [7, 5], [7, 4], [7, 2]]},
            {"tasks": [[10, 5], [1, 2]]},
        ],
        "hidden": [
            {"tasks": [[5, 10]]},
            {"tasks": [[1, 5], [1, 5], [1, 5]]},
            {"tasks": [[1000000000, 1000000000], [1000000000, 1000000000], [1000000000, 1]]},
            {"tasks": [[19, 13], [16, 9], [21, 10], [32, 25], [37, 4], [49, 24], [2, 15], [38, 41], [37, 34], [33, 6], [45, 4], [18, 18], [46, 39], [12, 24]]},
            {"tasks": [[5, 2], [7, 2], [9, 4], [6, 3], [5, 10], [1, 1]]},
            {"tasks": [[1, 100], [2, 1], [3, 1], [4, 1]]},
            {"tasks": [[100, 10], [100, 10], [200, 5], [200, 5]]},
            {"tasks": _rng_tasks_cpu(6601, 350, 500, 50)},
            {"tasks": _rng_tasks_cpu(6602, 500, 1000000000, 1000000000)},
        ],
    },
    # 67
    {
        "slug": "67-furthest-building-you-can-reach",
        "title": "Furthest Building You Can Reach",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Uber"],
        "desc": (
            "You are given an integer array `heights` representing the heights of buildings, along with "
            "integers `bricks` and `ladders`. You start at building `0` and move sequentially to building "
            "`i + 1`: if `heights[i + 1] <= heights[i]`, you do not need bricks or ladders; if "
            "`heights[i + 1] > heights[i]`, you must use either `heights[i + 1] - heights[i]` bricks or "
            "`1` ladder. Return the furthest 0-based building index you can reach using bricks and ladders "
            "optimally."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^6",
            "0 <= bricks <= 10^9",
            "0 <= ladders <= heights.length",
        ],
        "hints": [
            "Ladders are best saved for the largest positive height jumps encountered along the prefix.",
            "Keep a min-heap of the `ladders` largest climbs seen so far; whenever the heap exceeds `ladders`, pay for the smallest climb in the heap using `bricks`.",
        ],
        "explanations": [
            "Climb 2->7 uses 5 bricks and climb 6->9 uses 1 ladder, reaching index 4; you cannot climb 9->14.",
            "Use the 2 ladders on climbs 4->12 (8) and 3->18 (15), and 7 bricks on climbs 2->7 (5) and 18->20 (2), reaching index 7.",
            "Use 16 of your 17 bricks for the single upward climb 3->19 to reach the last building at index 3.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "furthestBuilding",
        "params": [("heights", "int[]"), ("bricks", "int"), ("ladders", "int")],
        "ret": "int",
        "py": """        min_heap: List[int] = []
        for i in range(len(heights) - 1):
            diff = heights[i + 1] - heights[i]
            if diff > 0:
                heapq.heappush(min_heap, diff)
                if len(min_heap) > ladders:
                    bricks -= heapq.heappop(min_heap)
                    if bricks < 0:
                        return i
        return len(heights) - 1""",
        "java": """        PriorityQueue<Integer> minHeap = new PriorityQueue<>();
        for (int i = 0; i < heights.length - 1; i++) {
            int diff = heights[i + 1] - heights[i];
            if (diff > 0) {
                minHeap.offer(diff);
                if (minHeap.size() > ladders) {
                    bricks -= minHeap.poll();
                    if (bricks < 0) {
                        return i;
                    }
                }
            }
        }
        return heights.length - 1;""",
        "brute": """        def can_reach(target: int) -> bool:
            climbs = [heights[i + 1] - heights[i] for i in range(target) if heights[i + 1] > heights[i]]
            climbs.sort(reverse=True)
            return sum(climbs[ladders:]) <= bricks

        lo, hi = 0, len(heights) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_reach(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "visible": [
            {"heights": [4, 2, 7, 6, 9, 14, 12], "bricks": 5, "ladders": 1},
            {"heights": [4, 12, 2, 7, 3, 18, 20, 3, 19], "bricks": 10, "ladders": 2},
            {"heights": [14, 3, 19, 3], "bricks": 17, "ladders": 0},
        ],
        "hidden": [
            {"heights": [10], "bricks": 0, "ladders": 0},
            {"heights": [1, 100], "bricks": 0, "ladders": 0},
            {"heights": [1, 100], "bricks": 0, "ladders": 1},
            {"heights": [5, 5, 5, 5, 5], "bricks": 0, "ladders": 0},
            {"heights": [10, 9, 8, 7, 6], "bricks": 0, "ladders": 0},
            {"heights": [1, 2, 3, 4, 5, 6, 7], "bricks": 3, "ladders": 2},
            {"heights": [1, 1000000, 1, 1000000, 1, 1000000], "bricks": 1000000, "ladders": 1},
            {"heights": _rng_ints(6701, 1500, 1, 10000), "bricks": 50000, "ladders": 50},
            {"heights": _rng_ints(6702, 2500, 1, 1000000), "bricks": 50000000, "ladders": 100},
        ],
    },
    # 68
    {
        "slug": "68-process-tasks-using-servers",
        "title": "Process Tasks Using Servers",
        "difficulty": "Medium",
        "subtopic": "Heap Sort",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Netflix"],
        "desc": (
            "You are given two 0-indexed integer arrays `servers` of length `n` and `tasks` of length `m`, "
            "where `servers[i]` is the weight of the `i`-th server and `tasks[j]` is the time needed to "
            "process the `j`-th task. Task `j` arrives at second `j` and enters a FIFO queue. Whenever free "
            "servers and queued tasks both exist, assign the earliest queued task to the free server with "
            "the smallest weight (breaking ties by smallest server index). If no servers are free, wait until "
            "the earliest busy server completes; if multiple servers become free simultaneously, assign tasks "
            "in FIFO order. A server starting task `j` at time `t` becomes free again at `t + tasks[j]`. "
            "Return an integer array `ans` of length `m` where `ans[j]` is the server index assigned to task `j`."
        ),
        "cons": [
            "1 <= servers.length <= 2 * 10^5",
            "1 <= tasks.length <= 2 * 10^5",
            "1 <= servers[i], tasks[j] <= 2 * 10^5",
        ],
        "hints": [
            "Use two min-heaps: `free` ordered by `(weight, index)` and `busy` ordered by `(freeTime, weight, index)`.",
            "Process tasks `j = 0..m-1` in order, advancing clock `t = max(t, j)`; if `free` is empty, advance `t` to `busy[0].freeTime`, release all servers with `freeTime <= t`, and assign the best free server.",
        ],
        "explanations": [
            "t=0: task 0->s2 (free 1); t=1: s2 frees, task 1->s2 (free 3); t=2: task 2->s0 (free 5); t=3: s2 frees, task 3->s2 (free 5); t=4: task 4->s1 (free 5); t=5: s0,s1,s2 free, task 5->s2.",
            "Servers [5,1,4,3,2] assign tasks [2,1,2,4,5,2,1] to [1, 4, 1, 4, 1, 3, 2].",
            "With a single server, every task is assigned to server 0.",
        ],
        "time": "O((n + m) log n)",
        "space": "O(n)",
        "method": "assignTasks",
        "params": [("servers", "int[]"), ("tasks", "int[]")],
        "ret": "int[]",
        "py": """        free = [(w, i) for i, w in enumerate(servers)]
        heapq.heapify(free)
        busy: List[tuple[int, int, int]] = []
        ans: List[int] = []
        t = 0
        for j, dur in enumerate(tasks):
            if j > t:
                t = j
            if not free and busy[0][0] > t:
                t = busy[0][0]
            while busy and busy[0][0] <= t:
                _, w, idx = heapq.heappop(busy)
                heapq.heappush(free, (w, idx))
            w, idx = heapq.heappop(free)
            ans.append(idx)
            heapq.heappush(busy, (t + dur, w, idx))
        return ans""",
        "java": """        int n = servers.length;
        int m = tasks.length;
        PriorityQueue<int[]> free = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Integer.compare(a[0], b[0]);
            }
            return Integer.compare(a[1], b[1]);
        });
        for (int i = 0; i < n; i++) {
            free.offer(new int[]{servers[i], i});
        }
        PriorityQueue<long[]> busy = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) {
                return Long.compare(a[0], b[0]);
            }
            if (a[1] != b[1]) {
                return Long.compare(a[1], b[1]);
            }
            return Long.compare(a[2], b[2]);
        });
        int[] ans = new int[m];
        long t = 0;
        for (int j = 0; j < m; j++) {
            if (j > t) {
                t = j;
            }
            if (free.isEmpty() && busy.peek()[0] > t) {
                t = busy.peek()[0];
            }
            while (!busy.isEmpty() && busy.peek()[0] <= t) {
                long[] b = busy.poll();
                free.offer(new int[]{(int) b[1], (int) b[2]});
            }
            int[] s = free.poll();
            ans[j] = s[1];
            busy.offer(new long[]{t + tasks[j], s[0], s[1]});
        }
        return ans;""",
        "brute": """        n = len(servers)
        avail = [0] * n
        ans = []
        t = 0
        for j, dur in enumerate(tasks):
            if j > t:
                t = j
            ready = [i for i in range(n) if avail[i] <= t]
            if not ready:
                t = min(avail)
                ready = [i for i in range(n) if avail[i] <= t]
            best = min(ready, key=lambda i: (servers[i], i))
            avail[best] = t + dur
            ans.append(best)
        return ans""",
        "visible": [
            {"servers": [3, 3, 2], "tasks": [1, 2, 3, 2, 1, 2]},
            {"servers": [5, 1, 4, 3, 2], "tasks": [2, 1, 2, 4, 5, 2, 1]},
            {"servers": [10], "tasks": [5, 10, 3]},
        ],
        "hidden": [
            {"servers": [1, 1, 1], "tasks": [10, 10, 10, 10, 10]},
            {"servers": [10, 20, 30], "tasks": [1]},
            {"servers": [10, 5, 5], "tasks": [100, 100, 100, 1, 1, 1]},
            {"servers": [200000, 200000], "tasks": [200000, 200000, 200000, 200000, 200000]},
            {"servers": [3, 1, 2, 1], "tasks": [5, 1, 2, 3, 1, 4, 2, 1]},
            {"servers": [1, 2, 3, 4, 5], "tasks": [1, 1, 1, 1, 1, 1, 1]},
            {"servers": [5, 4, 3, 2, 1], "tasks": [10, 9, 8, 7, 6, 5, 4, 3]},
            {"servers": _rng_ints(6801, 150, 1, 1000), "tasks": _rng_ints(6802, 400, 1, 500)},
            {"servers": _rng_ints(6803, 250, 1, 200000), "tasks": _rng_ints(6804, 500, 1, 200000)},
        ],
    },
    # 69
    {
        "slug": "69-sort-binary-array",
        "title": "Sort Binary Array",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Microsoft", "Adobe", "Oracle"],
        "desc": (
            "Given an integer array `nums` containing only `0`s and `1`s, sort the array in non-decreasing "
            "order (all `0`s followed by all `1`s) in a single pass using constant extra space, and return "
            "the sorted array."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "nums[i] is either 0 or 1.",
        ],
        "hints": [
            "This is the two-color special case of the Dutch National Flag partitioning problem.",
            "Maintain a pointer `lo` for the next `0` position and swap every `0` encountered into `nums[lo]` while advancing `lo`.",
        ],
        "explanations": [
            "Three 0s followed by two 1s give [0, 0, 0, 1, 1].",
            "Already sorted with all 0s before all 1s.",
            "Reverse-sorted binary array becomes [0, 0, 1, 1, 1].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "sortBinaryArray",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        a = list(nums)
        lo = 0
        for i in range(len(a)):
            if a[i] == 0:
                a[lo], a[i] = a[i], a[lo]
                lo += 1
        return a""",
        "java": """        int[] a = Arrays.copyOf(nums, nums.length);
        int lo = 0;
        for (int i = 0; i < a.length; i++) {
            if (a[i] == 0) {
                int tmp = a[lo];
                a[lo] = a[i];
                a[i] = tmp;
                lo++;
            }
        }
        return a;""",
        "brute": """        return sorted(nums)""",
        "visible": [
            {"nums": [1, 0, 1, 0, 0]},
            {"nums": [0, 0, 1, 1]},
            {"nums": [1, 1, 1, 0, 0]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [1, 1, 1, 1, 1]},
            {"nums": [1, 0]},
            {"nums": [0, 1, 0, 1, 0, 1, 0, 1]},
            {"nums": _rng_ints(6901, 2000, 0, 1)},
            {"nums": _rng_ints(6902, 3000, 0, 1)},
        ],
    },
    # 70
    {
        "slug": "70-three-way-partition-around-range",
        "title": "Three-Way Partition Around a Range",
        "difficulty": "Easy",
        "subtopic": "Dutch Flag",
        "companies": ["Amazon", "Google", "Microsoft", "Meta"],
        "desc": (
            "Given an integer array `nums` and two integers `low` and `high` (`low <= high`), partition "
            "`nums` into three contiguous sections: first all elements strictly less than `low`, then all "
            "elements in the closed range `[low, high]`, and finally all elements strictly greater than `high`. "
            "The relative order of elements within each of the three sections MUST be preserved. Return the "
            "partitioned array."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i], low, high <= 10^9",
            "low <= high",
        ],
        "hints": [
            "Unlike standard in-place Dutch National Flag swapping, stability requires preserving the original relative order within each bucket.",
            "Classify each element into `< low`, `[low, high]`, or `> high` in one linear pass (or count bucket sizes and fill directly into the output array).",
        ],
        "explanations": [
            "Elements < 3 are [1, 2]; elements in [3, 5] are [4, 3, 5]; elements > 5 are [9, 6].",
            "When low == high == 0, negatives come first, then zeros, then positives, each preserving order.",
            "All elements fall inside [1, 10], so the array remains unchanged.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "threeWayPartition",
        "params": [("nums", "int[]"), ("low", "int"), ("high", "int")],
        "ret": "int[]",
        "py": """        lt: List[int] = []
        mid: List[int] = []
        gt: List[int] = []
        for x in nums:
            if x < low:
                lt.append(x)
            elif x <= high:
                mid.append(x)
            else:
                gt.append(x)
        return lt + mid + gt""",
        "java": """        int n = nums.length;
        int cLt = 0, cMid = 0;
        for (int x : nums) {
            if (x < low) {
                cLt++;
            } else if (x <= high) {
                cMid++;
            }
        }
        int[] res = new int[n];
        int p0 = 0, p1 = cLt, p2 = cLt + cMid;
        for (int x : nums) {
            if (x < low) {
                res[p0++] = x;
            } else if (x <= high) {
                res[p1++] = x;
            } else {
                res[p2++] = x;
            }
        }
        return res;""",
        "brute": """        return sorted(nums, key=lambda x: 0 if x < low else (1 if x <= high else 2))""",
        "visible": [
            {"nums": [9, 4, 1, 6, 3, 2, 5], "low": 3, "high": 5},
            {"nums": [3, -1, 0, 2, -5, 0], "low": 0, "high": 0},
            {"nums": [5, 2, 8, 1], "low": 1, "high": 10},
        ],
        "hidden": [
            {"nums": [], "low": 0, "high": 5},
            {"nums": [7], "low": 7, "high": 7},
            {"nums": [5, 5, 5, 5], "low": 5, "high": 5},
            {"nums": [10, 20, 30], "low": 1, "high": 5},
            {"nums": [-10, -20, -30], "low": 0, "high": 5},
            {"nums": [1000000000, -1000000000, 0, 1000000000, -1000000000], "low": -1000000000, "high": 0},
            {"nums": [8, 7, 6, 5, 4, 3, 2, 1], "low": 3, "high": 6},
            {"nums": _rng_ints(7001, 2000, -1000, 1000), "low": -200, "high": 200},
            {"nums": _rng_ints(7002, 3000, -1000000000, 1000000000), "low": -100000000, "high": 100000000},
        ],
    },
    # 71
    {
        "slug": "71-sort-four-colors",
        "title": "Sort Four Colors",
        "difficulty": "Medium",
        "subtopic": "Dutch Flag",
        "companies": ["Google", "Meta", "Amazon", "Microsoft", "Uber"],
        "desc": (
            "Given an integer array `nums` where every element is `0`, `1`, `2`, or `3`, sort the array in "
            "non-decreasing order in `O(n)` time and `O(1)` extra space (without using a built-in sort), "
            "and return the sorted array."
        ),
        "cons": [
            "0 <= nums.length <= 10^5",
            "nums[i] is 0, 1, 2, or 3.",
        ],
        "hints": [
            "Generalize the 3-way Dutch National Flag partition to four regions using boundary pointers `p0`, `p1`, scan index `i`, and right boundary `p3`.",
            "Maintain invariant: `[0..p0-1]` are `0`s, `[p0..p1-1]` are `1`s, `[p1..i-1]` are `2`s, `[i..p3]` are unprocessed, and `[p3+1..n-1]` are `3`s. On `0`, swap `(i, p1)` then `(p1, p0)` and advance `p0, p1, i`.",
        ],
        "explanations": [
            "Sorting [3, 1, 0, 2, 3, 0, 1, 2] yields [0, 0, 1, 1, 2, 2, 3, 3].",
            "Reverse-sorted [3, 2, 1, 0] becomes [0, 1, 2, 3].",
            "Array missing color 1 sorts cleanly to [0, 2, 2, 3, 3].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "sortFourColors",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        a = list(nums)
        p0 = p1 = i = 0
        p3 = len(a) - 1
        while i <= p3:
            val = a[i]
            if val == 3:
                a[i], a[p3] = a[p3], a[i]
                p3 -= 1
            elif val == 2:
                i += 1
            elif val == 1:
                a[i], a[p1] = a[p1], a[i]
                p1 += 1
                i += 1
            else:
                a[i], a[p1] = a[p1], a[i]
                a[p1], a[p0] = a[p0], a[p1]
                p0 += 1
                p1 += 1
                i += 1
        return a""",
        "java": """        int[] a = Arrays.copyOf(nums, nums.length);
        int p0 = 0, p1 = 0, i = 0, p3 = a.length - 1;
        while (i <= p3) {
            int val = a[i];
            if (val == 3) {
                a[i] = a[p3];
                a[p3] = 3;
                p3--;
            } else if (val == 2) {
                i++;
            } else if (val == 1) {
                int tmp = a[i];
                a[i] = a[p1];
                a[p1] = tmp;
                p1++;
                i++;
            } else {
                int tmp = a[i];
                a[i] = a[p1];
                a[p1] = tmp;
                tmp = a[p1];
                a[p1] = a[p0];
                a[p0] = tmp;
                p0++;
                p1++;
                i++;
            }
        }
        return a;""",
        "brute": """        return sorted(nums)""",
        "visible": [
            {"nums": [3, 1, 0, 2, 3, 0, 1, 2]},
            {"nums": [3, 2, 1, 0]},
            {"nums": [2, 3, 0, 3, 2]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [0]},
            {"nums": [3]},
            {"nums": [2, 2, 2, 2]},
            {"nums": [0, 0, 1, 1, 2, 2, 3, 3]},
            {"nums": [3, 3, 0, 0, 3, 0]},
            {"nums": [1, 0, 1, 0, 2, 1, 0]},
            {"nums": _rng_ints(7101, 2000, 0, 3)},
            {"nums": _rng_ints(7102, 3000, 0, 3)},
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

    print(f"Generated {len(TASKS)} sorting problems (42-71) cleanly.")


if __name__ == "__main__":
    main()
