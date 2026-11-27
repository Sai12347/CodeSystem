#!/usr/bin/env python3
"""Generate binary-search problems 45-72 (Batch 2) for AlgoPlay."""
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
        "double": "float",
        "boolean": "bool",
        "char": "str",
        "String": "str",
    }[t]


def _rot(arr: list, shift: int) -> list:
    n = len(arr)
    if n == 0:
        return []
    k = shift % n
    return arr[k:] + arr[:k]


def _rand_rot_inc(seed: int, n: int, lo: int, hi: int, shift: int | None = None) -> list[int]:
    rng = random.Random(seed)
    vals = sorted(rng.sample(range(lo, hi + 1), n))
    k = rng.randint(0, n - 1) if shift is None else shift
    return _rot(vals, k)


def _rand_rot_desc(seed: int, n: int, lo: int, hi: int, shift: int | None = None) -> list[int]:
    rng = random.Random(seed)
    vals = sorted(rng.sample(range(lo, hi + 1), n), reverse=True)
    k = rng.randint(0, n - 1) if shift is None else shift
    return _rot(vals, k)


def _rand_rot_nondec(seed: int, n: int, lo: int, hi: int, shift: int | None = None) -> list[int]:
    rng = random.Random(seed)
    vals = sorted(rng.randint(lo, hi) for _ in range(n))
    k = rng.randint(0, n - 1) if shift is None else shift
    return _rot(vals, k)


def _rand_nearly_sorted(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    vals = sorted(rng.sample(range(lo, hi + 1), n))
    i = 0
    while i + 1 < n:
        if rng.random() < 0.55:
            vals[i], vals[i + 1] = vals[i + 1], vals[i]
            i += 2
        else:
            i += 1
    return vals


def _rand_bitonic(seed: int, inc_len: int, dec_len: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    peak = hi
    left = sorted(rng.sample(range(lo, peak), inc_len - 1))
    right = sorted(rng.sample(range(lo, peak), dec_len), reverse=True)
    return left + [peak] + right


def _rand_rot_strings(seed: int, n: int, min_len: int = 3, max_len: int = 10, shift: int | None = None) -> list[str]:
    rng = random.Random(seed)
    chars = "abcdefghijklmnopqrstuvwxyz"
    seen: set[str] = set()
    while len(seen) < n:
        L = rng.randint(min_len, max_len)
        seen.add("".join(rng.choice(chars) for _ in range(L)))
    vals = sorted(seen)
    k = rng.randint(0, n - 1) if shift is None else shift
    return _rot(vals, k)


def _rand_rot_missing(seed: int, n: int, start: int, missing_offset: int, shift: int) -> list[int]:
    assert 0 < missing_offset < n
    vals = [start + i for i in range(n + 1) if i != missing_offset]
    return _rot(vals, shift)


def _rand_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_distinct_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    vals = rng.sample(range(lo, hi + 1), n)
    rng.shuffle(vals)
    return vals


def _rand_sorted_distinct(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    return sorted(rng.sample(range(lo, hi + 1), n))


def _rand_removable_case(seed: int, s_len: int, p_len: int, rem_len: int) -> dict:
    rng = random.Random(seed)
    chars = "abcdef"
    s_list = [rng.choice(chars) for _ in range(s_len)]
    p_idxs = sorted(rng.sample(range(s_len), p_len))
    p = "".join(s_list[i] for i in p_idxs)
    removable = rng.sample(range(s_len), rem_len)
    return {"s": "".join(s_list), "p": p, "removable": removable}


TASKS: list[dict] = [
    # ==================================================================
    # 45-56: Rotated Array
    # ==================================================================
    {
        "slug": "45-closest-element-in-rotated-sorted-array",
        "title": "Closest Element in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given a strictly increasing integer array `nums` that has been cyclically rotated by some unknown "
            "number of positions, together with an integer `target`.\n\n"
            "Return the element in `nums` whose absolute difference `|x - target|` is **minimum**. "
            "If two elements are equally close to `target`, return the **smaller** element.\n\n"
            "Your algorithm must run in `O(log n)` time."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "nums is a cyclic rotation of a strictly increasing array.",
        ],
        "hints": [
            "First locate the pivot `p` (the index of the minimum element) in `O(log n)` time so you can map any sorted index `i` to `nums[(p + i) % n]`.",
            "Binary search on the virtual sorted array for the first position `i` with `nums[(p + i) % n] >= target`, then compare at most two neighbors (`i - 1` and `i`), breaking ties in favor of the smaller value.",
        ],
        "explanations": [
            "Both 2 and 4 have distance 1 from target 3; breaking ties by returning the smaller value gives 2.",
            "The elements bracketing 8 are 5 (distance 3) and 10 (distance 2), so 10 is closest.",
            "Target 25 exceeds the maximum element 20, so 20 is the closest element.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "closestInRotated",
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
        p = lo

        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(p + mid) % n] < target:
                lo = mid + 1
            else:
                hi = mid

        if lo == 0:
            return nums[p]
        if lo == n:
            return nums[(p + n - 1) % n]
        left_val = nums[(p + lo - 1) % n]
        right_val = nums[(p + lo) % n]
        if abs(left_val - target) <= abs(right_val - target):
            return left_val
        return right_val""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;

        lo = 0;
        hi = n;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[(p + mid) % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }

        if (lo == 0) {
            return nums[p];
        }
        if (lo == n) {
            return nums[(p + n - 1) % n];
        }
        int leftVal = nums[(p + lo - 1) % n];
        int rightVal = nums[(p + lo) % n];
        long dLeft = Math.abs((long) leftVal - target);
        long dRight = Math.abs((long) rightVal - target);
        return dLeft <= dRight ? leftVal : rightVal;""",
        "brute": """        return min(nums, key=lambda x: (abs(x - target), x))""",
        "visible": [
            {"nums": [4, 5, 6, 7, 0, 1, 2], "target": 3},
            {"nums": [10, 20, 30, 1, 5], "target": 8},
            {"nums": [5, 10, 15, 20], "target": 25},
        ],
        "hidden": [
            {"nums": [42], "target": -100},
            {"nums": [10, 2], "target": 6},
            {"nums": [10, 2], "target": 7},
            {"nums": [1000000000, -1000000000, 0], "target": -500000000},
            {"nums": [1000000000, -1000000000, 0], "target": 1000000000},
            {"nums": [-5, -2, 0, -20, -10], "target": -25},
            {"nums": [7, 9, 11, 13, 1, 3, 5], "target": 6},
            {"nums": _rand_rot_inc(4501, 1000, -50000, 50000, shift=371), "target": 1234},
            {"nums": _rand_rot_inc(4502, 2500, -1000000000, 1000000000, shift=1777), "target": -432109876},
        ],
    },
    {
        "slug": "46-pair-sum-existence-in-rotated-sorted-array",
        "title": "Pair Sum Existence in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given a strictly increasing integer array `nums` that has been cyclically rotated by some unknown "
            "number of positions, and an integer `target`.\n\n"
            "Return `true` if there exist two **distinct** indices `i != j` such that `nums[i] + nums[j] == target`, "
            "and `false` otherwise.\n\n"
            "Solve this in `O(n)` time and `O(1)` extra space by locating the rotation pivot via binary search and "
            "sweeping with circular two pointers."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-2 * 10^9 <= target <= 2 * 10^9",
            "nums is a cyclic rotation of a strictly increasing array.",
        ],
        "hints": [
            "Find the index `p` of the minimum element in `O(log n)` using binary search; the maximum element sits right before it at `(p - 1 + n) % n`.",
            "Initialize `left = p` and `right = (p - 1 + n) % n` and advance them circularly (`(left + 1) % n` or `(right - 1 + n) % n`) until they meet.",
        ],
        "explanations": [
            "Elements 6 and 10 sum to 16, so return true.",
            "No two distinct elements in [11, 15, 26, 38, 9, 10] add up to 45, so return false.",
            "Elements -5 and 7 sum to 2, so return true.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "hasPairWithSum",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "boolean",
        "py": """        n = len(nums)
        if n < 2:
            return False
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        left = lo
        right = (lo - 1) % n
        while left != right:
            s = nums[left] + nums[right]
            if s == target:
                return True
            if s < target:
                left = (left + 1) % n
            else:
                right = (right - 1) % n
        return False""",
        "java": """        int n = nums.length;
        if (n < 2) {
            return false;
        }
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int left = lo;
        int right = (lo - 1 + n) % n;
        while (left != right) {
            long s = (long) nums[left] + nums[right];
            if (s == target) {
                return true;
            }
            if (s < target) {
                left = (left + 1) % n;
            } else {
                right = (right - 1 + n) % n;
            }
        }
        return false;""",
        "brute": """        seen = set()
        for x in nums:
            if target - x in seen:
                return True
            seen.add(x)
        return False""",
        "visible": [
            {"nums": [11, 15, 6, 8, 9, 10], "target": 16},
            {"nums": [11, 15, 26, 38, 9, 10], "target": 45},
            {"nums": [3, 7, -5, -2, 0], "target": 2},
        ],
        "hidden": [
            {"nums": [5], "target": 10},
            {"nums": [8, 3], "target": 11},
            {"nums": [8, 3], "target": 6},
            {"nums": [1, 2, 3, 4, 5], "target": 9},
            {"nums": [1, 2, 3, 4, 5], "target": 10},
            {"nums": [1000000000, -1000000000, 999999999], "target": 1999999999},
            {"nums": [-999999999, -1000000000, 5], "target": -1999999999},
            {"nums": _rand_rot_inc(4601, 1200, -10000, 10000, shift=513), "target": 777},
            {"nums": _rand_rot_inc(4602, 2000, -1000000, 1000000, shift=1234), "target": 1999999},
        ],
    },
    {
        "slug": "47-count-pairs-less-than-target-rotated",
        "title": "Count Pairs With Sum Less Than Target in Rotated Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Uber", "Goldman Sachs"],
        "desc": (
            "You are given a strictly increasing integer array `nums` that has been cyclically rotated by some unknown "
            "number of positions, and an integer `target`.\n\n"
            "Return the number of index pairs `(i, j)` with `0 <= i < j < nums.length` such that "
            "`nums[i] + nums[j] < target`.\n\n"
            "Solve this in `O(n)` time and `O(1)` extra space by finding the pivot with binary search and using "
            "circular two pointers."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-2 * 10^9 <= target <= 2 * 10^9",
            "nums is a cyclic rotation of a strictly increasing array.",
        ],
        "hints": [
            "Find the rotation pivot `p` in `O(log n)` time so `val(k) = nums[(p + k) % n]` gives the array in ascending order.",
            "Maintain virtual pointers `l = 0` and `r = n - 1`: whenever `val(l) + val(r) < target`, all `r - l` pairs `(l, l+1..r)` satisfy the inequality, so add `r - l` to the answer and increment `l`; otherwise decrement `r`.",
        ],
        "explanations": [
            "Sorted elements are [1, 2, 3, 4, 5]. The 4 pairs with sum < 6 are (1, 2), (1, 3), (1, 4), and (2, 3).",
            "Sorted elements are [-5, 0, 5, 10, 20]. The 4 valid pairs are (-5, 0), (-5, 5), (-5, 10), and (0, 5).",
            "The smallest pair sum is 5 + 6 = 11, which is not less than 10, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countPairsLessThanTarget",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        if n < 2:
            return 0
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo

        ans = 0
        l, r = 0, n - 1
        while l < r:
            if nums[(p + l) % n] + nums[(p + r) % n] < target:
                ans += r - l
                l += 1
            else:
                r -= 1
        return ans""",
        "java": """        int n = nums.length;
        if (n < 2) {
            return 0L;
        }
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;

        long ans = 0L;
        int l = 0, r = n - 1;
        while (l < r) {
            if ((long) nums[(p + l) % n] + nums[(p + r) % n] < target) {
                ans += (r - l);
                l++;
            } else {
                r--;
            }
        }
        return ans;""",
        "brute": """        s = sorted(nums)
        ans = 0
        for i, x in enumerate(s):
            j = bisect.bisect_left(s, target - x, i + 1)
            ans += j - (i + 1)
        return ans""",
        "visible": [
            {"nums": [4, 5, 1, 2, 3], "target": 6},
            {"nums": [10, 20, -5, 0, 5], "target": 10},
            {"nums": [5, 6, 7], "target": 10},
        ],
        "hidden": [
            {"nums": [10], "target": 100},
            {"nums": [5, 2], "target": 7},
            {"nums": [5, 2], "target": 8},
            {"nums": [0, 1, -3, -2, -1], "target": 0},
            {"nums": [1000000000, -1000000000, 0, 500000000], "target": 1000000000},
            {"nums": [9, 10, 1, 2, 3, 4, 5, 6, 7, 8], "target": 20},
            {"nums": [-1000000000, -999999999, -999999998], "target": -1999999998},
            {"nums": _rand_rot_inc(4701, 1000, -5000, 5000, shift=421), "target": 250},
            {"nums": _rand_rot_inc(4702, 2500, -1000000, 1000000, shift=1888), "target": 500000},
        ],
    },
    {
        "slug": "48-search-in-nearly-sorted-array",
        "title": "Search in Nearly Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Microsoft", "Adobe", "Oracle"],
        "desc": (
            "You are given an integer array `nums` of **distinct** values that is **nearly sorted**: every element "
            "that belongs at index `i` in the strictly ascending sorted order is located at index `i - 1`, `i`, or "
            "`i + 1` in `nums`.\n\n"
            "Given an integer `target`, return its index in `nums` if it is present, or `-1` otherwise. "
            "Your algorithm must run in `O(log n)` time and `O(1)` extra space."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "All elements in nums are distinct.",
            "Every element is displaced by at most 1 position from its strictly sorted position.",
        ],
        "hints": [
            "At each midpoint `mid`, check `nums[mid]` as well as its immediate in-bounds neighbors `nums[mid - 1]` and `nums[mid + 1]`.",
            "Because each element is displaced by at most 1 and all values are distinct, every element at index `>= mid + 2` is strictly greater than `nums[mid]` and every element at index `<= mid - 2` is strictly smaller, so you can safely jump by `mid - 2` or `mid + 2`.",
        ],
        "explanations": [
            "40 is located at index 2.",
            "90 does not appear anywhere in the array, so return -1.",
            "5 is located at index 5.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "searchNearlySorted",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if mid - 1 >= lo and nums[mid - 1] == target:
                return mid - 1
            if mid + 1 <= hi and nums[mid + 1] == target:
                return mid + 1
            if nums[mid] > target:
                hi = mid - 2
            else:
                lo = mid + 2
        return -1""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            }
            if (mid - 1 >= lo && nums[mid - 1] == target) {
                return mid - 1;
            }
            if (mid + 1 <= hi && nums[mid + 1] == target) {
                return mid + 1;
            }
            if (nums[mid] > target) {
                hi = mid - 2;
            } else {
                lo = mid + 2;
            }
        }
        return -1;""",
        "brute": """        for i, v in enumerate(nums):
            if v == target:
                return i
        return -1""",
        "visible": [
            {"nums": [10, 3, 40, 20, 50, 80, 70], "target": 40},
            {"nums": [10, 3, 40, 20, 50, 80, 70], "target": 90},
            {"nums": [2, 1, 4, 3, 6, 5], "target": 5},
        ],
        "hidden": [
            {"nums": [7], "target": 7},
            {"nums": [7], "target": 8},
            {"nums": [5, 2], "target": 2},
            {"nums": [5, 2], "target": 5},
            {"nums": [1, 2, 3, 4, 5, 6, 7], "target": 1},
            {"nums": [-10, -20, 0, -5, 100, 50], "target": -20},
            {"nums": [-10, -20, 0, -5, 100, 50], "target": 75},
            {"nums": _rand_nearly_sorted(4801, 1500, -100000, 100000), "target": _rand_nearly_sorted(4801, 1500, -100000, 100000)[1037]},
            {"nums": _rand_nearly_sorted(4802, 2500, -1000000, 1000000), "target": -9999999},
        ],
    },
    {
        "slug": "49-search-in-bitonic-array",
        "title": "Search in Bitonic Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Meta", "Amazon", "Salesforce"],
        "desc": (
            "You are given a **bitonic** integer array `nums` and an integer `target`.\n\n"
            "An array `nums` is bitonic if there exists an index `peak` (`0 <= peak < nums.length`) such that "
            "`nums[0] < nums[1] < ... < nums[peak]` and `nums[peak] > nums[peak + 1] > ... > nums[nums.length - 1]`.\n\n"
            "Return the **smallest** index `i` such that `nums[i] == target`, or `-1` if `target` does not exist in `nums`. "
            "Your algorithm must run in `O(log n)` time."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "nums is bitonic (strictly increasing up to a peak, then strictly decreasing).",
        ],
        "hints": [
            "First find the peak index in `O(log n)` by comparing `nums[mid]` with `nums[mid + 1]`.",
            "Binary search the strictly ascending prefix `[0, peak]` first so you automatically find the smallest index if `target` appears on both slopes; only search the strictly descending suffix `[peak + 1, n - 1]` if it was not found on the left.",
        ],
        "explanations": [
            "4 appears only on the descending slope at index 4.",
            "4 appears at both index 1 and index 5; the smallest index is 1.",
            "7 is not present on either slope, so return -1.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "searchBitonic",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] < nums[mid + 1]:
                lo = mid + 1
            else:
                hi = mid
        peak = lo

        lo, hi = 0, peak
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1

        lo, hi = peak + 1, n - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] > target:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < nums[mid + 1]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int peak = lo;

        lo = 0;
        hi = peak;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            }
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }

        lo = peak + 1;
        hi = n - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] == target) {
                return mid;
            }
            if (nums[mid] > target) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1;""",
        "brute": """        for i, v in enumerate(nums):
            if v == target:
                return i
        return -1""",
        "visible": [
            {"nums": [1, 3, 8, 12, 4, 2], "target": 4},
            {"nums": [1, 4, 7, 10, 7, 4, 1], "target": 4},
            {"nums": [2, 5, 9, 6, 3], "target": 7},
        ],
        "hidden": [
            {"nums": [5], "target": 5},
            {"nums": [5], "target": 3},
            {"nums": [1, 2, 3, 4, 5], "target": 5},
            {"nums": [9, 7, 5, 3, 1], "target": 3},
            {"nums": [-10, -5, 0, -2, -8, -15], "target": 0},
            {"nums": [-10, -5, 0, -5, -10], "target": -10},
            {"nums": [1, 1000000000, -1000000000], "target": -1000000000},
            {"nums": _rand_bitonic(4901, 700, 600, -50000, 50000), "target": _rand_bitonic(4901, 700, 600, -50000, 50000)[1100]},
            {"nums": _rand_bitonic(4902, 1200, 1200, -1000000, 1000000), "target": 1000001},
        ],
    },
    {
        "slug": "50-range-count-of-target-in-rotated-array",
        "title": "Range Count of Target in Rotated Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Meta", "Google", "Amazon", "LinkedIn"],
        "desc": (
            "You are given a non-decreasing integer array `nums` (which **may contain duplicates**) that has been "
            "cyclically rotated by some unknown number of positions, along with an integer `target`.\n\n"
            "Return the total number of occurrences of `target` in `nums`. Aim for `O(log n)` time whenever boundary "
            "duplicates do not hide the rotation point."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "nums is a cyclic rotation of a non-decreasing array (duplicates allowed).",
        ],
        "hints": [
            "Duplicate values equal to `nums[0]` can wrap across the end of the array; trim any trailing elements equal to `nums[0]` (accounting for them if `target == nums[0]`).",
            "On the remaining prefix `nums[0..r]`, either `nums[0] < nums[r]` (already sorted) or `nums[0] > nums[r]` (a unique drop `p` where `nums[mid] >= nums[0]` transitions from true to false), allowing standard `lower_bound` and `upper_bound` counts on at most two sorted segments.",
        ],
        "explanations": [
            "Target 2 appears 3 times at indices 5, 6, and 7.",
            "Target 2 wraps around the rotation boundary at indices 0, 1, 2, and 5, for a total of 4 occurrences.",
            "Target 4 does not appear in the array, so return 0.",
        ],
        "time": "O(log n) average, O(n) worst-case",
        "space": "O(1)",
        "method": "countTargetInRotated",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        r = n - 1
        while r > 0 and nums[r] == nums[0]:
            r -= 1
        tail_cnt = n - 1 - r
        if r == 0:
            return n if nums[0] == target else 0

        def count_sorted(l: int, h: int) -> int:
            # Count occurrences of target in sorted nums[l..h] inclusive
            lo, hi = l, h + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid
            first = lo
            lo, hi = first, h + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] <= target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo - first

        ans = tail_cnt if target == nums[0] else 0
        if nums[0] < nums[r]:
            return ans + count_sorted(0, r)

        lo, hi = 0, r
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] >= nums[0]:
                lo = mid + 1
            else:
                hi = mid
        p = lo
        return ans + count_sorted(0, p - 1) + count_sorted(p, r)""",
        "java": """        int n = nums.length;
        int r = n - 1;
        while (r > 0 && nums[r] == nums[0]) {
            r--;
        }
        int tailCnt = n - 1 - r;
        if (r == 0) {
            return nums[0] == target ? n : 0;
        }
        int ans = (target == nums[0]) ? tailCnt : 0;
        if (nums[0] < nums[r]) {
            return ans + countSorted(nums, 0, r, target);
        }
        int lo = 0, hi = r;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] >= nums[0]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;
        return ans + countSorted(nums, 0, p - 1, target) + countSorted(nums, p, r, target);""",
        "java_helpers": """
    private int countSorted(int[] nums, int l, int h, int target) {
        int lo = l, hi = h + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int first = lo;
        lo = first;
        hi = h + 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo - first;
    }""",
        "brute": """        return sum(1 for x in nums if x == target)""",
        "visible": [
            {"nums": [4, 5, 5, 6, 1, 2, 2, 2, 3], "target": 2},
            {"nums": [2, 2, 2, 0, 1, 2], "target": 2},
            {"nums": [5, 6, 7, 1, 2, 3], "target": 4},
        ],
        "hidden": [
            {"nums": [7], "target": 7},
            {"nums": [7], "target": 8},
            {"nums": [3, 3, 3, 3, 3], "target": 3},
            {"nums": [3, 3, 3, 3, 3], "target": 2},
            {"nums": [1, 2, 3, 1, 1], "target": 1},
            {"nums": [1, 2, 3, 1, 1], "target": 3},
            {"nums": [2, 2, 2, 2, 0, 1, 1, 2, 2], "target": 1},
            {"nums": _rand_rot_nondec(5001, 1500, -20, 20, shift=612), "target": 5},
            {"nums": _rand_rot_nondec(5002, 2500, -1000, 1000, shift=1901), "target": 0},
        ],
    },
    {
        "slug": "51-minimum-right-shifts-to-sort-array",
        "title": "Minimum Right Shifts to Sort Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Microsoft", "Apple", "Atlassian"],
        "desc": (
            "You are given a 0-indexed integer array `nums` of length `n` containing **distinct** integers.\n\n"
            "Return the **minimum number of right cyclic shifts** required to sort `nums` in strictly ascending order, "
            "or `-1` if it is impossible. One right cyclic shift moves the element at index `i` to `(i + 1) % n`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "All elements in nums are distinct.",
        ],
        "hints": [
            "A cyclically rotated ascending array has at most one index `idx` where `nums[idx] > nums[idx + 1]`.",
            "If there are 0 drops, the array is already sorted (`0` shifts). If there is exactly 1 drop at `idx`, it can be sorted iff `nums[n - 1] < nums[0]`, requiring `n - 1 - idx` right shifts.",
        ],
        "explanations": [
            "Shifting [3, 4, 5, 1, 2] right by 2 positions moves [1, 2] to the front, yielding [1, 2, 3, 4, 5].",
            "The array [1, 3, 5] is already sorted in ascending order, requiring 0 shifts.",
            "Every cyclic shift of [2, 1, 4] is unsorted ([2, 1, 4], [4, 2, 1], [1, 4, 2]), so return -1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumRightShifts",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        drop_idx = -1
        for i in range(n - 1):
            if nums[i] > nums[i + 1]:
                if drop_idx != -1:
                    return -1
                drop_idx = i
        if drop_idx == -1:
            return 0
        if nums[n - 1] < nums[0]:
            return n - 1 - drop_idx
        return -1""",
        "java": """        int n = nums.length;
        int dropIdx = -1;
        for (int i = 0; i < n - 1; i++) {
            if (nums[i] > nums[i + 1]) {
                if (dropIdx != -1) {
                    return -1;
                }
                dropIdx = i;
            }
        }
        if (dropIdx == -1) {
            return 0;
        }
        return nums[n - 1] < nums[0] ? (n - 1 - dropIdx) : -1;""",
        "brute": """        n = len(nums)
        s = sorted(nums)
        p = nums.index(s[0])
        if nums[p:] + nums[:p] == s:
            return (n - p) % n
        return -1""",
        "visible": [
            {"nums": [3, 4, 5, 1, 2]},
            {"nums": [1, 3, 5]},
            {"nums": [2, 1, 4]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [5, 1, 2, 3, 4]},
            {"nums": [2, 3, 4, 5, 1]},
            {"nums": [3, 1, 2, 5, 4]},
            {"nums": [-2, -1, 0, -10, -5]},
            {"nums": _rand_rot_inc(5101, 1500, -100000, 100000, shift=873)},
            {"nums": _rand_distinct_ints(5102, 1500, -100000, 100000)},
        ],
    },
    {
        "slug": "52-search-in-rotated-sorted-strings",
        "title": "Search in Rotated Sorted Strings",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Meta", "Apple"],
        "desc": (
            "You are given an array `words` of **distinct** lowercase strings that was initially sorted in strictly "
            "ascending lexicographical order and then cyclically rotated by some unknown number of positions, along "
            "with a string `target`.\n\n"
            "Return the index of `target` in `words`, or `-1` if `target` is not present. "
            "Your solution must run in `O(L log n)` time, where `L` is the maximum string length."
        ),
        "cons": [
            "1 <= words.length <= 10^4",
            "1 <= words[i].length, target.length <= 50",
            "All strings consist of lowercase English letters.",
            "All strings in words are distinct and formed by cyclically rotating a lexicographically sorted array.",
        ],
        "hints": [
            "At each binary search step, at least one of the two halves `[lo..mid]` or `[mid..hi]` is sorted in standard lexicographical order.",
            "Use lexicographical comparisons (`<=` in Python, `compareTo` in Java) to decide whether `target` lies inside the sorted half and discard the other half.",
        ],
        "explanations": [
            "\"apple\" is located at index 3 (the rotation pivot).",
            "\"fox\" is located at index 1 in the left sorted segment.",
            "\"charlie\" is not in words, so return -1.",
        ],
        "time": "O(L log n)",
        "space": "O(1)",
        "method": "searchRotatedStrings",
        "params": [("words", "String[]"), ("target", "String")],
        "ret": "int",
        "py": """        lo, hi = 0, len(words) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if words[mid] == target:
                return mid
            if words[lo] <= words[mid]:
                if words[lo] <= target < words[mid]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            else:
                if words[mid] < target <= words[hi]:
                    lo = mid + 1
                else:
                    hi = mid - 1
        return -1""",
        "java": """        int lo = 0, hi = words.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;
            int cmp = words[mid].compareTo(target);
            if (cmp == 0) {
                return mid;
            }
            if (words[lo].compareTo(words[mid]) <= 0) {
                if (words[lo].compareTo(target) <= 0 && target.compareTo(words[mid]) < 0) {
                    hi = mid - 1;
                } else {
                    lo = mid + 1;
                }
            } else {
                if (words[mid].compareTo(target) < 0 && target.compareTo(words[hi]) <= 0) {
                    lo = mid + 1;
                } else {
                    hi = mid - 1;
                }
            }
        }
        return -1;""",
        "brute": """        for i, w in enumerate(words):
            if w == target:
                return i
        return -1""",
        "visible": [
            {"words": ["grape", "mango", "peach", "apple", "banana", "cherry"], "target": "apple"},
            {"words": ["dog", "fox", "ant", "bat", "cat"], "target": "fox"},
            {"words": ["delta", "echo", "alpha", "beta"], "target": "charlie"},
        ],
        "hidden": [
            {"words": ["solo"], "target": "solo"},
            {"words": ["solo"], "target": "other"},
            {"words": ["b", "a"], "target": "a"},
            {"words": ["b", "a"], "target": "b"},
            {"words": ["a", "aa", "aaa", "ab", "b"], "target": "aa"},
            {"words": ["zebra", "a", "aa", "ab", "ba"], "target": "zebra"},
            {"words": ["cat", "dog", "ant", "bat"], "target": "dog"},
            {"words": _rand_rot_strings(5201, 600, 3, 10, shift=217), "target": _rand_rot_strings(5201, 600, 3, 10, shift=217)[412]},
            {"words": _rand_rot_strings(5202, 1000, 4, 12, shift=733), "target": "zzzzzzzzzzzzz"},
        ],
    },
    {
        "slug": "53-find-minimum-in-rotated-descending-array",
        "title": "Find Minimum in Rotated Descending Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Microsoft", "Bloomberg", "Oracle"],
        "desc": (
            "You are given an integer array `nums` of **distinct** values that was initially sorted in strictly "
            "**descending** order and then cyclically rotated by some unknown number of positions.\n\n"
            "Return the **minimum** element in `nums` in `O(log n)` time and `O(1)` extra space."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "nums is a cyclic rotation of a strictly descending array.",
        ],
        "hints": [
            "Every element from index `0` up to the minimum element is `<= nums[0]`, whereas every element wrapped after the minimum is strictly greater than `nums[0]`.",
            "Binary search for the last index `i` satisfying `nums[i] <= nums[0]` (using upper midpoint `(lo + hi + 1) // 2`); that index always holds the minimum, even when the array is unrotated.",
        ],
        "explanations": [
            "The descending segments are [5, 3, 1] and [9, 7]; the minimum element is 1 at index 2.",
            "The array is unrotated descending, so the minimum element is the last element, 2.",
            "The minimum element -4 sits at index 0 before the jump to 12.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findMinRotatedDescending",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, len(nums) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if nums[mid] <= nums[0]:
                lo = mid
            else:
                hi = mid - 1
        return nums[lo]""",
        "java": """        int lo = 0, hi = nums.length - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            if (nums[mid] <= nums[0]) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return nums[lo];""",
        "brute": """        return min(nums)""",
        "visible": [
            {"nums": [5, 3, 1, 9, 7]},
            {"nums": [10, 8, 6, 4, 2]},
            {"nums": [-4, 12, 8, 3, 0]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [5, 1]},
            {"nums": [1, 5]},
            {"nums": [3, 2, 1, 10, 9, 8, 7, 6, 5, 4]},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2, 1, 10]},
            {"nums": [-1000000000, 1000000000, 0]},
            {"nums": [-1, -5, -10, -20, 5, 2]},
            {"nums": _rand_rot_desc(5301, 1500, -100000, 100000, shift=611)},
            {"nums": _rand_rot_desc(5302, 2500, -1000000000, 1000000000, shift=0)},
        ],
    },
    {
        "slug": "54-find-missing-in-rotated-consecutive-array",
        "title": "Find Missing Number in Rotated Consecutive Array",
        "difficulty": "Medium",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": (
            "Consider a strictly increasing sequence of `n + 1` consecutive integers `start, start + 1, ..., start + n`. "
            "Exactly one **interior** element `missing` (`start < missing < start + n`) is removed, leaving `n` integers "
            "(`n >= 2`), which are then cyclically rotated by some unknown number of positions to form `nums`.\n\n"
            "Return the missing integer in `O(log n)` time and `O(1)` extra space."
        ),
        "cons": [
            "2 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "nums is formed by removing one strictly interior integer from n + 1 consecutive integers and cyclically rotating the result.",
        ],
        "hints": [
            "Locate the rotation pivot `p` (index of the minimum element `start`) in `O(log n)` time.",
            "In the virtual unrotated array `val(i) = nums[(p + i) % n]`, every index before the gap satisfies `val(i) == start + i`, while every index at or after the gap satisfies `val(i) == start + i + 1`. Binary search for the first mismatch `i` and return `start + i`.",
        ],
        "explanations": [
            "Unrotating [4, 5, 1, 2] gives [1, 2, 4, 5], which is missing 3 from 1..5.",
            "Unrotating gives [10, 11, 12, 14, 15, 16], which is missing 13.",
            "Unrotating gives [-5, -4, -2, -1, 0], which is missing -3.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "findMissingInRotated",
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
        p = lo
        start = nums[p]

        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[(p + mid) % n] == start + mid:
                lo = mid + 1
            else:
                hi = mid
        return start + lo""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;
        int start = nums[p];

        lo = 0;
        hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[(p + mid) % n] - start == mid) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return start + lo;""",
        "brute": """        mn, mx = min(nums), max(nums)
        return (mn + mx) * (len(nums) + 1) // 2 - sum(nums)""",
        "visible": [
            {"nums": [4, 5, 1, 2]},
            {"nums": [14, 15, 16, 10, 11, 12]},
            {"nums": [-2, -1, 0, -5, -4]},
        ],
        "hidden": [
            {"nums": [10, 12]},
            {"nums": [12, 10]},
            {"nums": [1, 3, 4, 5, 6]},
            {"nums": [1, 2, 3, 4, 6]},
            {"nums": [1000000000, 999999997, 999999998]},
            {"nums": [-999999998, -999999997, -1000000000]},
            {"nums": [7, 8, 9, 10, 2, 3, 4, 5]},
            {"nums": _rand_rot_missing(5401, 1500, -500, 777, 1123)},
            {"nums": _rand_rot_missing(5402, 2500, 500000000, 1, 2499)},
        ],
    },
    {
        "slug": "55-kth-largest-in-rotated-sorted-array",
        "title": "Kth Largest Element in Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given a strictly increasing integer array `nums` that has been cyclically rotated by some unknown "
            "number of positions, and a 1-indexed integer `k` (`1 <= k <= nums.length`).\n\n"
            "Return the `k`-th **largest** element in `nums` in `O(log n)` time and `O(1)` extra space."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "-10^9 <= nums[i] <= 10^9",
            "nums is a cyclic rotation of a strictly increasing array.",
        ],
        "hints": [
            "Find the rotation pivot `p` (the index of the minimum element) in `O(log n)` time using binary search.",
            "In sorted ascending order, the `k`-th largest element sits at index `n - k`, which maps to `nums[(p + n - k) % n]`.",
        ],
        "explanations": [
            "The elements in descending order are [6, 5, 4, 3, 2, 1], so the 2nd largest element is 5.",
            "The 4th largest of 4 elements is the minimum element, 5.",
            "The 1st largest (maximum) element in [7, 9, -3, 0, 2] is 9.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "kthLargestInRotated",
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
        return nums[(lo + n - k) % n]""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return nums[(lo + n - k) % n];""",
        "brute": """        return sorted(nums, reverse=True)[k - 1]""",
        "visible": [
            {"nums": [4, 5, 6, 1, 2, 3], "k": 2},
            {"nums": [10, 20, 30, 5], "k": 4},
            {"nums": [7, 9, -3, 0, 2], "k": 1},
        ],
        "hidden": [
            {"nums": [42], "k": 1},
            {"nums": [5, 2], "k": 1},
            {"nums": [5, 2], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [-10, -5, -1, -100, -50], "k": 4},
            {"nums": [1000000000, -1000000000, 0], "k": 2},
            {"nums": [8, 9, 10, 1, 2, 3, 4, 5, 6, 7], "k": 10},
            {"nums": _rand_rot_inc(5501, 1500, -100000, 100000, shift=999), "k": 432},
            {"nums": _rand_rot_inc(5502, 2500, -1000000000, 1000000000, shift=123), "k": 2499},
        ],
    },
    {
        "slug": "56-median-of-rotated-sorted-array",
        "title": "Median of Rotated Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Rotated Array",
        "companies": ["Google", "Amazon", "Goldman Sachs", "Bloomberg"],
        "desc": (
            "You are given a strictly increasing integer array `nums` that has been cyclically rotated by some unknown "
            "number of positions.\n\n"
            "Return the exact **median** of `nums` as a floating-point value (`double`) in `O(log n)` time and `O(1)` "
            "extra space. If `n` is odd, the median is the middle element of the sorted order; if `n` is even, it is "
            "the average of the two middle elements."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "nums is a cyclic rotation of a strictly increasing array.",
        ],
        "hints": [
            "Find the rotation pivot `p` (index of the minimum element) in `O(log n)` time.",
            "Directly index the middle element(s) in the virtual sorted order: `(p + n // 2) % n` for odd `n`, or the average of `(p + n // 2 - 1) % n` and `(p + n // 2) % n` for even `n`.",
        ],
        "explanations": [
            "Sorted order is [1, 2, 3, 4, 5, 6]; the average of the two middle elements 3 and 4 is 3.5.",
            "Sorted order is [1, 5, 10, 20, 30]; the middle element is 10.0.",
            "Sorted order is [-2, 0, 3, 8]; the average of 0 and 3 is 1.5.",
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "compare": "float",
        "method": "medianOfRotated",
        "params": [("nums", "int[]")],
        "ret": "double",
        "py": """        n = len(nums)
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        p = lo
        if n % 2 == 1:
            return float(nums[(p + n // 2) % n])
        a = nums[(p + n // 2 - 1) % n]
        b = nums[(p + n // 2) % n]
        return (a + b) / 2.0""",
        "java": """        int n = nums.length;
        int lo = 0, hi = n - 1;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (nums[mid] > nums[hi]) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int p = lo;
        if (n % 2 == 1) {
            return (double) nums[(p + n / 2) % n];
        }
        long a = nums[(p + n / 2 - 1) % n];
        long b = nums[(p + n / 2) % n];
        return (a + b) / 2.0;""",
        "brute": """        s = sorted(nums)
        n = len(s)
        return float(s[n // 2]) if n % 2 == 1 else (s[n // 2 - 1] + s[n // 2]) / 2.0""",
        "visible": [
            {"nums": [4, 5, 6, 1, 2, 3]},
            {"nums": [10, 20, 30, 1, 5]},
            {"nums": [8, -2, 0, 3]},
        ],
        "hidden": [
            {"nums": [7]},
            {"nums": [10, 3]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [1000000000, 999999999]},
            {"nums": [-999999999, -1000000000]},
            {"nums": [0, 1, 2, -3, -2, -1]},
            {"nums": [50, -10, -5, 0, 10]},
            {"nums": _rand_rot_inc(5601, 1500, -100000, 100000, shift=701)},
            {"nums": _rand_rot_inc(5602, 2501, -1000000000, 1000000000, shift=1402)},
        ],
    },
    # ==================================================================
    # 57-72: Search on Answer Space
    # ==================================================================
    {
        "slug": "57-minimum-number-of-days-to-make-m-bouquets",
        "title": "Minimum Number of Days to Make m Bouquets",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "You are given an integer array `bloomDay` and two integers `m` and `k`. "
            "You want to make `m` bouquets, and each bouquet requires `k` **adjacent** flowers from the garden.\n\n"
            "The garden consists of `n` flowers, where the `i`-th flower blooms on day `bloomDay[i]` and can be used "
            "in at most one bouquet.\n\n"
            "Return the **minimum number of days** you must wait to be able to make `m` bouquets from the garden. "
            "If it is impossible to make `m` bouquets, return `-1`."
        ),
        "cons": [
            "1 <= bloomDay.length <= 10^5",
            "1 <= bloomDay[i] <= 10^9",
            "1 <= m <= 10^6",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "First check if `m * k > bloomDay.length` (using 64-bit arithmetic to avoid overflow); if so, return `-1` immediately.",
            "Feasibility is monotonic in the number of days `d`: binary search `d` over `[min(bloomDay), max(bloomDay)]`, greedily counting adjacent runs of bloomed flowers (`bloomDay[i] <= d`) of length `k`.",
        ],
        "explanations": [
            "By day 3, flowers at indices 0, 2, and 4 have bloomed, forming 3 bouquets of size 1.",
            "Making 3 bouquets of 2 flowers requires 6 flowers, but the garden only has 5, so return -1.",
            "On day 12, flowers [0, 1, 2] and [4, 5, 6] form 2 bouquets of 3 adjacent flowers.",
        ],
        "time": "O(n log D)",
        "space": "O(1)",
        "method": "minDays",
        "params": [("bloomDay", "int[]"), ("m", "int"), ("k", "int")],
        "ret": "int",
        "py": """        if m * k > len(bloomDay):
            return -1
        lo, hi = min(bloomDay), max(bloomDay)
        while lo < hi:
            mid = (lo + hi) // 2
            bouquets = 0
            consec = 0
            for d in bloomDay:
                if d <= mid:
                    consec += 1
                    if consec == k:
                        bouquets += 1
                        consec = 0
                else:
                    consec = 0
            if bouquets >= m:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        if ((long) m * k > bloomDay.length) {
            return -1;
        }
        int lo = Integer.MAX_VALUE, hi = 0;
        for (int d : bloomDay) {
            if (d < lo) lo = d;
            if (d > hi) hi = d;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int bouquets = 0, consec = 0;
            for (int d : bloomDay) {
                if (d <= mid) {
                    consec++;
                    if (consec == k) {
                        bouquets++;
                        consec = 0;
                    }
                } else {
                    consec = 0;
                }
            }
            if (bouquets >= m) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        n = len(bloomDay)
        if m * k > n:
            return -1
        parent = list(range(n))
        size = [0] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        bouquets = 0
        for d, idx in sorted((d, i) for i, d in enumerate(bloomDay)):
            size[idx] = 1
            bouquets += 1 // k
            for nb in (idx - 1, idx + 1):
                if 0 <= nb < n and size[nb] > 0:
                    ra, rb = find(idx), find(nb)
                    if ra != rb:
                        bouquets -= size[ra] // k + size[rb] // k
                        parent[rb] = ra
                        size[ra] += size[rb]
                        bouquets += size[ra] // k
            if bouquets >= m:
                return d
        return -1""",
        "visible": [
            {"bloomDay": [1, 10, 3, 10, 2], "m": 3, "k": 1},
            {"bloomDay": [1, 10, 3, 10, 2], "m": 3, "k": 2},
            {"bloomDay": [7, 7, 7, 7, 12, 7, 7], "m": 2, "k": 3},
        ],
        "hidden": [
            {"bloomDay": [1000000000, 1000000000], "m": 1, "k": 1},
            {"bloomDay": [1, 10, 2, 9, 3, 8, 4, 7, 5, 6], "m": 4, "k": 2},
            {"bloomDay": [5], "m": 1, "k": 1},
            {"bloomDay": [5, 4, 3, 2, 1], "m": 1, "k": 5},
            {"bloomDay": [1, 2, 3, 4], "m": 1000000, "k": 100000},
            {"bloomDay": [10, 1, 10, 1, 10, 1], "m": 2, "k": 2},
            {"bloomDay": [3, 3, 3, 3, 3, 3], "m": 3, "k": 2},
            {"bloomDay": _rand_ints(5701, 1000, 1, 100000), "m": 120, "k": 5},
            {"bloomDay": _rand_ints(5702, 2000, 1, 1000000000), "m": 150, "k": 9},
        ],
    },
    {
        "slug": "58-find-the-smallest-divisor-given-a-threshold",
        "title": "Find the Smallest Divisor Given a Threshold",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "You are given an array of positive integers `nums` and an integer `threshold`.\n\n"
            "Choose a positive integer divisor `d`, divide every element in `nums` by `d`, and sum the results where "
            "each division is rounded **up** to the nearest integer (`ceil(nums[i] / d)`).\n\n"
            "Return the **smallest** positive integer divisor `d` such that the resulting sum is less than or equal "
            "to `threshold`."
        ),
        "cons": [
            "1 <= nums.length <= 5 * 10^4",
            "1 <= nums[i] <= 10^6",
            "nums.length <= threshold <= 10^6",
        ],
        "hints": [
            "As the divisor `d` increases, `sum(ceil(nums[i] / d))` is monotonically non-increasing.",
            "Binary search `d` over `[1, max(nums)]`, computing `ceil(x / d)` cleanly with integer arithmetic as `(x + d - 1) // d`.",
        ],
        "explanations": [
            "With d = 5, ceil sums are 1 + 1 + 1 + 2 = 5 <= 6, whereas d = 4 gives 1 + 1 + 2 + 3 = 7 > 6.",
            "Since threshold equals nums.length = 5, every quotient must be 1, requiring d = max(nums) = 44.",
            "Even with d = 1, the sum 21212 + 10101 + 12121 = 43434 is well within threshold 1000000.",
        ],
        "time": "O(n log M)",
        "space": "O(1)",
        "method": "smallestDivisor",
        "params": [("nums", "int[]"), ("threshold", "int")],
        "ret": "int",
        "py": """        lo, hi = 1, max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            total = 0
            for x in nums:
                total += (x + mid - 1) // mid
            if total <= threshold:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int lo = 1, hi = 0;
        for (int x : nums) {
            if (x > hi) hi = x;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long total = 0L;
            for (int x : nums) {
                total += (x + mid - 1) / mid;
            }
            if (total <= threshold) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "visible": [
            {"nums": [1, 2, 5, 9], "threshold": 6},
            {"nums": [44, 22, 33, 11, 1], "threshold": 5},
            {"nums": [21212, 10101, 12121], "threshold": 1000000},
        ],
        "hidden": [
            {"nums": [1], "threshold": 1},
            {"nums": [1000000], "threshold": 1},
            {"nums": [1000000], "threshold": 2},
            {"nums": [1000000], "threshold": 1000000},
            {"nums": [2, 3, 5, 7, 11], "threshold": 11},
            {"nums": [19, 19, 19, 19], "threshold": 12},
            {"nums": [10, 20, 30, 40, 50], "threshold": 15},
            {"nums": _rand_ints(5801, 1000, 1, 50000), "threshold": 2500},
            {"nums": _rand_ints(5802, 2500, 1, 1000000), "threshold": 50000},
        ],
    },
    {
        "slug": "59-magnetic-force-between-two-balls",
        "title": "Magnetic Force Between Two Balls",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given `n` empty baskets placed at distinct integer positions given by `position`, and `m` balls "
            "to distribute into distinct baskets.\n\n"
            "The magnetic force between two balls placed at positions `x` and `y` is `|x - y|`. "
            "Return the **maximum possible minimum magnetic force** between any two balls after placing all `m` balls."
        ),
        "cons": [
            "2 <= position.length <= 10^5",
            "1 <= position[i] <= 10^9",
            "All elements in position are distinct.",
            "2 <= m <= position.length",
        ],
        "hints": [
            "Sort `position` first. If a minimum spacing `d` is achievable, every smaller spacing is also achievable.",
            "Binary search `d` over `[1, (pos[n - 1] - pos[0]) // (m - 1)]` and greedily place each next ball at the earliest basket at least `d` units beyond the previous ball.",
        ],
        "explanations": [
            "Placing the 3 balls at positions 1, 4, and 7 gives pairwise minimum distance 3.",
            "Placing the 2 balls at the extreme positions 1 and 1000000000 achieves distance 999999999.",
            "Placing 3 balls at 1, 6, and 15 gives distances 5 and 9, for a maximum possible minimum distance of 5.",
        ],
        "time": "O(n log n + n log D)",
        "space": "O(n)",
        "method": "maxDistance",
        "params": [("position", "int[]"), ("m", "int")],
        "ret": "int",
        "py": """        pos = sorted(position)
        lo, hi = 1, (pos[-1] - pos[0]) // (m - 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            placed = 1
            last = pos[0]
            for x in pos[1:]:
                if x - last >= mid:
                    placed += 1
                    last = x
                    if placed == m:
                        break
            if placed >= m:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int[] pos = position.clone();
        Arrays.sort(pos);
        int lo = 1, hi = (pos[pos.length - 1] - pos[0]) / (m - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int placed = 1, last = pos[0];
            for (int i = 1; i < pos.length; i++) {
                if (pos[i] - last >= mid) {
                    placed++;
                    last = pos[i];
                    if (placed == m) {
                        break;
                    }
                }
            }
            if (placed >= m) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "visible": [
            {"position": [1, 2, 3, 4, 7], "m": 3},
            {"position": [5, 4, 3, 2, 1, 1000000000], "m": 2},
            {"position": [1, 3, 6, 10, 15], "m": 3},
        ],
        "hidden": [
            {"position": [1, 2], "m": 2},
            {"position": [10, 20, 30, 40], "m": 4},
            {"position": [100, 1, 50, 25, 75], "m": 3},
            {"position": [1, 2, 3, 4, 5, 6, 7, 8], "m": 5},
            {"position": [1000000000, 500000000, 1], "m": 3},
            {"position": [2, 12, 13, 14, 15, 25], "m": 3},
            {"position": [7, 1, 19, 13, 25, 31], "m": 4},
            {"position": _rand_distinct_ints(5901, 1000, 1, 100000), "m": 50},
            {"position": _rand_distinct_ints(5902, 2000, 1, 1000000000), "m": 200},
        ],
    },
    {
        "slug": "60-minimized-maximum-of-products-distributed-to-any-store",
        "title": "Minimized Maximum of Products Distributed to Any Store",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Amazon", "Google", "Meta", "Apple"],
        "desc": (
            "You are given an integer `n` representing the number of specialty retail stores, and an integer array "
            "`quantities` where `quantities[i]` is the number of units of the `i`-th product type.\n\n"
            "You must distribute **all** products to the `n` stores such that each store receives **at most one** "
            "product type (a store may receive `0` products). Let `x` be the maximum number of products given to any store.\n\n"
            "Return the **minimum possible** value of `x`."
        ),
        "cons": [
            "1 <= quantities.length <= n <= 10^5",
            "1 <= quantities[i] <= 10^5",
        ],
        "hints": [
            "If every store can hold at most `x` units of a single product type, product `i` requires at least `ceil(quantities[i] / x)` stores.",
            "Binary search `x` over `[1, max(quantities)]` for the smallest `x` whose required store count is `<= n`.",
        ],
        "explanations": [
            "With max 3 per store, type 0 needs ceil(11/3) = 4 stores and type 1 needs ceil(6/3) = 2 stores (total 6).",
            "With max 5 per store, the three product types need 3 + 2 + 2 = 7 stores.",
            "Only 1 store is available, so it must receive all 100000 units.",
        ],
        "time": "O(m log Q)",
        "space": "O(1)",
        "method": "minimizedMaximum",
        "params": [("n", "int"), ("quantities", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 1, max(quantities)
        while lo < hi:
            mid = (lo + hi) // 2
            stores = 0
            for q in quantities:
                stores += (q + mid - 1) // mid
            if stores <= n:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int lo = 1, hi = 0;
        for (int q : quantities) {
            if (q > hi) hi = q;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long stores = 0L;
            for (int q : quantities) {
                stores += (q + mid - 1) / mid;
            }
            if (stores <= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "visible": [
            {"n": 6, "quantities": [11, 6]},
            {"n": 7, "quantities": [15, 10, 10]},
            {"n": 1, "quantities": [100000]},
        ],
        "hidden": [
            {"n": 5, "quantities": [1, 1, 1, 1, 1]},
            {"n": 100000, "quantities": [100000]},
            {"n": 3, "quantities": [10, 20, 30]},
            {"n": 10, "quantities": [5, 7]},
            {"n": 20, "quantities": [100, 100, 100]},
            {"n": 8, "quantities": [25, 1, 1, 1]},
            {"n": 100, "quantities": [50, 60, 70, 80, 90]},
            {"n": 3000, "quantities": _rand_ints(6001, 1000, 1, 50000)},
            {"n": 100000, "quantities": _rand_ints(6002, 2000, 1, 100000)},
        ],
    },
    {
        "slug": "61-minimum-time-to-complete-trips",
        "title": "Minimum Time to Complete Trips",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Uber", "Microsoft"],
        "desc": (
            "You are given an integer array `time` where `time[i]` denotes the time taken by the `i`-th bus to "
            "complete **one trip**, and an integer `totalTrips`.\n\n"
            "Each bus can make multiple trips successively and all buses operate independently in parallel. "
            "Return the **minimum time** required for all buses to complete **at least** `totalTrips` trips in total."
        ),
        "cons": [
            "1 <= time.length <= 10^5",
            "1 <= time[i], totalTrips <= 10^7",
        ],
        "hints": [
            "In `t` units of time, the buses complete `sum(t // time[i])` trips, which is monotonically non-decreasing in `t`.",
            "Set the binary search upper bound tightly to `min(time) * totalTrips` (using 64-bit `long`) and exit the inner sum early once `trips >= totalTrips`.",
        ],
        "explanations": [
            "At t = 3, the three buses complete 3 + 1 + 1 = 5 trips; at t = 2 they only complete 2 + 1 + 0 = 3 trips.",
            "A single bus with trip time 2 needs 2 units of time to finish 1 trip.",
            "At t = 25, trips = 5 + 2 + 2 = 9, whereas t = 24 only yields 4 + 2 + 2 = 8.",
        ],
        "time": "O(n log(minTime * totalTrips))",
        "space": "O(1)",
        "method": "minimumTime",
        "params": [("time", "int[]"), ("totalTrips", "int")],
        "ret": "long",
        "py": """        lo, hi = 1, min(time) * totalTrips
        while lo < hi:
            mid = (lo + hi) // 2
            trips = 0
            for t in time:
                trips += mid // t
                if trips >= totalTrips:
                    break
            if trips >= totalTrips:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        long minT = Long.MAX_VALUE;
        for (int t : time) {
            if (t < minT) minT = t;
        }
        long lo = 1L, hi = minT * totalTrips;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long trips = 0L;
            for (int t : time) {
                trips += mid / t;
                if (trips >= totalTrips) {
                    break;
                }
            }
            if (trips >= totalTrips) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "visible": [
            {"time": [1, 2, 3], "totalTrips": 5},
            {"time": [2], "totalTrips": 1},
            {"time": [5, 10, 10], "totalTrips": 9},
        ],
        "hidden": [
            {"time": [1], "totalTrips": 1},
            {"time": [10000000], "totalTrips": 10000000},
            {"time": [10000000, 1], "totalTrips": 10000000},
            {"time": [3, 3, 3], "totalTrips": 10},
            {"time": [2, 5, 7, 11], "totalTrips": 100},
            {"time": [1, 1, 1, 1, 1], "totalTrips": 1},
            {"time": [9, 3, 10, 5], "totalTrips": 2},
            {"time": _rand_ints(6101, 1000, 1, 10000), "totalTrips": 100000},
            {"time": _rand_ints(6102, 2000, 1, 10000000), "totalTrips": 10000000},
        ],
    },
    {
        "slug": "62-minimum-speed-to-arrive-on-time",
        "title": "Minimum Speed to Arrive on Time",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given a floating-point number `hour` representing the time available to reach the office, and an "
            "integer array `dist` where `dist[i]` is the distance (in kilometers) of the `i`-th train ride.\n\n"
            "You must take all `n` trains in sequential order, and every train departs only at an **integer hour** "
            "(so each train `i < n - 1` takes `ceil(dist[i] / speed)` hours, while the final train takes exact time "
            "`dist[n - 1] / speed` hours). All trains travel at the same positive integer speed.\n\n"
            "Return the **minimum positive integer speed** (at most `10^7`) required to arrive on or before `hour`, "
            "or `-1` if it is impossible."
        ),
        "cons": [
            "1 <= dist.length <= 10^5",
            "1 <= dist[i] <= 10^5",
            "1 <= hour <= 10^9",
            "hour has at most two digits after the decimal point.",
        ],
        "hints": [
            "Each of the first `n - 1` trains consumes at least 1 integer hour and the last train takes strictly positive time, so if `hour <= n - 1` arrival is impossible.",
            "Avoid floating-point rounding bugs by converting `hour` to integer hundredths `hour100 = round(hour * 100)` and testing the final leg with exact integer multiplication: `dist[n - 1] * 100 <= (hour100 - fullHours * 100) * speed`.",
        ],
        "explanations": [
            "At speed 1, total time is 1 + 3 + 2 = 6.0 hours, which is on time.",
            "At speed 3, total time is ceil(1/3) + ceil(3/3) + 2/3 = 2.667 <= 2.7, whereas speed 2 takes 4.0 > 2.7.",
            "The first two trains alone require at least 2 full hours before the third train even starts, so 1.9 is impossible.",
        ],
        "time": "O(n log S)",
        "space": "O(1)",
        "method": "minSpeedOnTime",
        "params": [("dist", "int[]"), ("hour", "double")],
        "ret": "int",
        "py": """        n = len(dist)
        hour100 = round(hour * 100)
        if hour100 <= (n - 1) * 100:
            return -1

        def can(speed: int) -> bool:
            full_hours = 0
            for i in range(n - 1):
                full_hours += (dist[i] + speed - 1) // speed
            rem100 = hour100 - full_hours * 100
            if rem100 <= 0:
                return False
            return dist[-1] * 100 <= rem100 * speed

        lo, hi = 1, 10_000_000
        if not can(hi):
            return -1
        while lo < hi:
            mid = (lo + hi) // 2
            if can(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int n = dist.length;
        long hour100 = Math.round(hour * 100.0);
        if (hour100 <= (long) (n - 1) * 100L) {
            return -1;
        }
        int lo = 1, hi = 10_000_000;
        if (!can(dist, hour100, hi)) {
            return -1;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (can(dist, hour100, mid)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "java_helpers": """
    private boolean can(int[] dist, long hour100, int speed) {
        int n = dist.length;
        long fullHours = 0L;
        for (int i = 0; i < n - 1; i++) {
            fullHours += (dist[i] + speed - 1) / speed;
        }
        long rem100 = hour100 - fullHours * 100L;
        if (rem100 <= 0L) {
            return false;
        }
        if (rem100 >= 10_000_000L) {
            return true;
        }
        return (long) dist[n - 1] * 100L <= rem100 * speed;
    }""",
        "brute": """        from fractions import Fraction
        n = len(dist)
        lim = Fraction(round(hour * 100), 100)
        if lim <= n - 1:
            return -1
        def ok(s):
            t = sum((dist[i] + s - 1) // s for i in range(n - 1)) + Fraction(dist[-1], s)
            return t <= lim
        lo, hi = 1, 10_000_000
        if not ok(hi):
            return -1
        while lo < hi:
            mid = (lo + hi) // 2
            if ok(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "visible": [
            {"dist": [1, 3, 2], "hour": 6.0},
            {"dist": [1, 3, 2], "hour": 2.7},
            {"dist": [1, 3, 2], "hour": 1.9},
        ],
        "hidden": [
            {"dist": [1, 1, 100000], "hour": 2.01},
            {"dist": [1, 1, 100000], "hour": 2.0},
            {"dist": [100000], "hour": 1.0},
            {"dist": [5, 3, 4, 6, 2, 2, 7], "hour": 10.92},
            {"dist": [1, 1, 1], "hour": 2.01},
            {"dist": [100000, 100000], "hour": 1.01},
            {"dist": [1, 2, 3, 4, 5], "hour": 1000000000.0},
            {"dist": _rand_ints(6201, 1000, 1, 100000), "hour": 1500.55},
            {"dist": _rand_ints(6202, 2000, 1, 100000), "hour": 2000.01},
        ],
    },
    {
        "slug": "63-maximum-candies-allocated-to-k-children",
        "title": "Maximum Candies Allocated to K Children",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Meta", "Amazon", "Adobe"],
        "desc": (
            "You are given a 0-indexed integer array `candies`, where `candies[i]` is the size of the `i`-th pile of "
            "candies, and a 64-bit integer `k` representing the number of children.\n\n"
            "You may split each pile into any number of sub-piles, but you **cannot merge** two piles together. "
            "Every child must receive the **same** integer number of candies from at most one sub-pile.\n\n"
            "Return the **maximum** number of candies each child can get (or `0` if it is impossible to give each "
            "child at least 1 candy)."
        ),
        "cons": [
            "1 <= candies.length <= 10^5",
            "1 <= candies[i] <= 10^7",
            "1 <= k <= 10^12",
        ],
        "hints": [
            "If each child receives `x` candies, a pile of size `c` can serve `c // x` children.",
            "Binary search `x` over `[0, max(candies)]` (using 64-bit sums) for the largest `x` with `sum(c // x) >= k`.",
        ],
        "explanations": [
            "Splitting piles into sub-piles of 5 yields 1 + 1 + 1 = 3 sub-piles, so each of the 3 children gets 5 candies.",
            "There are only 7 candies in total for 11 children, so each child can get at most 0 candies.",
            "Each pile of 10 splits into two sub-piles of 5, giving 6 children 5 candies each.",
        ],
        "time": "O(n log M)",
        "space": "O(1)",
        "method": "maximumCandies",
        "params": [("candies", "int[]"), ("k", "long")],
        "ret": "int",
        "py": """        total = sum(candies)
        if total < k:
            return 0
        lo, hi = 1, min(max(candies), total // k)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            cnt = 0
            for c in candies:
                cnt += c // mid
                if cnt >= k:
                    break
            if cnt >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        long total = 0L;
        int maxC = 0;
        for (int c : candies) {
            total += c;
            if (c > maxC) maxC = c;
        }
        if (total < k) {
            return 0;
        }
        int lo = 1, hi = (int) Math.min(maxC, total / k);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long cnt = 0L;
            for (int c : candies) {
                cnt += c / mid;
                if (cnt >= k) {
                    break;
                }
            }
            if (cnt >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "visible": [
            {"candies": [5, 8, 6], "k": 3},
            {"candies": [2, 5], "k": 11},
            {"candies": [10, 10, 10], "k": 6},
        ],
        "hidden": [
            {"candies": [1], "k": 1},
            {"candies": [1], "k": 2},
            {"candies": [10000000], "k": 1},
            {"candies": [10000000, 10000000], "k": 1000000000000},
            {"candies": [4, 7, 5], "k": 4},
            {"candies": [9, 9, 9, 9], "k": 12},
            {"candies": [1, 2, 3, 4, 100], "k": 5},
            {"candies": _rand_ints(6301, 1000, 1, 100000), "k": 50000},
            {"candies": _rand_ints(6302, 2000, 1, 10000000), "k": 5000000},
        ],
    },
    {
        "slug": "64-cutting-ribbons-max-length",
        "title": "Cutting Ribbons",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Meta", "Google", "Amazon", "Salesforce"],
        "desc": (
            "You are given an integer array `ribbons`, where `ribbons[i]` is the length of the `i`-th ribbon, and an "
            "integer `k`.\n\n"
            "You may cut any ribbon into any number of integer-length segments (or discard excess length), and your "
            "goal is to obtain at least `k` ribbons all of the **same positive integer length**.\n\n"
            "Return the **maximum** possible integer length of each of the `k` ribbons, or `0` if you cannot obtain "
            "`k` ribbons of length at least `1`."
        ),
        "cons": [
            "1 <= ribbons.length <= 10^5",
            "1 <= ribbons[i] <= 10^5",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "For any candidate piece length `L >= 1`, the total number of pieces you can cut is `sum(r // L)`.",
            "Binary search `L` over `[0, max(ribbons)]` for the largest length yielding at least `k` pieces.",
        ],
        "explanations": [
            "Cutting each ribbon to length 5 produces 1 + 1 + 1 = 3 ribbons of length 5.",
            "Cutting to length 4 produces 1 + 1 + 2 = 4 ribbons, whereas length 5 only produces 3.",
            "Total ribbon length is 5 + 7 + 9 = 21 < 22, so it is impossible to obtain 22 ribbons of length >= 1.",
        ],
        "time": "O(n log M)",
        "space": "O(1)",
        "method": "maxLength",
        "params": [("ribbons", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        lo, hi = 0, max(ribbons)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            pieces = 0
            for r in ribbons:
                pieces += r // mid
                if pieces >= k:
                    break
            if pieces >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int lo = 0, hi = 0;
        for (int r : ribbons) {
            if (r > hi) hi = r;
        }
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            long pieces = 0L;
            for (int r : ribbons) {
                pieces += r / mid;
                if (pieces >= k) {
                    break;
                }
            }
            if (pieces >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "visible": [
            {"ribbons": [9, 7, 5], "k": 3},
            {"ribbons": [7, 5, 9], "k": 4},
            {"ribbons": [5, 7, 9], "k": 22},
        ],
        "hidden": [
            {"ribbons": [1], "k": 1},
            {"ribbons": [1], "k": 2},
            {"ribbons": [100000], "k": 1},
            {"ribbons": [100000], "k": 1000000000},
            {"ribbons": [10, 10, 10, 10], "k": 8},
            {"ribbons": [100, 1, 1, 1], "k": 4},
            {"ribbons": [15, 25, 35, 45], "k": 10},
            {"ribbons": _rand_ints(6401, 1000, 1, 50000), "k": 2500},
            {"ribbons": _rand_ints(6402, 2500, 1, 100000), "k": 100000},
        ],
    },
    {
        "slug": "65-minimize-the-maximum-difference-of-pairs",
        "title": "Minimize the Maximum Difference of Pairs",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Meta", "Amazon", "Netflix"],
        "desc": (
            "You are given a 0-indexed integer array `nums` and an integer `p`.\n\n"
            "Find `p` **disjoint** index pairs `(i_1, j_1), ..., (i_p, j_p)` (no index may appear in more than one "
            "pair) such that the **maximum** difference `|nums[i_k] - nums[j_k]|` across all `p` pairs is **minimized**.\n\n"
            "Return that minimized maximum difference. Note that if `p == 0`, the maximum of an empty set is `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
            "0 <= p <= nums.length / 2",
        ],
        "hints": [
            "After sorting `nums`, an optimal choice of pairs can always match adjacent elements.",
            "Binary search the maximum allowed difference `d` over `[0, nums[n - 1] - nums[0]]`: scan left to right and greedily pair `(i, i + 1)` whenever `nums[i + 1] - nums[i] <= d` (skipping ahead by 2), checking if at least `p` pairs are formed.",
        ],
        "explanations": [
            "Sorting gives [1, 1, 2, 3, 7, 10]; choosing pairs (1, 1) and (2, 3) achieves maximum difference max(0, 1) = 1.",
            "Choosing the two 2s gives 1 pair with difference 0.",
            "Sorting gives [1, 2, 2, 2, 3, 3, 4]; pairing (1, 2), (2, 2), and (3, 3) yields maximum difference 1.",
        ],
        "time": "O(n log n + n log D)",
        "space": "O(n)",
        "method": "minimizeMax",
        "params": [("nums", "int[]"), ("p", "int")],
        "ret": "int",
        "py": """        if p == 0:
            return 0
        arr = sorted(nums)
        n = len(arr)
        lo, hi = 0, arr[-1] - arr[0]
        while lo < hi:
            mid = (lo + hi) // 2
            pairs = 0
            i = 0
            while i + 1 < n:
                if arr[i + 1] - arr[i] <= mid:
                    pairs += 1
                    i += 2
                else:
                    i += 1
            if pairs >= p:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        if (p == 0) {
            return 0;
        }
        int[] arr = nums.clone();
        Arrays.sort(arr);
        int n = arr.length;
        int lo = 0, hi = arr[n - 1] - arr[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int pairs = 0;
            for (int i = 0; i + 1 < n; ) {
                if (arr[i + 1] - arr[i] <= mid) {
                    pairs++;
                    i += 2;
                } else {
                    i++;
                }
            }
            if (pairs >= p) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        if p == 0:
            return 0
        arr = sorted(nums)
        n = len(arr)
        parent = list(range(n))
        size = [1] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        edges = sorted((arr[i + 1] - arr[i], i) for i in range(n - 1))
        pairs = 0
        for d, i in edges:
            ra, rb = find(i), find(i + 1)
            if ra != rb:
                pairs -= size[ra] // 2 + size[rb] // 2
                parent[rb] = ra
                size[ra] += size[rb]
                pairs += size[ra] // 2
            if pairs >= p:
                return d
        return 0""",
        "visible": [
            {"nums": [10, 1, 2, 7, 1, 3], "p": 2},
            {"nums": [4, 2, 1, 2], "p": 1},
            {"nums": [3, 4, 2, 3, 2, 1, 2], "p": 3},
        ],
        "hidden": [
            {"nums": [5], "p": 0},
            {"nums": [1, 1000000000], "p": 1},
            {"nums": [7, 7, 7, 7], "p": 2},
            {"nums": [0, 1, 2, 3, 4, 5], "p": 0},
            {"nums": [1, 2, 10, 11, 20, 21], "p": 3},
            {"nums": [1, 5, 6, 10], "p": 2},
            {"nums": [0, 1000000000, 1, 999999999], "p": 2},
            {"nums": _rand_ints(6501, 1000, 0, 50000), "p": 300},
            {"nums": _rand_ints(6502, 2000, 0, 1000000000), "p": 999},
        ],
    },
    {
        "slug": "66-maximum-running-time-of-n-computers",
        "title": "Maximum Running Time of N Computers",
        "difficulty": "Hard",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Apple"],
        "desc": (
            "You have `n` computers and an integer array `batteries` where the `i`-th battery can power a computer for "
            "`batteries[i]` minutes.\n\n"
            "You want to run **all `n` computers simultaneously** for as many integer minutes as possible. Initially, "
            "you may insert at most one battery into each computer, and at any integer moment you may instantaneously "
            "swap any battery out for another battery (even partially used ones) with zero downtime. Batteries cannot "
            "be recharged.\n\n"
            "Return the **maximum** number of minutes all `n` computers can run simultaneously."
        ),
        "cons": [
            "1 <= n <= batteries.length <= 10^5",
            "1 <= batteries[i] <= 10^9",
        ],
        "hints": [
            "A single battery can contribute at most `T` minutes during a `T`-minute run, because it can only power one computer at a time.",
            "All `n` computers can run simultaneously for `T` minutes if and only if `sum(min(b, T) for b in batteries) >= n * T`. Binary search `T` over `[1, sum(batteries) // n]`.",
        ],
        "explanations": [
            "With 3 batteries of 3 minutes each across 2 computers, total energy is 9, allowing 4 simultaneous minutes.",
            "Each of the 2 computers uses two 1-minute batteries sequentially for 2 simultaneous minutes.",
            "Two 10-minute batteries power two computers continuously while 3 + 5 = 8 powers the third computer for 8 minutes.",
        ],
        "time": "O(m log(S / n))",
        "space": "O(1)",
        "method": "maxRunTime",
        "params": [("n", "int"), ("batteries", "int[]")],
        "ret": "long",
        "py": """        lo, hi = 1, sum(batteries) // n
        while lo < hi:
            mid = (lo + hi + 1) // 2
            power = 0
            need = n * mid
            for b in batteries:
                power += b if b < mid else mid
                if power >= need:
                    break
            if power >= need:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        long sum = 0L;
        for (int b : batteries) {
            sum += b;
        }
        long lo = 1L, hi = sum / n;
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            long power = 0L;
            long need = (long) n * mid;
            for (int b : batteries) {
                power += Math.min((long) b, mid);
                if (power >= need) {
                    break;
                }
            }
            if (power >= need) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "brute": """        arr = sorted(batteries)
        total = sum(arr)
        rem = n
        while arr[-1] > total // rem:
            total -= arr.pop()
            rem -= 1
        return total // rem""",
        "visible": [
            {"n": 2, "batteries": [3, 3, 3]},
            {"n": 2, "batteries": [1, 1, 1, 1]},
            {"n": 3, "batteries": [10, 10, 3, 5]},
        ],
        "hidden": [
            {"n": 1, "batteries": [5, 10, 15]},
            {"n": 3, "batteries": [100, 1, 1]},
            {"n": 2, "batteries": [1000000000, 1000000000, 1000000000]},
            {"n": 4, "batteries": [8, 1, 4, 8]},
            {"n": 3, "batteries": [10, 10, 10, 10, 10]},
            {"n": 5, "batteries": [1, 2, 3, 4, 5, 100]},
            {"n": 2, "batteries": [1000000000, 1]},
            {"n": 250, "batteries": _rand_ints(6601, 1000, 1, 100000)},
            {"n": 500, "batteries": _rand_ints(6602, 2000, 1, 1000000000)},
        ],
    },
    {
        "slug": "67-minimize-max-distance-to-gas-station",
        "title": "Minimize Max Distance to Gas Station",
        "difficulty": "Hard",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Uber", "Bloomberg"],
        "desc": (
            "You are given a strictly increasing integer array `stations` representing the positions of existing gas "
            "stations along a highway, and an integer `k`.\n\n"
            "You must add `k` new gas stations anywhere along the highway (new stations may be placed at non-integer "
            "real coordinates). Return the **smallest possible** value of the maximum distance between any two "
            "adjacent gas stations. Answers within `10^-5` of the exact value are accepted."
        ),
        "cons": [
            "2 <= stations.length <= 2000",
            "0 <= stations[i] <= 10^8",
            "stations is sorted in strictly increasing order.",
            "1 <= k <= 10^6",
        ],
        "hints": [
            "Binary search the maximum allowed gap `d` as a floating-point number over `[0, maxAdjacentGap]` for ~80-100 iterations.",
            "To make every sub-segment of an existing gap `g` have length `<= d`, you need `ceil(g / d) - 1` (or `floor(g / d)` for continuous search) new stations inside that gap; check whether the sum across all gaps is `<= k`.",
        ],
        "explanations": [
            "Adding one station at the midpoint of each of the 9 unit gaps reduces the maximum adjacent distance to 0.5.",
            "Splitting the largest gap [65, 84] (length 19) into two 9.5 segments leaves [84, 98] (length 14.0) as the maximum.",
            "Placing 3 evenly spaced stations inside [0, 10] creates 4 equal gaps of 2.5.",
        ],
        "time": "O(n log(D / eps))",
        "space": "O(1)",
        "compare": "float",
        "method": "minmaxGasDist",
        "params": [("stations", "int[]"), ("k", "int")],
        "ret": "double",
        "py": """        gaps = [stations[i + 1] - stations[i] for i in range(len(stations) - 1)]
        lo, hi = 0.0, float(max(gaps))
        for _ in range(100):
            mid = (lo + hi) * 0.5
            need = 0
            for g in gaps:
                if g / mid >= k + 1:
                    need = k + 1
                    break
                need += int(g / mid)
                if need > k:
                    break
            if need <= k:
                hi = mid
            else:
                lo = mid
        return hi""",
        "java": """        int n = stations.length;
        double lo = 0.0, hi = 0.0;
        for (int i = 0; i + 1 < n; i++) {
            double g = stations[i + 1] - stations[i];
            if (g > hi) hi = g;
        }
        for (int iter = 0; iter < 100; iter++) {
            double mid = (lo + hi) * 0.5;
            long need = 0L;
            for (int i = 0; i + 1 < n; i++) {
                double q = (stations[i + 1] - stations[i]) / mid;
                if (q >= (double) k + 1.0) {
                    need = (long) k + 1L;
                    break;
                }
                need += (long) Math.floor(q);
                if (need > k) {
                    break;
                }
            }
            if (need <= k) {
                hi = mid;
            } else {
                lo = mid;
            }
        }
        return hi;""",
        "brute": """        pq = [(-(stations[i + 1] - stations[i]), stations[i + 1] - stations[i], 1) for i in range(len(stations) - 1)]
        heapq.heapify(pq)
        for _ in range(k):
            _, gap, parts = heapq.heappop(pq)
            parts += 1
            heapq.heappush(pq, (-gap / parts, gap, parts))
        return -pq[0][0]""",
        "visible": [
            {"stations": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "k": 9},
            {"stations": [23, 24, 36, 39, 46, 56, 57, 65, 84, 98], "k": 1},
            {"stations": [0, 10], "k": 3},
        ],
        "hidden": [
            {"stations": [0, 100000000], "k": 1},
            {"stations": [0, 100000000], "k": 10000},
            {"stations": [1, 5, 10], "k": 2},
            {"stations": [0, 1, 2, 100], "k": 10},
            {"stations": [10, 19, 25, 27, 56, 63, 70, 87, 96, 97], "k": 3},
            {"stations": [0, 10, 20, 30], "k": 6},
            {"stations": [5, 100, 101, 200], "k": 5},
            {"stations": _rand_sorted_distinct(6701, 500, 0, 1000000), "k": 1000},
            {"stations": _rand_sorted_distinct(6702, 1200, 0, 100000000), "k": 15000},
        ],
    },
    {
        "slug": "68-maximum-tastiness-of-candy-basket",
        "title": "Maximum Tastiness of Candy Basket",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs"],
        "desc": (
            "You are given an integer array `price` where `price[i]` denotes the price of the `i`-th candy (duplicate "
            "prices are allowed) and a positive integer `k`.\n\n"
            "You want to form a basket of `k` **distinct** candies (distinct indices). The **tastiness** of a basket "
            "is the **minimum** absolute difference `|price[i] - price[j]|` between any two candies in the basket.\n\n"
            "Return the **maximum** tastiness of a candy basket."
        ),
        "cons": [
            "2 <= k <= price.length <= 10^5",
            "1 <= price[i] <= 10^9",
        ],
        "hints": [
            "Sort `price` ascending. Unlike distinct-position spacing, duplicate prices mean the answer can be `0`, so start `lo = 0`.",
            "Binary search tastiness `d` over `[0, (price[n - 1] - price[0]) // (k - 1)]`, greedily picking each next candy with `price[i] - last >= d`.",
        ],
        "explanations": [
            "Choosing candies priced 5, 13, and 21 achieves minimum pairwise difference 8.",
            "Choosing candies priced 1 and 3 gives tastiness |3 - 1| = 2.",
            "All candies share price 7, so any basket of 2 candies has tastiness 0.",
        ],
        "time": "O(n log n + n log D)",
        "space": "O(n)",
        "method": "maximumTastiness",
        "params": [("price", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        arr = sorted(price)
        lo, hi = 0, (arr[-1] - arr[0]) // (k - 1)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            cnt = 1
            last = arr[0]
            for x in arr[1:]:
                if x - last >= mid:
                    cnt += 1
                    last = x
                    if cnt == k:
                        break
            if cnt >= k:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int[] arr = price.clone();
        Arrays.sort(arr);
        int lo = 0, hi = (arr[arr.length - 1] - arr[0]) / (k - 1);
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int cnt = 1, last = arr[0];
            for (int i = 1; i < arr.length; i++) {
                if (arr[i] - last >= mid) {
                    cnt++;
                    last = arr[i];
                    if (cnt == k) {
                        break;
                    }
                }
            }
            if (cnt >= k) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "visible": [
            {"price": [13, 5, 1, 8, 21, 2], "k": 3},
            {"price": [1, 3, 1], "k": 2},
            {"price": [7, 7, 7, 7], "k": 2},
        ],
        "hidden": [
            {"price": [1, 1000000000], "k": 2},
            {"price": [5, 5, 5, 10], "k": 3},
            {"price": [1, 2, 3, 4, 5], "k": 5},
            {"price": [10, 20, 20, 30, 40], "k": 4},
            {"price": [100, 1, 50, 50, 99], "k": 3},
            {"price": [3, 3, 9, 9, 15, 15], "k": 4},
            {"price": [1, 1000000000, 500000000, 250000000, 750000000], "k": 5},
            {"price": _rand_ints(6801, 1000, 1, 50000), "k": 60},
            {"price": _rand_ints(6802, 2000, 1, 1000000000), "k": 250},
        ],
    },
    {
        "slug": "69-house-robber-iv-min-capability",
        "title": "House Robber IV",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "There are several consecutive houses along a street, each storing money `nums[i]`. "
            "A robber refuses to steal from two **adjacent** houses and wants to steal from **at least `k`** houses.\n\n"
            "The robber's **capability** is the maximum amount of money stolen from any single robbed house. "
            "Return the **minimum** capability required to rob at least `k` non-adjacent houses."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "1 <= k <= (nums.length + 1) / 2",
        ],
        "hints": [
            "If you fix a capability threshold `cap`, a house is eligible iff `nums[i] <= cap`.",
            "To maximize how many non-adjacent eligible houses you can pick, scan left to right and greedily rob every eligible house (skipping the next index); binary search the smallest `cap` achieving count `>= k`.",
        ],
        "explanations": [
            "Robbing indices 0 (value 2) and 2 (value 5) steals from 2 non-adjacent houses with capability max(2, 5) = 5.",
            "Robbing indices 0 (value 2) and 4 (value 1) achieves the minimum capability 2.",
            "The only 3 non-adjacent houses are indices 0, 2, and 4 (values 5, 2, 3), giving capability 5.",
        ],
        "time": "O(n log M)",
        "space": "O(1)",
        "method": "minCapability",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        lo, hi = min(nums), max(nums)
        n = len(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            i = 0
            while i < n:
                if nums[i] <= mid:
                    cnt += 1
                    i += 2
                else:
                    i += 1
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int lo = Integer.MAX_VALUE, hi = 0;
        for (int x : nums) {
            if (x < lo) lo = x;
            if (x > hi) hi = x;
        }
        int n = nums.length;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int cnt = 0;
            for (int i = 0; i < n; ) {
                if (nums[i] <= mid) {
                    cnt++;
                    i += 2;
                } else {
                    i++;
                }
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        n = len(nums)
        parent = list(range(n))
        size = [0] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        robbed = 0
        for val, idx in sorted((v, i) for i, v in enumerate(nums)):
            size[idx] = 1
            robbed += 1
            for nb in (idx - 1, idx + 1):
                if 0 <= nb < n and size[nb] > 0:
                    ra, rb = find(idx), find(nb)
                    if ra != rb:
                        robbed -= (size[ra] + 1) // 2 + (size[rb] + 1) // 2
                        parent[rb] = ra
                        size[ra] += size[rb]
                        robbed += (size[ra] + 1) // 2
            if robbed >= k:
                return val
        return max(nums)""",
        "visible": [
            {"nums": [2, 3, 5, 9], "k": 2},
            {"nums": [2, 7, 9, 3, 1], "k": 2},
            {"nums": [5, 1, 2, 6, 3], "k": 3},
        ],
        "hidden": [
            {"nums": [42], "k": 1},
            {"nums": [10, 5], "k": 1},
            {"nums": [1000000000, 1000000000, 1000000000], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 3},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 3},
            {"nums": [9, 1, 9, 1, 9, 1], "k": 3},
            {"nums": [4, 4, 4, 4, 4], "k": 2},
            {"nums": _rand_ints(6901, 1000, 1, 50000), "k": 350},
            {"nums": _rand_ints(6902, 2000, 1, 1000000000), "k": 800},
        ],
    },
    {
        "slug": "70-maximum-number-of-removable-characters",
        "title": "Maximum Number of Removable Characters",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Meta", "Amazon", "Apple"],
        "desc": (
            "You are given two strings `s` and `p` where `p` is a **subsequence** of `s`, and a 0-indexed integer "
            "array `removable` containing **distinct** indices of `s`.\n\n"
            "Return the **maximum** integer `k` (`0 <= k <= removable.length`) such that after removing the characters "
            "at indices `removable[0], removable[1], ..., removable[k - 1]` from `s`, `p` is **still** a subsequence of `s`."
        ),
        "cons": [
            "1 <= p.length <= s.length <= 10^5",
            "0 <= removable.length < s.length",
            "0 <= removable[i] < s.length",
            "All elements in removable are distinct.",
            "p is a subsequence of s, and both consist of lowercase English letters.",
        ],
        "hints": [
            "If `p` remains a subsequence after removing the first `k` indices, it also remains a subsequence for every `k' < k`.",
            "Precompute `rank[i]` (when index `i` is removed, or `INF` if never removed) and binary search `k` over `[0, removable.length]`, checking whether `p` is a subsequence of `s` while skipping indices with `rank[i] < k`.",
        ],
        "explanations": [
            "Removing indices 3 and 1 turns \"abcacb\" into \"accb\", which still contains \"ab\", while also removing index 0 leaves \"ccb\".",
            "Removing index 3 leaves \"abcddddd\" containing \"abcd\", but also removing index 2 eliminates the only 'c'.",
            "Removing index 0 immediately eliminates the only 'a' preceding 'b' and 'c', so k = 0.",
        ],
        "time": "O((|s| + |p|) log |removable|)",
        "space": "O(|s|)",
        "method": "maximumRemovals",
        "params": [("s", "String"), ("p", "String"), ("removable", "int[]")],
        "ret": "int",
        "py": """        n, m, r = len(s), len(p), len(removable)
        rank = [r + 1] * n
        for idx, pos in enumerate(removable):
            rank[pos] = idx

        lo, hi = 0, r
        while lo < hi:
            mid = (lo + hi + 1) // 2
            j = 0
            for i in range(n):
                if rank[i] >= mid and s[i] == p[j]:
                    j += 1
                    if j == m:
                        break
            if j == m:
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int n = s.length(), m = p.length(), r = removable.length;
        int[] rank = new int[n];
        Arrays.fill(rank, r + 1);
        for (int i = 0; i < r; i++) {
            rank[removable[i]] = i;
        }
        int lo = 0, hi = r;
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            int j = 0;
            for (int i = 0; i < n && j < m; i++) {
                if (rank[i] >= mid && s.charAt(i) == p.charAt(j)) {
                    j++;
                }
            }
            if (j == m) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "visible": [
            {"s": "abcacb", "p": "ab", "removable": [3, 1, 0]},
            {"s": "abcbddddd", "p": "abcd", "removable": [3, 2, 1, 4, 5, 6]},
            {"s": "abcab", "p": "abc", "removable": [0, 1, 2, 3, 4]},
        ],
        "hidden": [
            {"s": "a", "p": "a", "removable": []},
            {"s": "aa", "p": "a", "removable": [0]},
            {"s": "aaaa", "p": "aa", "removable": [0, 1, 2]},
            {"s": "qlevcvgzfpryiqlwy", "p": "qlecfqlw", "removable": [12, 5]},
            {"s": "abcdef", "p": "ace", "removable": [1, 3, 5, 0, 2]},
            {"s": "ababab", "p": "ab", "removable": [0, 2, 4, 1, 3]},
            {"s": "xyzxyz", "p": "xyz", "removable": [0, 3, 1, 4, 2]},
            _rand_removable_case(7001, 600, 120, 450),
            _rand_removable_case(7002, 1800, 300, 1500),
        ],
    },
    {
        "slug": "71-nth-magical-number",
        "title": "Nth Magical Number",
        "difficulty": "Hard",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": (
            "A positive integer is called **magical** if it is divisible by either `a` or `b`.\n\n"
            "Given three positive integers `n`, `a`, and `b`, return the `n`-th magical number. "
            "Since the answer may be very large, return it **modulo `10^9 + 7`**."
        ),
        "cons": [
            "1 <= n <= 10^9",
            "2 <= a, b <= 4 * 10^4",
        ],
        "hints": [
            "By inclusion-exclusion, the count of magical numbers `<= x` is `x // a + x // b - x // lcm(a, b)`.",
            "Binary search `x` over `[min(a, b), n * min(a, b)]` using 64-bit integers to find the smallest `x` whose count is at least `n`, then return `x % (10^9 + 7)`.",
        ],
        "explanations": [
            "The smallest positive integer divisible by 2 or 3 is 2.",
            "The first 4 magical numbers for (2, 3) are 2, 3, 4, and 6, so the 4th is 6.",
            "Every multiple of 4 is already a multiple of 2, so the 5th magical number is 5 * 2 = 10.",
        ],
        "time": "O(log(n * min(a, b)))",
        "space": "O(1)",
        "method": "nthMagicalNumber",
        "params": [("n", "int"), ("a", "int"), ("b", "int")],
        "ret": "int",
        "py": """        MOD = 1_000_000_007
        L = math.lcm(a, b)
        lo = min(a, b)
        hi = n * lo
        while lo < hi:
            mid = (lo + hi) // 2
            if mid // a + mid // b - mid // L >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo % MOD""",
        "java": """        long MOD = 1_000_000_007L;
        long L = (long) a / gcd(a, b) * b;
        long lo = Math.min(a, b);
        long hi = (long) n * lo;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            if (mid / a + mid / b - mid / L >= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) (lo % MOD);""",
        "java_helpers": """
    private long gcd(long x, long y) {
        while (y != 0L) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }""",
        "brute": """        MOD = 1_000_000_007
        L = math.lcm(a, b)
        per_cycle = L // a + L // b - 1
        q, r = divmod(n, per_cycle)
        if r == 0:
            return (q * L) % MOD
        ia, ib = a, b
        cur = 0
        for _ in range(r):
            if ia < ib:
                cur = ia
                ia += a
            elif ib < ia:
                cur = ib
                ib += b
            else:
                cur = ia
                ia += a
                ib += b
        return (q * L + cur) % MOD""",
        "visible": [
            {"n": 1, "a": 2, "b": 3},
            {"n": 4, "a": 2, "b": 3},
            {"n": 5, "a": 2, "b": 4},
        ],
        "hidden": [
            {"n": 3, "a": 6, "b": 4},
            {"n": 10, "a": 10, "b": 10},
            {"n": 1000000000, "a": 40000, "b": 40000},
            {"n": 1000000000, "a": 39999, "b": 40000},
            {"n": 1000000000, "a": 2, "b": 3},
            {"n": 999999999, "a": 39989, "b": 39983},
            {"n": 7, "a": 5, "b": 7},
            {"n": 123456789, "a": 12345, "b": 23456},
            {"n": 500000000, "a": 27182, "b": 31415},
        ],
    },
    {
        "slug": "72-ugly-number-iii",
        "title": "Ugly Number III",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "An **ugly number** is a positive integer that is divisible by `a`, `b`, or `c`.\n\n"
            "Given four positive integers `n`, `a`, `b`, and `c`, return the `n`-th ugly number. "
            "It is guaranteed that the result lies in the range `[1, 2 * 10^9]`."
        ),
        "cons": [
            "1 <= n, a, b, c <= 10^9",
            "1 <= a * b * c <= 10^18",
            "The answer is guaranteed to fit in a 32-bit signed integer ([1, 2 * 10^9]).",
        ],
        "hints": [
            "Use the three-set inclusion-exclusion principle to count ugly numbers `<= x`: `x/a + x/b + x/c - x/lcm(a,b) - x/lcm(b,c) - x/lcm(a,c) + x/lcm(a,b,c)`.",
            "Compute LCMs in 64-bit `long` (optionally capping any LCM above `2 * 10^9` to prevent overflow) and binary search `x` over `[1, 2 * 10^9]`.",
        ],
        "explanations": [
            "The ugly numbers divisible by 2, 3, or 5 begin 2, 3, 4, 5, 6, ..., so the 3rd is 4.",
            "The ugly numbers divisible by 2, 3, or 4 begin 2, 3, 4, 6, 8, ..., so the 4th is 6.",
            "The first five ugly numbers are 2, 4, 6, 8, and 10, so the 5th is 10.",
        ],
        "time": "O(log(2 * 10^9))",
        "space": "O(1)",
        "method": "nthUglyNumber",
        "params": [("n", "int"), ("a", "int"), ("b", "int"), ("c", "int")],
        "ret": "int",
        "py": """        ab = math.lcm(a, b)
        bc = math.lcm(b, c)
        ac = math.lcm(a, c)
        abc = math.lcm(ab, c)

        lo, hi = 1, min(2_000_000_000, n * min(a, b, c))
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = mid // a + mid // b + mid // c - mid // ab - mid // bc - mid // ac + mid // abc
            if cnt >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        long cap = 2_000_000_000L;
        long ab = lcmCap(a, b, cap);
        long bc = lcmCap(b, c, cap);
        long ac = lcmCap(a, c, cap);
        long abc = lcmCap(ab, c, cap);

        long lo = 1L;
        long minVal = Math.min(a, Math.min(b, c));
        long hi = Math.min(cap, (long) n * minVal);
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = mid / a + mid / b + mid / c
                    - mid / ab - mid / bc - mid / ac
                    + mid / abc;
            if (cnt >= n) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;""",
        "java_helpers": """
    private long gcd(long x, long y) {
        while (y != 0L) {
            long t = x % y;
            x = y;
            y = t;
        }
        return x;
    }

    private long lcmCap(long x, long y, long cap) {
        if (x > cap || y > cap) {
            return cap + 1L;
        }
        long t = x / gcd(x, y);
        if (t > cap / y) {
            return cap + 1L;
        }
        return t * y;
    }""",
        "visible": [
            {"n": 3, "a": 2, "b": 3, "c": 5},
            {"n": 4, "a": 2, "b": 3, "c": 4},
            {"n": 5, "a": 2, "b": 11, "c": 13},
        ],
        "hidden": [
            {"n": 1, "a": 1, "b": 1, "c": 1},
            {"n": 1000000000, "a": 1, "b": 1000000000, "c": 1000000000},
            {"n": 1000000000, "a": 2, "b": 217983653, "c": 336916467},
            {"n": 7, "a": 7, "b": 7, "c": 7},
            {"n": 10, "a": 3, "b": 6, "c": 9},
            {"n": 100, "a": 5, "b": 7, "c": 11},
            {"n": 500000, "a": 17, "b": 23, "c": 29},
            {"n": 999999, "a": 101, "b": 203, "c": 307},
            {"n": 250000000, "a": 7, "b": 13, "c": 19},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(45, 73))
    actual_prefixes = [int(p["slug"].split("-", 1)[0]) for p in TASKS]
    assert actual_prefixes == expected_prefixes, f"Prefix mismatch: {actual_prefixes}"

    existing_slugs: dict[str, Path] = {}
    existing_titles: dict[str, Path] = {}
    for p in (ROOT / "problems").rglob("problem.json"):
        m = re.match(r"^(\d{2,3})-(.+)$", p.parent.name)
        if m:
            existing_slugs[m.group(2)] = p.parent
        try:
            meta = json.loads(p.read_text(encoding="utf-8"))
            existing_titles[meta["title"].lower()] = p.parent
        except Exception:
            continue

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

        all_test_keys = [json.dumps(x, sort_keys=True) for x in p["visible"] + p["hidden"]]
        assert len(set(all_test_keys)) == 12, f"Duplicate test input in {p['slug']}"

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
        sig: dict = {
            "kind": "function",
            "method": p["method"],
            "params": params,
            "returns": p["ret"],
        }
        if "output" in p:
            sig["output"] = p["output"]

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
            "signature": sig,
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
            brute_path = folder / "brute.py"
            if brute_path.exists():
                brute_path.unlink()

        jparams = ", ".join(f"{t} {n}" for n, t in p["params"])
        jhelpers = p.get("java_helpers", "")
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }"
            + jhelpers
            + "\n}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} binary-search problems (45-72) cleanly.")


if __name__ == "__main__":
    main()
