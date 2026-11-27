#!/usr/bin/env python3
"""Generate two-pointers problems 45-72 (Batch 2) for AlgoPlay."""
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


def _rand_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_sorted_desc(seed: int, n: int, lo: int, hi: int) -> list[int]:
    arr = _rand_ints(seed, n, lo, hi)
    arr.sort(reverse=True)
    return arr


def _rand_sorted_asc(seed: int, n: int, lo: int, hi: int) -> list[int]:
    arr = _rand_ints(seed, n, lo, hi)
    arr.sort()
    return arr


def _rand_strict_inc(seed: int, n: int, start: int = 1, max_step: int = 5) -> list[int]:
    rng = random.Random(seed)
    out = []
    cur = start
    for _ in range(n):
        out.append(cur)
        cur += rng.randint(1, max_step)
    return out


def _rand_balanced_signs(seed: int, half: int) -> list[int]:
    rng = random.Random(seed)
    pos = [rng.randint(1, 100000) for _ in range(half)]
    neg = [-rng.randint(1, 100000) for _ in range(half)]
    arr = pos + neg
    rng.shuffle(arr)
    return arr


def _rand_bin_str(seed: int, n: int, p1: float = 0.5) -> str:
    rng = random.Random(seed)
    return "".join("1" if rng.random() < p1 else "0" for _ in range(n))


def _rand_bin_arr(seed: int, n: int, p1: float = 0.5) -> list[int]:
    rng = random.Random(seed)
    return [1 if rng.random() < p1 else 0 for _ in range(n)]


def _rand_pal_rearrangeable(seed: int, half_len: int, alphabet: str, add_center: bool = True) -> str:
    rng = random.Random(seed)
    half = [rng.choice(alphabet) for _ in range(half_len)]
    chars = half + half[:]
    if add_center:
        chars.append(rng.choice(alphabet))
    rng.shuffle(chars)
    return "".join(chars)


def _rand_str(seed: int, n: int, alphabet: str) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


def _make_three_equal_parts(seed: int, pat_len: int, lead1: int, lead2: int, lead3: int) -> list[int]:
    rng = random.Random(seed)
    pat = [1] + [rng.randint(0, 1) for _ in range(pat_len - 1)]
    return ([0] * lead1) + pat + ([0] * lead2) + pat + ([0] * lead3) + pat


TASKS = [
    # ------------------------------------------------------------------
    # 45-53: Trailing Pointers
    # ------------------------------------------------------------------
    {
        "slug": "45-friends-of-appropriate-ages",
        "title": "Friends Of Appropriate Ages",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "There are `n` persons on a social media website, and you are given an integer array `ages` where "
            "`ages[i]` is the age of the `i`-th person.\n\n"
            "Person `x` will **not** send a friend request to person `y` (`x != y`) if any of the following conditions hold:\n"
            "- `ages[y] <= 0.5 * ages[x] + 7`\n"
            "- `ages[y] > ages[x]`\n"
            "- `ages[y] > 100 && ages[x] < 100`\n\n"
            "Otherwise, person `x` **will** send a friend request to person `y`. Note that if `x` sends a request to `y`, "
            "`y` does not necessarily send a request to `x`, and a person never sends a request to themselves.\n\n"
            "Return the total number of friend requests sent."
        ),
        "cons": [
            "1 <= ages.length <= 2 * 10^4",
            "1 <= ages[i] <= 120",
        ],
        "hints": [
            "Sort `ages` in non-decreasing order; notice that the third condition is already implied by the second (`ages[y] > ages[x]`).",
            "For any `ages[x] >= 15`, valid recipients `y` lie in the contiguous range `(ages[x] // 2 + 7, ages[x]]`, whose left and right bounds both move monotonically forward with trailing pointers.",
        ],
        "explanations": [
            "Both 16-year-olds satisfy the rules for each other (16 > 0.5*16 + 7 = 15), producing 2 mutual friend requests.",
            "17 sends a request to 16 and 18 sends a request to 17, giving 2 requests total.",
            "110 requests 100, and 120 requests both 100 and 110, giving 3 requests total.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "numFriendRequests",
        "params": [("ages", "int[]")],
        "ret": "int",
        "py": """        ages.sort()
        n = len(ages)
        left = 0
        right = 0
        total = 0
        for age in ages:
            if age < 15:
                continue
            lo = age // 2 + 7
            while left < n and ages[left] <= lo:
                left += 1
            while right < n and ages[right] <= age:
                right += 1
            total += right - left - 1
        return total""",
        "java": """        Arrays.sort(ages);
        int n = ages.length;
        int left = 0;
        int right = 0;
        int total = 0;
        for (int age : ages) {
            if (age < 15) {
                continue;
            }
            int lo = age / 2 + 7;
            while (left < n && ages[left] <= lo) {
                left++;
            }
            while (right < n && ages[right] <= age) {
                right++;
            }
            total += right - left - 1;
        }
        return total;""",
        "visible": [
            {"ages": [16, 16]},
            {"ages": [16, 17, 18]},
            {"ages": [20, 30, 100, 110, 120]},
        ],
        "hidden": [
            {"ages": [10]},
            {"ages": [14, 14, 14, 14]},
            {"ages": [15, 15, 15]},
            {"ages": [1, 14, 15, 16, 120]},
            {"ages": [100, 100, 100, 100, 100]},
            {"ages": [73, 106, 39, 6, 26, 15, 30, 100, 71, 35, 46, 112, 6, 60, 110]},
            {"ages": [120, 119, 118, 67, 68, 66, 15, 14]},
            {"ages": _rand_ints(4501, 500, 1, 120)},
            {"ages": _rand_ints(4502, 2000, 15, 120)},
        ],
    },
    {
        "slug": "46-heaters-minimum-radius",
        "title": "Heaters Minimum Radius",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Winter is coming, and you need to design a standard heater with a fixed warm radius to warm all the houses "
            "located along a horizontal line.\n\n"
            "Given two integer arrays `houses` and `heaters` representing the positions of houses and heaters on the line, "
            "return the minimum radius `r` such that every house is within distance `r` of at least one heater "
            "(i.e., `|houses[i] - heaters[j]| <= r`)."
        ),
        "cons": [
            "1 <= houses.length, heaters.length <= 3 * 10^4",
            "1 <= houses[i], heaters[i] <= 10^9",
        ],
        "hints": [
            "Sort both `houses` and `heaters` in non-decreasing order so the closest heater to each house moves monotonically to the right.",
            "Advance the heater pointer `j` while `|heaters[j + 1] - house| <= |heaters[j] - house|` (using `<=` properly skips duplicate heater coordinates).",
        ],
        "explanations": [
            "With a single heater at position 2, radius 1 covers houses 1, 2, and 3.",
            "Heaters at positions 1 and 4 cover houses 1, 2, 3, and 4 with radius 1.",
            "House 1 is distance 1 and house 5 is distance 3 from the heater at 2, so the minimum radius is 3.",
        ],
        "time": "O(n log n + m log m)",
        "space": "O(1)",
        "method": "findRadius",
        "params": [("houses", "int[]"), ("heaters", "int[]")],
        "ret": "int",
        "py": """        houses.sort()
        heaters.sort()
        j = 0
        m = len(heaters)
        radius = 0
        for h in houses:
            while j + 1 < m and abs(heaters[j + 1] - h) <= abs(heaters[j] - h):
                j += 1
            dist = abs(heaters[j] - h)
            if dist > radius:
                radius = dist
        return radius""",
        "java": """        Arrays.sort(houses);
        Arrays.sort(heaters);
        int j = 0;
        int m = heaters.length;
        int radius = 0;
        for (int h : houses) {
            while (j + 1 < m && Math.abs(heaters[j + 1] - h) <= Math.abs(heaters[j] - h)) {
                j++;
            }
            int dist = Math.abs(heaters[j] - h);
            if (dist > radius) {
                radius = dist;
            }
        }
        return radius;""",
        "visible": [
            {"houses": [1, 2, 3], "heaters": [2]},
            {"houses": [1, 2, 3, 4], "heaters": [1, 4]},
            {"houses": [1, 5], "heaters": [2]},
        ],
        "hidden": [
            {"houses": [5], "heaters": [5]},
            {"houses": [1, 1000000000], "heaters": [500000000]},
            {"houses": [1, 2, 3, 5, 15], "heaters": [2, 2, 2, 10]},
            {"houses": [10, 20, 30], "heaters": [1, 2, 3]},
            {"houses": [1, 2, 3], "heaters": [10, 20, 30]},
            {"houses": [4, 1, 9, 2, 7], "heaters": [8, 3, 3, 1]},
            {"houses": [1, 1, 1, 1], "heaters": [10, 10]},
            {"houses": _rand_ints(4601, 1000, 1, 100000), "heaters": _rand_ints(4602, 200, 1, 100000)},
            {"houses": _rand_ints(4603, 2500, 1, 1000000000), "heaters": _rand_ints(4604, 500, 1, 1000000000)},
        ],
    },
    {
        "slug": "47-maximum-distance-between-a-pair-of-values",
        "title": "Maximum Distance Between a Pair of Values",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given two **non-increasing** 0-indexed integer arrays `nums1` and `nums2`.\n\n"
            "A pair of indices `(i, j)` where `0 <= i < nums1.length` and `0 <= j < nums2.length` is **valid** if "
            "`i <= j` and `nums1[i] <= nums2[j]`. The **distance** of the pair is `j - i`.\n\n"
            "Return the maximum distance of any valid pair `(i, j)`. If there are no valid pairs, return `0`."
        ),
        "cons": [
            "1 <= nums1.length, nums2.length <= 10^5",
            "1 <= nums1[i], nums2[j] <= 10^5",
            "Both `nums1` and `nums2` are non-increasing.",
        ],
        "hints": [
            "Because both arrays are non-increasing, if `nums1[i] <= nums2[j]`, try extending `j` further right to increase `j - i`.",
            "If `nums1[i] > nums2[j]`, then `nums1[i]` is also greater than every element after `j` in `nums2`, so advance `i` (and keep `j >= i`).",
        ],
        "explanations": [
            "The valid pair (i=2, j=4) has nums1[2]=5 <= nums2[4]=5 and maximum distance 4 - 2 = 2.",
            "The valid pair (i=0, j=1) has nums1[0]=2 <= nums2[1]=2 and maximum distance 1 - 0 = 1.",
            "The valid pair (i=2, j=4) has nums1[2]=19 <= nums2[4]=25 and maximum distance 4 - 2 = 2.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "maxDistance",
        "params": [("nums1", "int[]"), ("nums2", "int[]")],
        "ret": "int",
        "py": """        i = 0
        j = 0
        n1 = len(nums1)
        n2 = len(nums2)
        best = 0
        while i < n1 and j < n2:
            if nums1[i] <= nums2[j]:
                if j - i > best:
                    best = j - i
                j += 1
            else:
                i += 1
                if j < i:
                    j = i
        return best""",
        "java": """        int i = 0;
        int j = 0;
        int n1 = nums1.length;
        int n2 = nums2.length;
        int best = 0;
        while (i < n1 && j < n2) {
            if (nums1[i] <= nums2[j]) {
                if (j - i > best) {
                    best = j - i;
                }
                j++;
            } else {
                i++;
                if (j < i) {
                    j = i;
                }
            }
        }
        return best;""",
        "visible": [
            {"nums1": [55, 30, 5, 4, 2], "nums2": [100, 20, 10, 10, 5]},
            {"nums1": [2, 2, 2], "nums2": [10, 10, 1]},
            {"nums1": [30, 29, 19, 5], "nums2": [25, 25, 25, 25, 25]},
        ],
        "hidden": [
            {"nums1": [5, 4], "nums2": [3, 2]},
            {"nums1": [1], "nums2": [1]},
            {"nums1": [10], "nums2": [5]},
            {"nums1": [1, 1, 1], "nums2": [1, 1, 1, 1, 1]},
            {"nums1": [100, 90, 80, 70], "nums2": [60, 50, 40, 30, 20]},
            {"nums1": [50, 40, 30, 20, 10], "nums2": [10, 10, 10, 10, 10, 10]},
            {"nums1": [100000, 1], "nums2": [100000, 100000, 100000, 1]},
            {"nums1": _rand_sorted_desc(4701, 1000, 1, 100000), "nums2": _rand_sorted_desc(4702, 1500, 1, 100000)},
            {"nums1": _rand_sorted_desc(4703, 2000, 1, 50000), "nums2": _rand_sorted_desc(4704, 2000, 1, 50000)},
        ],
    },
    {
        "slug": "48-smallest-difference-pair-two-arrays",
        "title": "Smallest Absolute Difference Between Two Arrays",
        "difficulty": "Easy",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "Given two non-empty integer arrays `a` and `b`, compute the pair of values (one value from `a` and one from `b`) "
            "with the smallest non-negative absolute difference `|a[i] - b[j]|`.\n\n"
            "Return that minimum absolute difference."
        ),
        "cons": [
            "1 <= a.length, b.length <= 5 * 10^4",
            "-5 * 10^8 <= a[i], b[j] <= 5 * 10^8",
        ],
        "hints": [
            "Sort both arrays in ascending order and place a pointer at the start of each array.",
            "At each step, update the minimum difference and advance the pointer pointing to the smaller value to try narrowing the gap.",
        ],
        "explanations": [
            "Choosing 11 from `a` and 8 from `b` gives |11 - 8| = 3, which is the minimum possible difference.",
            "Both arrays contain -5, so the minimum absolute difference is |-5 - (-5)| = 0.",
            "With single-element arrays, the only pair is (-10, 15) with difference 25.",
        ],
        "time": "O(n log n + m log m)",
        "space": "O(1)",
        "method": "smallestDifference",
        "params": [("a", "int[]"), ("b", "int[]")],
        "ret": "int",
        "py": """        a.sort()
        b.sort()
        i = 0
        j = 0
        n = len(a)
        m = len(b)
        best = abs(a[0] - b[0])
        while i < n and j < m:
            diff = abs(a[i] - b[j])
            if diff < best:
                best = diff
                if best == 0:
                    return 0
            if a[i] < b[j]:
                i += 1
            else:
                j += 1
        return best""",
        "java": """        Arrays.sort(a);
        Arrays.sort(b);
        int i = 0;
        int j = 0;
        int n = a.length;
        int m = b.length;
        int best = Math.abs(a[0] - b[0]);
        while (i < n && j < m) {
            int diff = Math.abs(a[i] - b[j]);
            if (diff < best) {
                best = diff;
                if (best == 0) {
                    return 0;
                }
            }
            if (a[i] < b[j]) {
                i++;
            } else {
                j++;
            }
        }
        return best;""",
        "visible": [
            {"a": [1, 3, 15, 11, 2], "b": [23, 127, 235, 19, 8]},
            {"a": [-5, 10, 20], "b": [30, -5, 100]},
            {"a": [-10], "b": [15]},
        ],
        "hidden": [
            {"a": [0], "b": [0]},
            {"a": [-500000000], "b": [500000000]},
            {"a": [1, 2, 3, 4], "b": [10, 11, 12, 13]},
            {"a": [10, 11, 12, 13], "b": [1, 2, 3, 4]},
            {"a": [-100, -50, -10, -1], "b": [-200, -60, -12, 5]},
            {"a": [5, 5, 5, 5], "b": [8, 8, 8, 8]},
            {"a": [100, 200, 300], "b": [150, 250, 299]},
            {"a": _rand_ints(4801, 1000, -500000000, 500000000), "b": _rand_ints(4802, 1000, -500000000, 500000000)},
            {"a": _rand_ints(4803, 2000, -1000000, 1000000), "b": _rand_ints(4804, 1500, -1000000, 1000000)},
        ],
    },
    {
        "slug": "49-k-diff-pairs-in-an-array",
        "title": "K-diff Pairs in an Array",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Uber", "Goldman Sachs"],
        "desc": (
            "Given an integer array `nums` and a non-negative integer `k`, return the number of **unique** k-diff pairs in the array.\n\n"
            "A **k-diff pair** is an integer pair `(nums[i], nums[j])` such that:\n"
            "- `0 <= i, j < nums.length` and `i != j`\n"
            "- `|nums[i] - nums[j]| == k`\n\n"
            "Two pairs `(a, b)` and `(c, d)` are considered the same if `{a, b} == {c, d}`."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^7 <= nums[i] <= 10^7",
            "0 <= k <= 10^7",
        ],
        "hints": [
            "Sort `nums` and maintain two pointers `left` and `right` with `left < right`.",
            "When `nums[right] - nums[left] == k`, record the pair and advance `left` past all duplicates of `nums[left]` so each unique pair is counted once.",
        ],
        "explanations": [
            "The two unique 2-diff pairs are (1, 3) and (3, 5); duplicate occurrences of 1 do not add another pair.",
            "The four unique 1-diff pairs are (1, 2), (2, 3), (3, 4), and (4, 5).",
            "Only the value 1 appears at least twice, giving 1 unique 0-diff pair: (1, 1).",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "findPairs",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        nums.sort()
        n = len(nums)
        left = 0
        right = 1
        count = 0
        while left < n and right < n:
            if right <= left:
                right = left + 1
                continue
            diff = nums[right] - nums[left]
            if diff < k:
                right += 1
            elif diff > k:
                left += 1
            else:
                count += 1
                left += 1
                while left < n and nums[left] == nums[left - 1]:
                    left += 1
        return count""",
        "java": """        Arrays.sort(nums);
        int n = nums.length;
        int left = 0;
        int right = 1;
        int count = 0;
        while (left < n && right < n) {
            if (right <= left) {
                right = left + 1;
                continue;
            }
            long diff = (long) nums[right] - nums[left];
            if (diff < k) {
                right++;
            } else if (diff > k) {
                left++;
            } else {
                count++;
                left++;
                while (left < n && nums[left] == nums[left - 1]) {
                    left++;
                }
            }
        }
        return count;""",
        "visible": [
            {"nums": [3, 1, 4, 1, 5], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [1, 3, 1, 5, 4], "k": 0},
        ],
        "hidden": [
            {"nums": [1], "k": 0},
            {"nums": [1, 1, 1, 1, 1], "k": 0},
            {"nums": [1, 1, 1, 1, 1], "k": 2},
            {"nums": [-1, -2, -3], "k": 1},
            {"nums": [-10000000, 0, 10000000], "k": 10000000},
            {"nums": [1, 1, 2, 2, 3, 3, 4, 4], "k": 0},
            {"nums": [6, 3, 5, 7, 2, 3, 3, 8, 2, 4], "k": 2},
            {"nums": _rand_ints(4901, 1000, -500, 500), "k": 17},
            {"nums": _rand_ints(4902, 2000, -1000, 1000), "k": 0},
        ],
    },
    {
        "slug": "50-minimum-common-value",
        "title": "Minimum Common Value",
        "difficulty": "Easy",
        "subtopic": "Trailing Pointers",
        "companies": ["Amazon", "Microsoft", "Apple"],
        "desc": (
            "Given two integer arrays `nums1` and `nums2`, both sorted in **non-decreasing order**, return the minimum integer "
            "that appears in both arrays. If there is no common integer between `nums1` and `nums2`, return `-1`."
        ),
        "cons": [
            "1 <= nums1.length, nums2.length <= 10^5",
            "1 <= nums1[i], nums2[j] <= 10^9",
            "Both `nums1` and `nums2` are sorted in non-decreasing order.",
        ],
        "hints": [
            "Use two pointers starting at index 0 of `nums1` and `nums2`.",
            "Advance the pointer pointing to the smaller element; the very first equality found is guaranteed to be the minimum common value.",
        ],
        "explanations": [
            "The smallest element present in both [1, 2, 3] and [2, 4] is 2.",
            "Both 2 and 3 are common, and the smaller one is 2.",
            "The two arrays share no elements, so return -1.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "getCommon",
        "params": [("nums1", "int[]"), ("nums2", "int[]")],
        "ret": "int",
        "py": """        i = 0
        j = 0
        n1 = len(nums1)
        n2 = len(nums2)
        while i < n1 and j < n2:
            if nums1[i] == nums2[j]:
                return nums1[i]
            if nums1[i] < nums2[j]:
                i += 1
            else:
                j += 1
        return -1""",
        "java": """        int i = 0;
        int j = 0;
        int n1 = nums1.length;
        int n2 = nums2.length;
        while (i < n1 && j < n2) {
            if (nums1[i] == nums2[j]) {
                return nums1[i];
            }
            if (nums1[i] < nums2[j]) {
                i++;
            } else {
                j++;
            }
        }
        return -1;""",
        "visible": [
            {"nums1": [1, 2, 3], "nums2": [2, 4]},
            {"nums1": [1, 2, 3, 6], "nums2": [2, 3, 4, 5]},
            {"nums1": [1, 3, 5], "nums2": [2, 4, 6]},
        ],
        "hidden": [
            {"nums1": [7], "nums2": [7]},
            {"nums1": [7], "nums2": [8]},
            {"nums1": [1, 1, 1, 2], "nums2": [2, 2, 3]},
            {"nums1": [1, 2, 3, 1000000000], "nums2": [1000000000]},
            {"nums1": [5, 10, 15, 20], "nums2": [1, 2, 3, 4, 5]},
            {"nums1": [10, 20, 30], "nums2": [1, 2, 3]},
            {"nums1": [1, 2, 3], "nums2": [10, 20, 30]},
            {"nums1": _rand_sorted_asc(5001, 1500, 1, 50000), "nums2": _rand_sorted_asc(5002, 1500, 1, 50000)},
            {"nums1": [2 * i + 1 for i in range(1500)], "nums2": [2 * i + 2 for i in range(1500)]},
        ],
    },
    {
        "slug": "51-compare-version-numbers",
        "title": "Compare Version Numbers",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Microsoft", "Amazon", "Apple"],
        "desc": (
            "Given two version strings `version1` and `version2`, compare them.\n\n"
            "A version string consists of **revisions** separated by dots `'.'`. The value of a revision is its integer "
            "conversion ignoring any leading zeros. Missing trailing revisions are treated as `0`.\n\n"
            "Return:\n"
            "- `-1` if `version1 < version2`\n"
            "- `1` if `version1 > version2`\n"
            "- `0` if they are equal."
        ),
        "cons": [
            "1 <= version1.length, version2.length <= 500",
            "`version1` and `version2` only contain digits and `'.'`.",
            "`version1` and `version2` are valid version numbers with no empty revisions.",
            "Every revision's integer value fits in a 32-bit signed integer.",
        ],
        "hints": [
            "Walk both strings simultaneously with two pointers `i` and `j`, parsing one dot-separated integer revision from each string per step.",
            "When one pointer reaches the end of its string, treat its missing revisions as `0` while continuing until both strings are exhausted.",
        ],
        "explanations": [
            "Ignoring leading zeros, revision 2 is 2 in version1 and 10 in version2; since 2 < 10, return -1.",
            "Leading zeros are ignored, so 1.01 and 1.001 both represent revisions [1, 1] and are equal (0).",
            "Missing trailing revisions default to 0, so 1.0 and 1.0.0.0 are equal (0).",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "compareVersion",
        "params": [("version1", "String"), ("version2", "String")],
        "ret": "int",
        "py": """        i = 0
        j = 0
        n1 = len(version1)
        n2 = len(version2)
        while i < n1 or j < n2:
            v1 = 0
            while i < n1 and version1[i] != ".":
                v1 = v1 * 10 + (ord(version1[i]) - 48)
                i += 1
            i += 1
            v2 = 0
            while j < n2 and version2[j] != ".":
                v2 = v2 * 10 + (ord(version2[j]) - 48)
                j += 1
            j += 1
            if v1 < v2:
                return -1
            if v1 > v2:
                return 1
        return 0""",
        "java": """        int i = 0;
        int j = 0;
        int n1 = version1.length();
        int n2 = version2.length();
        while (i < n1 || j < n2) {
            long v1 = 0;
            while (i < n1 && version1.charAt(i) != '.') {
                v1 = v1 * 10 + (version1.charAt(i) - '0');
                i++;
            }
            i++;
            long v2 = 0;
            while (j < n2 && version2.charAt(j) != '.') {
                v2 = v2 * 10 + (version2.charAt(j) - '0');
                j++;
            }
            j++;
            if (v1 < v2) {
                return -1;
            }
            if (v1 > v2) {
                return 1;
            }
        }
        return 0;""",
        "visible": [
            {"version1": "1.2", "version2": "1.10"},
            {"version1": "1.01", "version2": "1.001"},
            {"version1": "1.0", "version2": "1.0.0.0"},
        ],
        "hidden": [
            {"version1": "0.1", "version2": "1.1"},
            {"version1": "1.0.1", "version2": "1"},
            {"version1": "7.5.2.4", "version2": "7.5.3"},
            {"version1": "0", "version2": "0.0.0"},
            {"version1": "0000001.0002", "version2": "1.2"},
            {"version1": "2147483647.0", "version2": "2147483646.999"},
            {"version1": "1.0.0.0.0.0.0.0.1", "version2": "1.0.0.0.0.0.0.0.0"},
            {"version1": ".".join(["1"] * 200), "version2": ".".join(["1"] * 199 + ["2"])},
            {"version1": ".".join(["0"] * 240 + ["5"]), "version2": ".".join(["0"] * 240 + ["0005"])},
        ],
    },
    {
        "slug": "52-sentence-similarity-iii",
        "title": "Sentence Similarity III",
        "difficulty": "Medium",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Meta", "Atlassian"],
        "desc": (
            "A sentence is a sequence of words separated by a single space with no leading or trailing spaces. "
            "Each word consists solely of uppercase and lowercase English letters.\n\n"
            "Two sentences `sentence1` and `sentence2` are considered **similar** if it is possible to insert an arbitrary "
            "sentence (possibly empty) inside one of these sentences such that the two sentences become identical. "
            "Note that the inserted sentence must be separated from existing words by spaces.\n\n"
            "Return `true` if `sentence1` and `sentence2` are similar, and `false` otherwise."
        ),
        "cons": [
            "1 <= sentence1.length, sentence2.length <= 100",
            "`sentence1` and `sentence2` consist of lowercase and uppercase English letters and spaces.",
            "Words in `sentence1` and `sentence2` are separated by a single space with no leading or trailing spaces.",
        ],
        "hints": [
            "Split both sentences into word arrays and ensure `w1` is the shorter (or equal-length) array.",
            "Match as many identical words as possible from the left (`i`) and then from the right (`j`); the sentences are similar if and only if `i + j == len(w1)`.",
        ],
        "explanations": [
            "Inserting \"name is\" between \"My\" and \"Haley\" turns \"My Haley\" into \"My name is Haley\".",
            "No single contiguous insertion can transform \"of\" into \"A lot of words\" because words are missing on both sides.",
            "Inserting \"right now\" at the end of \"Eating\" matches \"Eating right now\".",
        ],
        "time": "O(n + m)",
        "space": "O(n + m)",
        "method": "areSentencesSimilar",
        "params": [("sentence1", "String"), ("sentence2", "String")],
        "ret": "boolean",
        "py": """        w1 = sentence1.split(" ")
        w2 = sentence2.split(" ")
        if len(w1) > len(w2):
            w1, w2 = w2, w1
        n1 = len(w1)
        n2 = len(w2)
        i = 0
        while i < n1 and w1[i] == w2[i]:
            i += 1
        j = 0
        while j < n1 - i and w1[n1 - 1 - j] == w2[n2 - 1 - j]:
            j += 1
        return i + j == n1""",
        "java": """        String[] w1 = sentence1.split(" ");
        String[] w2 = sentence2.split(" ");
        if (w1.length > w2.length) {
            String[] tmp = w1;
            w1 = w2;
            w2 = tmp;
        }
        int n1 = w1.length;
        int n2 = w2.length;
        int i = 0;
        while (i < n1 && w1[i].equals(w2[i])) {
            i++;
        }
        int j = 0;
        while (j < n1 - i && w1[n1 - 1 - j].equals(w2[n2 - 1 - j])) {
            j++;
        }
        return i + j == n1;""",
        "visible": [
            {"sentence1": "My name is Haley", "sentence2": "My Haley"},
            {"sentence1": "of", "sentence2": "A lot of words"},
            {"sentence1": "Eating right now", "sentence2": "Eating"},
        ],
        "hidden": [
            {"sentence1": "Luky", "sentence2": "Lucccky"},
            {"sentence1": "Hello", "sentence2": "Hello"},
            {"sentence1": "a a", "sentence2": "a a a"},
            {"sentence1": "a b c", "sentence2": "a c"},
            {"sentence1": "a b c d", "sentence2": "c d"},
            {"sentence1": "a b c d", "sentence2": "a b e d"},
            {"sentence1": "Case Sensitive", "sentence2": "case Sensitive"},
            {"sentence1": "a b a b a", "sentence2": "a b a"},
            {"sentence1": " ".join(["w"] * 20 + ["mid"] + ["z"] * 20), "sentence2": " ".join(["w"] * 20 + ["z"] * 20)},
        ],
    },
    {
        "slug": "53-get-the-maximum-score",
        "title": "Get the Maximum Score",
        "difficulty": "Hard",
        "subtopic": "Trailing Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given two **strictly increasing** arrays of positive integers `nums1` and `nums2`.\n\n"
            "A valid path is defined as follows:\n"
            "- Choose either `nums1` or `nums2` to traverse from left to right.\n"
            "- Whenever you reach a value that exists in both arrays, you may switch to the other array and continue moving right.\n"
            "- Each unique value along the path is added to your score only once.\n\n"
            "Return the maximum possible score over all valid paths, modulo `10^9 + 7`. Note that you must maximize the "
            "total score **before** applying the modulo."
        ),
        "cons": [
            "1 <= nums1.length, nums2.length <= 10^5",
            "1 <= nums1[i], nums2[i] <= 10^7",
            "`nums1` and `nums2` are strictly increasing.",
        ],
        "hints": [
            "Common values partition both arrays into independent segments; between consecutive common values you cannot switch arrays.",
            "Walk both arrays with two pointers maintaining 64-bit running segment sums `s1` and `s2`; at each common element, merge both into `max(s1, s2) + val` without taking modulo until the very end.",
        ],
        "explanations": [
            "The optimal path is 2 -> 4 -> 6 -> 8 -> 10 (switching at 4 and 8), yielding 2 + 4 + 6 + 8 + 10 = 30.",
            "Switching from nums1 to nums2 at 5 gives the optimal path 1 -> 3 -> 5 -> 100 with score 109.",
            "There are no common elements, so taking nums2 entirely gives the maximum score 6 + 7 + 8 + 9 + 10 = 40.",
        ],
        "time": "O(n + m)",
        "space": "O(1)",
        "method": "maxSum",
        "params": [("nums1", "int[]"), ("nums2", "int[]")],
        "ret": "int",
        "py": """        MOD = 10**9 + 7
        i = 0
        j = 0
        n1 = len(nums1)
        n2 = len(nums2)
        s1 = 0
        s2 = 0
        while i < n1 and j < n2:
            if nums1[i] < nums2[j]:
                s1 += nums1[i]
                i += 1
            elif nums1[i] > nums2[j]:
                s2 += nums2[j]
                j += 1
            else:
                best = (s1 if s1 >= s2 else s2) + nums1[i]
                s1 = best
                s2 = best
                i += 1
                j += 1
        while i < n1:
            s1 += nums1[i]
            i += 1
        while j < n2:
            s2 += nums2[j]
            j += 1
        return (s1 if s1 >= s2 else s2) % MOD""",
        "java": """        long MOD = 1_000_000_007L;
        int i = 0;
        int j = 0;
        int n1 = nums1.length;
        int n2 = nums2.length;
        long s1 = 0;
        long s2 = 0;
        while (i < n1 && j < n2) {
            if (nums1[i] < nums2[j]) {
                s1 += nums1[i++];
            } else if (nums1[i] > nums2[j]) {
                s2 += nums2[j++];
            } else {
                long best = Math.max(s1, s2) + nums1[i];
                s1 = best;
                s2 = best;
                i++;
                j++;
            }
        }
        while (i < n1) {
            s1 += nums1[i++];
        }
        while (j < n2) {
            s2 += nums2[j++];
        }
        return (int) (Math.max(s1, s2) % MOD);""",
        "visible": [
            {"nums1": [2, 4, 5, 8, 10], "nums2": [4, 6, 8, 9]},
            {"nums1": [1, 3, 5, 7, 9], "nums2": [3, 5, 100]},
            {"nums1": [1, 2, 3, 4, 5], "nums2": [6, 7, 8, 9, 10]},
        ],
        "hidden": [
            {"nums1": [5], "nums2": [5]},
            {"nums1": [1], "nums2": [2]},
            {"nums1": [1, 4, 5, 8, 9, 11, 19], "nums2": [2, 3, 4, 11, 12]},
            {"nums1": [10, 20, 30], "nums2": [10, 20, 30]},
            {"nums1": [10000000 - 200 + i for i in range(200)], "nums2": [10000000 - 150 + i for i in range(150)]},
            {"nums1": [1, 10000000], "nums2": [9999999, 10000000]},
            {"nums1": [2, 5, 6, 10, 15, 20], "nums2": [1, 5, 7, 8, 15, 18, 25]},
            {"nums1": _rand_strict_inc(5301, 1500, 1, 4), "nums2": _rand_strict_inc(5302, 1500, 1, 4)},
            {"nums1": [10000000 - 1200 + i for i in range(1200)], "nums2": [10000000 - 1100 + 2 * i for i in range(550)]},
        ],
    },
    # ------------------------------------------------------------------
    # 54-72: Partition Pointers
    # ------------------------------------------------------------------
    {
        "slug": "54-partition-array-according-to-given-pivot",
        "title": "Partition Array According to Given Pivot",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given a 0-indexed integer array `nums` and an integer `pivot`. Rearrange `nums` such that the following "
            "conditions are satisfied:\n"
            "- Every element less than `pivot` appears before every element greater than `pivot`.\n"
            "- Every element equal to `pivot` appears in between the elements less than and greater than `pivot`.\n"
            "- The relative order of the elements less than `pivot` and the elements greater than `pivot` is maintained.\n\n"
            "Return the rearranged array."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^6 <= nums[i] <= 10^6",
            "`pivot` equals to an element of `nums`.",
        ],
        "hints": [
            "Allocate a result array pre-filled with `pivot`, and maintain two write pointers: `left` starting at `0` and `right` starting at `n - 1`.",
            "Scan `nums` simultaneously from left-to-right (placing values `< pivot` at `left++`) and right-to-left (placing values `> pivot` at `right--`) to preserve relative order in a single pass.",
        ],
        "explanations": [
            "Elements < 10 are [9, 5, 3], elements == 10 are [10, 10], and elements > 10 are [12, 14], preserving relative order.",
            "Elements < 2 are [-3], elements == 2 are [2], and elements > 2 are [4, 3].",
            "All elements equal the pivot 5, so the array remains [5, 5, 5].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "pivotArray",
        "params": [("nums", "int[]"), ("pivot", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [pivot] * n
        left = 0
        right = n - 1
        for i in range(n):
            if nums[i] < pivot:
                res[left] = nums[i]
                left += 1
            j = n - 1 - i
            if nums[j] > pivot:
                res[right] = nums[j]
                right -= 1
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, pivot);
        int left = 0;
        int right = n - 1;
        for (int i = 0; i < n; i++) {
            if (nums[i] < pivot) {
                res[left++] = nums[i];
            }
            int j = n - 1 - i;
            if (nums[j] > pivot) {
                res[right--] = nums[j];
            }
        }
        return res;""",
        "visible": [
            {"nums": [9, 12, 5, 10, 14, 3, 10], "pivot": 10},
            {"nums": [-3, 4, 3, 2], "pivot": 2},
            {"nums": [5, 5, 5], "pivot": 5},
        ],
        "hidden": [
            {"nums": [0], "pivot": 0},
            {"nums": [10, 9, 8, 7, 6], "pivot": 6},
            {"nums": [10, 9, 8, 7, 6], "pivot": 10},
            {"nums": [-1000000, 1000000, 0, -5, 5, 0], "pivot": 0},
            {"nums": [1, 2, 3, 4, 5], "pivot": 3},
            {"nums": [5, 1, 5, 2, 5, 8, 5, 3], "pivot": 5},
            {"nums": [-10, -20, -30, -5, -15], "pivot": -15},
            {"nums": _rand_ints(5401, 1000, -100, 100) + [0], "pivot": 0},
            {"nums": _rand_ints(5402, 2000, -1000000, 1000000) + [42], "pivot": 42},
        ],
    },
    {
        "slug": "55-rearrange-array-elements-by-sign",
        "title": "Rearrange Array Elements by Sign",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given a 0-indexed integer array `nums` of **even** length consisting of an equal number of positive "
            "and negative integers.\n\n"
            "Rearrange the elements of `nums` so that the resulting array satisfies:\n"
            "- Every consecutive pair of integers has opposite signs.\n"
            "- For all integers with the same sign, their relative order in `nums` is preserved.\n"
            "- The rearranged array begins with a positive integer.\n\n"
            "Return the rearranged array."
        ),
        "cons": [
            "2 <= nums.length <= 2 * 10^5",
            "`nums.length` is even.",
            "1 <= |nums[i]| <= 10^5",
            "`nums` consists of an equal number of positive and negative integers.",
        ],
        "hints": [
            "Positive integers must occupy even indices (`0, 2, 4, ...`) and negative integers must occupy odd indices (`1, 3, 5, ...`).",
            "Maintain two partition write pointers `pos = 0` and `neg = 1` advancing by `2` as you scan `nums` once.",
        ],
        "explanations": [
            "Positives in order are [3, 1, 2] and negatives in order are [-2, -5, -4], interleaving to [3, -2, 1, -5, 2, -4].",
            "Starting with the positive value 1 followed by -1 gives [1, -1].",
            "Positives [4, 2] and negatives [-1, -3] interleave to [4, -1, 2, -3].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "rearrangeArray",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        res = [0] * len(nums)
        pos = 0
        neg = 1
        for x in nums:
            if x > 0:
                res[pos] = x
                pos += 2
            else:
                res[neg] = x
                neg += 2
        return res""",
        "java": """        int[] res = new int[nums.length];
        int pos = 0;
        int neg = 1;
        for (int x : nums) {
            if (x > 0) {
                res[pos] = x;
                pos += 2;
            } else {
                res[neg] = x;
                neg += 2;
            }
        }
        return res;""",
        "visible": [
            {"nums": [3, 1, -2, -5, 2, -4]},
            {"nums": [-1, 1]},
            {"nums": [-1, -3, 4, 2]},
        ],
        "hidden": [
            {"nums": [1, -1]},
            {"nums": [1, 2, 3, -1, -2, -3]},
            {"nums": [-1, -2, -3, 1, 2, 3]},
            {"nums": [100000, -100000, 99999, -99999]},
            {"nums": [5, -5, 5, -5, 5, -5]},
            {"nums": [-9, 8, -7, 6, -5, 4, -3, 2]},
            {"nums": [28, -41, 22, -8, -37, 46, 35, -9, 18, -6, 19, -26, -37, -10, -9, 15, 14, 31]},
            {"nums": _rand_balanced_signs(5501, 500)},
            {"nums": _rand_balanced_signs(5502, 1200)},
        ],
    },
    {
        "slug": "56-apply-operations-to-an-array",
        "title": "Apply Operations to an Array",
        "difficulty": "Easy",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Microsoft", "Adobe"],
        "desc": (
            "You are given a 0-indexed array `nums` of size `n` consisting of **non-negative** integers.\n\n"
            "Apply `n - 1` operations sequentially for `i = 0, 1, ..., n - 2`: if `nums[i] == nums[i + 1]`, "
            "multiply `nums[i]` by `2` and set `nums[i + 1]` to `0`; otherwise skip this operation.\n\n"
            "After performing all operations, shift all `0`s to the end of the array while preserving the relative order "
            "of the non-zero elements, and return the resulting array."
        ),
        "cons": [
            "2 <= nums.length <= 2000",
            "0 <= nums[i] <= 1000",
        ],
        "hints": [
            "Perform the adjacent doubling pass from index `0` to `n - 2` first.",
            "Then use a trailing write pointer `w = 0` to compact all non-zero values to the front and fill the remainder with zeros in `O(1)` extra space.",
        ],
        "explanations": [
            "Operations merge index (1,2) into [4,0] and (3,4) into [2,0], yielding [1,4,0,2,0,0], which compacts to [1,4,2,0,0,0].",
            "No adjacent elements are equal; shifting 0 to the end gives [1, 0].",
            "Index (0,1) merges to [4, 0] and index (2,3) merges to [4, 0], compacting to [4, 4, 0, 0].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "applyOperations",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        for i in range(n - 1):
            if nums[i] == nums[i + 1]:
                nums[i] *= 2
                nums[i + 1] = 0
        w = 0
        for i in range(n):
            if nums[i] != 0:
                if i != w:
                    nums[w], nums[i] = nums[i], nums[w]
                w += 1
        return nums""",
        "java": """        int n = nums.length;
        for (int i = 0; i < n - 1; i++) {
            if (nums[i] == nums[i + 1]) {
                nums[i] *= 2;
                nums[i + 1] = 0;
            }
        }
        int w = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] != 0) {
                if (i != w) {
                    int tmp = nums[w];
                    nums[w] = nums[i];
                    nums[i] = tmp;
                }
                w++;
            }
        }
        return nums;""",
        "visible": [
            {"nums": [1, 2, 2, 1, 1, 0]},
            {"nums": [0, 1]},
            {"nums": [2, 2, 2, 2]},
        ],
        "hidden": [
            {"nums": [0, 0]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [847, 847, 0, 0, 0, 399, 416, 416, 879, 879, 206, 206, 206, 272]},
            {"nums": [1000, 1000, 1000, 0, 1000, 1000]},
            {"nums": [0, 0, 1, 1, 2, 2, 2, 0, 3]},
            {"nums": _rand_ints(5601, 500, 0, 5)},
            {"nums": _rand_ints(5602, 2000, 0, 20)},
        ],
    },
    {
        "slug": "57-duplicate-zeros",
        "title": "Duplicate Zeros",
        "difficulty": "Easy",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Meta", "Microsoft"],
        "desc": (
            "Given a fixed-length integer array `arr`, duplicate each occurrence of zero, shifting the remaining elements "
            "to the right. Elements beyond the original length of the array are discarded.\n\n"
            "Modify the array accordingly (ideally in-place in `O(1)` extra space) and return the resulting `int[]` of the same length."
        ),
        "cons": [
            "1 <= arr.length <= 10^4",
            "0 <= arr[i] <= 9",
        ],
        "hints": [
            "First count how many zeros will be duplicated before the shifted array overflows its original length, watching carefully for a zero that lands on the very last slot and cannot be duplicated.",
            "Then iterate backward from the last surviving element, writing each value to `i + dups` (and writing zeros twice while decrementing `dups`).",
        ],
        "explanations": [
            "Duplicating the zeros at indices 1 and 4 shifts elements right and truncates past length 8 to [1, 0, 0, 2, 3, 0, 0, 4].",
            "There are no zeros in [1, 2, 3], so the array is unchanged.",
            "The third zero lands on the last index and is not duplicated, yielding [8, 4, 5, 0, 0, 0, 0, 0].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "duplicateZeros",
        "params": [("arr", "int[]")],
        "ret": "int[]",
        "py": """        n = len(arr)
        dups = 0
        length = n - 1
        left = 0
        while left <= length - dups:
            if arr[left] == 0:
                if left == length - dups:
                    arr[length] = 0
                    length -= 1
                    break
                dups += 1
            left += 1
        last = length - dups
        for i in range(last, -1, -1):
            if arr[i] == 0:
                arr[i + dups] = 0
                dups -= 1
                arr[i + dups] = 0
            else:
                arr[i + dups] = arr[i]
        return arr""",
        "java": """        int n = arr.length;
        int dups = 0;
        int length = n - 1;
        for (int left = 0; left <= length - dups; left++) {
            if (arr[left] == 0) {
                if (left == length - dups) {
                    arr[length] = 0;
                    length--;
                    break;
                }
                dups++;
            }
        }
        int last = length - dups;
        for (int i = last; i >= 0; i--) {
            if (arr[i] == 0) {
                arr[i + dups] = 0;
                dups--;
                arr[i + dups] = 0;
            } else {
                arr[i + dups] = arr[i];
            }
        }
        return arr;""",
        "visible": [
            {"arr": [1, 0, 2, 3, 0, 4, 5, 0]},
            {"arr": [1, 2, 3]},
            {"arr": [8, 4, 5, 0, 0, 0, 0, 7]},
        ],
        "hidden": [
            {"arr": [0]},
            {"arr": [5]},
            {"arr": [0, 0, 0, 0]},
            {"arr": [0, 1, 7, 6, 0, 2, 0, 7]},
            {"arr": [1, 5, 2, 0, 6, 8, 0, 6, 0]},
            {"arr": [0, 0, 1]},
            {"arr": [1, 0, 0]},
            {"arr": _rand_ints(5701, 1000, 0, 4)},
            {"arr": _rand_ints(5702, 2500, 0, 9)},
        ],
    },
    {
        "slug": "58-remove-duplicates-from-sorted-array-ii",
        "title": "Remove Duplicates from Sorted Array II",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Meta", "Amazon", "Microsoft", "Apple"],
        "desc": (
            "Given an integer array `nums` sorted in **non-decreasing order**, remove some duplicates **in-place** such that "
            "each unique element appears **at most twice**. The relative order of the elements must be kept the same.\n\n"
            "Place the result in the first `k` slots of `nums` and return `k`. Elements beyond the first `k` slots do not matter.\n\n"
            "The judge verifies your solution by inspecting the first `k` elements of `nums`."
        ),
        "cons": [
            "1 <= nums.length <= 3 * 10^4",
            "-10^4 <= nums[i] <= 10^4",
            "`nums` is sorted in non-decreasing order.",
        ],
        "hints": [
            "Maintain a write pointer `k` for the next valid position in `nums`.",
            "Because the array is sorted, the current value `x` can be kept if and only if `k < 2` or `x != nums[k - 2]`.",
        ],
        "explanations": [
            "Keeping at most two of each value gives k = 5 with prefix [1, 1, 2, 2, 3].",
            "Keeping at most two of each value gives k = 7 with prefix [0, 0, 1, 1, 2, 3, 3].",
            "All elements are 5, so keeping at most two yields k = 2 with prefix [5, 5].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "removeDuplicates",
        "params": [("nums", "int[]")],
        "ret": "int",
        "output": {"mode": "prefix", "param": "nums"},
        "py": """        k = 0
        for x in nums:
            if k < 2 or x != nums[k - 2]:
                nums[k] = x
                k += 1
        return k""",
        "java": """        int k = 0;
        for (int x : nums) {
            if (k < 2 || x != nums[k - 2]) {
                nums[k++] = x;
            }
        }
        return k;""",
        "visible": [
            {"nums": [1, 1, 1, 2, 2, 3]},
            {"nums": [0, 0, 1, 1, 1, 1, 2, 3, 3]},
            {"nums": [5, 5, 5, 5]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [-10000, -10000]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-3, -3, -3, -1, -1, 0, 0, 0, 0, 2, 2, 2]},
            {"nums": [1, 1, 2, 2, 3, 3]},
            {"nums": [0, 0, 0, 1, 1, 1, 2, 2, 2]},
            {"nums": [-5, -5, -5, -5, -5, 10000, 10000, 10000]},
            {"nums": _rand_sorted_asc(5801, 1000, -50, 50)},
            {"nums": _rand_sorted_asc(5802, 2500, -200, 200)},
        ],
    },
    {
        "slug": "59-sort-transformed-array",
        "title": "Sort Transformed Array",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "LinkedIn", "Meta"],
        "desc": (
            "Given a sorted integer array `nums` (in non-decreasing order) and three integers `a`, `b`, and `c`, "
            "apply the quadratic function `f(x) = a * x^2 + b * x + c` to every element `x` in `nums`.\n\n"
            "Return the resulting array sorted in **non-decreasing order** in `O(n)` time."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "-100 <= nums[i], a, b, c <= 100",
            "`nums` is sorted in non-decreasing order.",
        ],
        "hints": [
            "A parabola `a*x^2 + b*x + c` has its largest values at the two ends when `a >= 0` and its smallest values at the two ends when `a < 0`.",
            "Use converging pointers `left = 0` and `right = n - 1`: fill the output from back to front if `a >= 0`, or from front to back if `a < 0`.",
        ],
        "explanations": [
            "Applying f(x) = x^2 + 3x + 5 to [-4, -2, 2, 4] gives [9, 3, 15, 33], which sorts to [3, 9, 15, 33].",
            "Applying f(x) = -x^2 + 3x + 5 gives [-23, -5, 7, 1], which sorts to [-23, -5, 1, 7].",
            "With a = 0 and b = -2, f(x) = -2x + 1 reverses the sorted order of [-3, 0, 2] into [-3, 1, 7].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sortTransformedArray",
        "params": [("nums", "int[]"), ("a", "int"), ("b", "int"), ("c", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [0] * n
        left = 0
        right = n - 1
        idx = n - 1 if a >= 0 else 0
        while left <= right:
            lv = a * nums[left] * nums[left] + b * nums[left] + c
            rv = a * nums[right] * nums[right] + b * nums[right] + c
            if a >= 0:
                if lv >= rv:
                    res[idx] = lv
                    left += 1
                else:
                    res[idx] = rv
                    right -= 1
                idx -= 1
            else:
                if lv <= rv:
                    res[idx] = lv
                    left += 1
                else:
                    res[idx] = rv
                    right -= 1
                idx += 1
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        int left = 0;
        int right = n - 1;
        int idx = a >= 0 ? n - 1 : 0;
        while (left <= right) {
            int x1 = nums[left];
            int x2 = nums[right];
            int lv = a * x1 * x1 + b * x1 + c;
            int rv = a * x2 * x2 + b * x2 + c;
            if (a >= 0) {
                if (lv >= rv) {
                    res[idx--] = lv;
                    left++;
                } else {
                    res[idx--] = rv;
                    right--;
                }
            } else {
                if (lv <= rv) {
                    res[idx++] = lv;
                    left++;
                } else {
                    res[idx++] = rv;
                    right--;
                }
            }
        }
        return res;""",
        "visible": [
            {"nums": [-4, -2, 2, 4], "a": 1, "b": 3, "c": 5},
            {"nums": [-4, -2, 2, 4], "a": -1, "b": 3, "c": 5},
            {"nums": [-3, 0, 2], "a": 0, "b": -2, "c": 1},
        ],
        "hidden": [
            {"nums": [5], "a": 2, "b": -3, "c": 7},
            {"nums": [-5, -1, 0, 3, 8], "a": 0, "b": 0, "c": 42},
            {"nums": [-5, -1, 0, 3, 8], "a": 0, "b": 4, "c": -10},
            {"nums": [-100, 0, 100], "a": 100, "b": 100, "c": 100},
            {"nums": [-100, 0, 100], "a": -100, "b": -100, "c": -100},
            {"nums": [-3, -3, -3, 3, 3], "a": 1, "b": 0, "c": 0},
            {"nums": [-10, -5, -2, -1, 0, 1, 2, 5, 10], "a": -3, "b": 6, "c": -2},
            {"nums": _rand_sorted_asc(5901, 1000, -100, 100), "a": 5, "b": -17, "c": 9},
            {"nums": _rand_sorted_asc(5902, 2000, -100, 100), "a": -7, "b": 13, "c": -4},
        ],
    },
    {
        "slug": "60-separate-black-and-white-balls",
        "title": "Separate Black and White Balls",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "There are `n` balls on a table, each colored black (`'1'`) or white (`'0'`), represented by a 0-indexed binary "
            "string `s` of length `n`.\n\n"
            "In one step, you can choose two **adjacent** balls and swap them.\n\n"
            "Return the minimum number of steps required to group all white balls (`'0'`) on the left and all black balls (`'1'`) on the right."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "`s[i]` is either `'0'` or `'1'`.",
        ],
        "hints": [
            "Maintain a partition pointer `white_pos` marking the target slot for the next `'0'` encountered while scanning left to right.",
            "Every `'0'` at index `i` must move left across `i - white_pos` black balls (`'1'`), contributing `i - white_pos` swaps; accumulate using a 64-bit integer.",
        ],
        "explanations": [
            "Swap indices (0, 1) to turn \"101\" into \"011\" in 1 step.",
            "Move the single `'1'` at index 0 right past both `'0'`s to form \"001\" in 2 adjacent swaps.",
            "The string \"0111\" already has all `'0'`s on the left and `'1'`s on the right, requiring 0 steps.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumSteps",
        "params": [("s", "String")],
        "ret": "long",
        "py": """        swaps = 0
        white_pos = 0
        for i, ch in enumerate(s):
            if ch == "0":
                swaps += i - white_pos
                white_pos += 1
        return swaps""",
        "java": """        long swaps = 0;
        int whitePos = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '0') {
                swaps += i - whitePos;
                whitePos++;
            }
        }
        return swaps;""",
        "visible": [
            {"s": "101"},
            {"s": "100"},
            {"s": "0111"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "1"},
            {"s": "00000"},
            {"s": "11111"},
            {"s": "11110000"},
            {"s": "1010101010"},
            {"s": "0011001100"},
            {"s": _rand_bin_str(6001, 2000, 0.5)},
            {"s": "1" * 3000 + "0" * 3000},
        ],
    },
    {
        "slug": "61-minimum-swaps-to-group-all-ones-together",
        "title": "Minimum Swaps to Group All 1s Together",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Microsoft", "Meta"],
        "desc": (
            "Given a binary array `data`, return the minimum number of swaps required to group all `1`s present in the array "
            "together in **any** contiguous subarray. In one swap, you may exchange the elements at any two indices (not necessarily adjacent)."
        ),
        "cons": [
            "1 <= data.length <= 10^5",
            "`data[i]` is either `0` or `1`.",
        ],
        "hints": [
            "Let `ones` be the total count of `1`s in `data`; the final contiguous block of `1`s must occupy some window of length `ones`.",
            "Slide two pointers `left` and `right` maintaining a window of size `ones` to find the maximum number of `1`s already inside any window; the answer is `ones - max_ones`.",
        ],
        "explanations": [
            "There are 3 ones; placing them at indices [0..2] needs 1 swap (swapping index 1 and index 4).",
            "There is only 1 one, so it is already grouped with 0 swaps.",
            "There are 6 ones in total, and the best contiguous window of length 6 already contains 3 ones, so 6 - 3 = 3 swaps are needed.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minSwaps",
        "params": [("data", "int[]")],
        "ret": "int",
        "py": """        ones = sum(data)
        if ones <= 1:
            return 0
        curr = 0
        best = 0
        left = 0
        for right, val in enumerate(data):
            curr += val
            if right - left + 1 > ones:
                curr -= data[left]
                left += 1
            if right - left + 1 == ones and curr > best:
                best = curr
        return ones - best""",
        "java": """        int ones = 0;
        for (int v : data) {
            ones += v;
        }
        if (ones <= 1) {
            return 0;
        }
        int curr = 0;
        int best = 0;
        int left = 0;
        for (int right = 0; right < data.length; right++) {
            curr += data[right];
            if (right - left + 1 > ones) {
                curr -= data[left++];
            }
            if (right - left + 1 == ones && curr > best) {
                best = curr;
            }
        }
        return ones - best;""",
        "visible": [
            {"data": [1, 0, 1, 0, 1]},
            {"data": [0, 0, 0, 1, 0]},
            {"data": [1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1]},
        ],
        "hidden": [
            {"data": [0]},
            {"data": [1]},
            {"data": [0, 0, 0, 0]},
            {"data": [1, 1, 1, 1]},
            {"data": [1, 1, 0, 0, 0, 1, 1]},
            {"data": [0, 1, 1, 1, 0, 0]},
            {"data": [1, 0, 0, 0, 0, 0, 1]},
            {"data": _rand_bin_arr(6101, 1500, 0.35)},
            {"data": _rand_bin_arr(6102, 3000, 0.6)},
        ],
    },
    {
        "slug": "62-minimum-adjacent-swaps-to-make-palindrome",
        "title": "Minimum Number of Moves to Make Palindrome",
        "difficulty": "Hard",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given a string `s` consisting only of lowercase English letters. In one **move**, you can select any "
            "two **adjacent** characters of `s` and swap them.\n\n"
            "Return the **minimum** number of moves needed to make `s` a palindrome. It is guaranteed that `s` can always "
            "be rearranged into a palindrome."
        ),
        "cons": [
            "1 <= s.length <= 2000",
            "`s` consists only of lowercase English letters.",
            "`s` can be converted to a palindrome using a finite number of moves.",
        ],
        "hints": [
            "Use two pointers `left = 0` and `right = n - 1` to match characters from the outside in. For `s[left]`, greedily search leftward from `right` for its nearest matching character `k`.",
            "If `k > left`, bubble `s[k]` right to position `right` and advance both pointers; if `k == left`, `s[left]` is the unique center character, so swap `s[left]` with `s[left + 1]` and retry.",
        ],
        "explanations": [
            "Swapping the last two characters turns \"aabb\" into \"abab\", and swapping indices (1, 2) produces \"abba\" in 2 moves.",
            "In \"letelt\", 2 adjacent swaps transform it into the palindrome \"lettel\".",
            "\"racecar\" is already a palindrome, so 0 moves are needed.",
        ],
        "time": "O(n^2)",
        "space": "O(n)",
        "method": "minMovesToMakePalindrome",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        a = list(s)
        left = 0
        right = len(a) - 1
        moves = 0
        while left < right:
            k = right
            while k > left and a[k] != a[left]:
                k -= 1
            if k == left:
                a[left], a[left + 1] = a[left + 1], a[left]
                moves += 1
            else:
                while k < right:
                    a[k], a[k + 1] = a[k + 1], a[k]
                    k += 1
                    moves += 1
                left += 1
                right -= 1
        return moves""",
        "java": """        char[] a = s.toCharArray();
        int left = 0;
        int right = a.length - 1;
        int moves = 0;
        while (left < right) {
            int k = right;
            while (k > left && a[k] != a[left]) {
                k--;
            }
            if (k == left) {
                char tmp = a[left];
                a[left] = a[left + 1];
                a[left + 1] = tmp;
                moves++;
            } else {
                while (k < right) {
                    char tmp = a[k];
                    a[k] = a[k + 1];
                    a[k + 1] = tmp;
                    k++;
                    moves++;
                }
                left++;
                right--;
            }
        }
        return moves;""",
        "visible": [
            {"s": "aabb"},
            {"s": "letelt"},
            {"s": "racecar"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "abbcc"},
            {"s": "scpcyxprxxsjyjrww"},
            {"s": "abcdefggfedcba"},
            {"s": "aaabbbbcccc"},
            {"s": "zzzzzza"},
            {"s": _rand_pal_rearrangeable(6201, 100, "abcdefgh", True)},
            {"s": _rand_pal_rearrangeable(6202, 200, "abcdefghijklmnopqrstuvwxyz", False)},
        ],
    },
    {
        "slug": "63-minimum-time-to-make-rope-colorful",
        "title": "Minimum Time to Make Rope Colorful",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Microsoft", "Amazon", "Meta"],
        "desc": (
            "Alice has `n` balloons arranged on a rope, represented by a 0-indexed string `colors` where `colors[i]` is "
            "the color of the `i`-th balloon. Removing the `i`-th balloon takes `neededTime[i]` seconds.\n\n"
            "Alice wants the rope to be **colorful**, meaning no two consecutive balloons have the same color.\n\n"
            "Return the **minimum** total time needed to make the rope colorful."
        ),
        "cons": [
            "1 <= colors.length == neededTime.length <= 10^5",
            "1 <= neededTime[i] <= 10^4",
            "`colors` contains only lowercase English letters.",
        ],
        "hints": [
            "Partition the rope into maximal contiguous runs of identical colors using two pointers `i` and `j`.",
            "In each same-color run, you must remove every balloon except one; keeping the balloon with the maximum `neededTime` minimizes removal cost (`run_sum - run_max`).",
        ],
        "explanations": [
            "Only indices 2 and 3 share a color ('a') with times 3 and 4; removing index 2 costs 3.",
            "No two adjacent balloons share a color, so 0 time is needed.",
            "The first run \"aa\" costs min(1, 2) = 1 and the last run \"aa\" costs min(4, 1) = 1, totaling 2.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minCost",
        "params": [("colors", "String"), ("neededTime", "int[]")],
        "ret": "int",
        "py": """        n = len(colors)
        total = 0
        i = 0
        while i < n:
            j = i
            run_sum = 0
            run_max = 0
            while j < n and colors[j] == colors[i]:
                t = neededTime[j]
                run_sum += t
                if t > run_max:
                    run_max = t
                j += 1
            total += run_sum - run_max
            i = j
        return total""",
        "java": """        int n = colors.length();
        int total = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            int runSum = 0;
            int runMax = 0;
            char c = colors.charAt(i);
            while (j < n && colors.charAt(j) == c) {
                int t = neededTime[j];
                runSum += t;
                if (t > runMax) {
                    runMax = t;
                }
                j++;
            }
            total += runSum - runMax;
            i = j;
        }
        return total;""",
        "visible": [
            {"colors": "abaac", "neededTime": [1, 2, 3, 4, 5]},
            {"colors": "abc", "neededTime": [1, 2, 3]},
            {"colors": "aabaa", "neededTime": [1, 2, 3, 4, 1]},
        ],
        "hidden": [
            {"colors": "a", "neededTime": [10]},
            {"colors": "aaaaa", "neededTime": [5, 5, 5, 5, 5]},
            {"colors": "bbbaaa", "neededTime": [4, 9, 3, 8, 8, 9]},
            {"colors": "aaaa", "neededTime": [10000, 10000, 10000, 10000]},
            {"colors": "abababab", "neededTime": [10, 20, 30, 40, 50, 60, 70, 80]},
            {"colors": "aaabbbccc", "neededTime": [1, 10, 2, 3, 20, 4, 5, 30, 6]},
            {"colors": "zzxzz", "neededTime": [100, 1, 50, 2, 200]},
            {"colors": _rand_str(6301, 1000, "abc"), "neededTime": _rand_ints(6302, 1000, 1, 10000)},
            {"colors": _rand_str(6303, 2500, "ab"), "neededTime": _rand_ints(6304, 2500, 1, 10000)},
        ],
    },
    {
        "slug": "64-number-of-ways-to-split-a-string",
        "title": "Number of Ways to Split a String",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Given a binary string `s`, you can split `s` into 3 **non-empty** contiguous substrings `s1`, `s2`, `s3` "
            "such that `s1 + s2 + s3 == s`.\n\n"
            "Return the number of ways `s` can be split so that the number of `'1'` characters is the same in `s1`, `s2`, and `s3`. "
            "Since the answer may be large, return it modulo `10^9 + 7`."
        ),
        "cons": [
            "3 <= s.length <= 10^5",
            "`s[i]` is either `'0'` or `'1'`.",
        ],
        "hints": [
            "If the total count of `'1'`s is not divisible by 3, no valid split exists; if it is `0`, any 2 of the `n - 1` gaps can be chosen: `(n - 1) * (n - 2) / 2`.",
            "Otherwise let `target = ones / 3`: count how many positions have prefix `'1'`-count equal to `target` (`ways1`) and equal to `2 * target` (`ways2`), then multiply `ways1 * ways2` modulo `10^9 + 7`.",
        ],
        "explanations": [
            "There are 4 valid splits with one `'1'` each: \"1|010|1\", \"1|01|01\", \"10|10|1\", and \"10|1|01\".",
            "There are two `'1'`s, which is not divisible by 3, so 0 valid splits exist.",
            "With all zeros, choosing any 2 of the 3 gaps yields 3 valid splits: \"0|0|00\", \"0|00|0\", and \"00|0|0\".",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numWays",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        MOD = 10**9 + 7
        n = len(s)
        ones = s.count("1")
        if ones % 3 != 0:
            return 0
        if ones == 0:
            return ((n - 1) * (n - 2) // 2) % MOD
        target = ones // 3
        count = 0
        ways1 = 0
        ways2 = 0
        for ch in s:
            if ch == "1":
                count += 1
            if count == target:
                ways1 += 1
            elif count == 2 * target:
                ways2 += 1
        return (ways1 * ways2) % MOD""",
        "java": """        long MOD = 1_000_000_007L;
        int n = s.length();
        int ones = 0;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') {
                ones++;
            }
        }
        if (ones % 3 != 0) {
            return 0;
        }
        if (ones == 0) {
            return (int) ((((long) (n - 1) * (n - 2)) / 2) % MOD);
        }
        int target = ones / 3;
        int count = 0;
        long ways1 = 0;
        long ways2 = 0;
        for (int i = 0; i < n; i++) {
            if (s.charAt(i) == '1') {
                count++;
            }
            if (count == target) {
                ways1++;
            } else if (count == 2 * target) {
                ways2++;
            }
        }
        return (int) ((ways1 * ways2) % MOD);""",
        "visible": [
            {"s": "10101"},
            {"s": "1001"},
            {"s": "0000"},
        ],
        "hidden": [
            {"s": "000"},
            {"s": "111"},
            {"s": "1111"},
            {"s": "00100100100"},
            {"s": "10000100001"},
            {"s": "1100110011"},
            {"s": "0" * 5000},
            {"s": "1" + "0" * 1500 + "1" + "0" * 1500 + "1"},
            {"s": ("10010" * 600)},
        ],
    },
    {
        "slug": "65-ways-to-split-array-into-three-subarrays",
        "title": "Ways to Split Array Into Three Subarrays",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "A split of an integer array `nums` is **good** if:\n"
            "- The array is split into three **non-empty** contiguous subarrays named `left`, `mid`, and `right` from left to right.\n"
            "- `sum(left) <= sum(mid) <= sum(right)`.\n\n"
            "Given a non-negative integer array `nums`, return the number of **good** ways to split `nums`, modulo `10^9 + 7`."
        ),
        "cons": [
            "3 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Compute prefix sums `pref` so that for cut positions `1 <= i < j <= n - 1`, the conditions become `pref[j] >= 2 * pref[i]` and `2 * pref[j] <= total + pref[i]`.",
            "Because all elements are non-negative, both bounds on `pref[j]` are non-decreasing as `i` moves right, so two pointers `j_min` and `j_max` track the valid range of `j` in `O(n)` total time.",
        ],
        "explanations": [
            "The only good split is [1] | [1] | [1].",
            "There are 3 good splits: [1] | [2] | [2,2,5,0], [1] | [2,2] | [2,5,0], and [1,2] | [2,2] | [5,0].",
            "No split satisfies sum(left) <= sum(mid) <= sum(right), so return 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "waysToSplit",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        MOD = 10**9 + 7
        n = len(nums)
        pref = [0] * (n + 1)
        for idx, x in enumerate(nums):
            pref[idx + 1] = pref[idx] + x
        total = pref[n]
        ans = 0
        j_min = 2
        j_max = 2
        for i in range(1, n - 1):
            if j_min < i + 1:
                j_min = i + 1
            while j_min <= n - 1 and pref[j_min] < 2 * pref[i]:
                j_min += 1
            if j_max < j_min:
                j_max = j_min
            while j_max <= n - 1 and 2 * pref[j_max] <= total + pref[i]:
                j_max += 1
            ans = (ans + j_max - j_min) % MOD
        return ans""",
        "java": """        long MOD = 1_000_000_007L;
        int n = nums.length;
        long[] pref = new long[n + 1];
        for (int i = 0; i < n; i++) {
            pref[i + 1] = pref[i] + nums[i];
        }
        long total = pref[n];
        long ans = 0;
        int jMin = 2;
        int jMax = 2;
        for (int i = 1; i <= n - 2; i++) {
            if (jMin < i + 1) {
                jMin = i + 1;
            }
            while (jMin <= n - 1 && pref[jMin] < 2 * pref[i]) {
                jMin++;
            }
            if (jMax < jMin) {
                jMax = jMin;
            }
            while (jMax <= n - 1 && 2 * pref[jMax] <= total + pref[i]) {
                jMax++;
            }
            ans = (ans + jMax - jMin) % MOD;
        }
        return (int) ans;""",
        "visible": [
            {"nums": [1, 1, 1]},
            {"nums": [1, 2, 2, 2, 5, 0]},
            {"nums": [3, 2, 1]},
        ],
        "hidden": [
            {"nums": [0, 0, 0]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [10000, 10000, 10000]},
            {"nums": [0, 3, 3]},
            {"nums": [5, 0, 0, 5, 5]},
            {"nums": [1, 1, 1, 1, 1, 1, 1]},
            {"nums": [2, 8, 10, 0, 2]},
            {"nums": _rand_ints(6501, 1000, 0, 100)},
            {"nums": _rand_ints(6502, 2500, 0, 10000)},
        ],
    },
    {
        "slug": "66-three-equal-parts",
        "title": "Three Equal Parts",
        "difficulty": "Hard",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "You are given a binary array `arr` consisting of `0`s and `1`s. Divide the array into **3 non-empty parts** "
            "`arr[0..i]`, `arr[i+1..j-1]`, and `arr[j..n-1]` (with `0 <= i` and `i + 1 < j < n`) such that all three parts "
            "represent the **same binary value** (ignoring leading zeros).\n\n"
            "Return `[i, j]` if such a split exists, or `[-1, -1]` if it is impossible. If all elements in `arr` are `0` "
            "(so multiple splits are valid), return `[0, 2]`."
        ),
        "cons": [
            "3 <= arr.length <= 3 * 10^4",
            "`arr[k]` is `0` or `1`.",
        ],
        "hints": [
            "Every part must contain the exact same number of `1`s (`ones / 3`), and the third part fixes the exact bit pattern including all trailing zeros.",
            "Place three pointers at the first `1` of each part (`p1`, `p2`, `p3`) and advance all three simultaneously until `p3` reaches `n`; if every bit matches, return `[p1 - 1, p2]`.",
        ],
        "explanations": [
            "Splitting at [0, 3] produces [1], [0, 1], and [0, 1], all equal to binary 1.",
            "There are four 1s in the array, which cannot be divided evenly among 3 parts, so return [-1, -1].",
            "Splitting at [0, 2] produces [1], [1], and [0, 0, 1], all equal to binary 1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "threeEqualParts",
        "params": [("arr", "int[]")],
        "ret": "int[]",
        "py": """        n = len(arr)
        ones = sum(arr)
        if ones == 0:
            return [0, 2]
        if ones % 3 != 0:
            return [-1, -1]
        k = ones // 3
        p1 = p2 = p3 = -1
        seen = 0
        for idx, v in enumerate(arr):
            if v == 1:
                seen += 1
                if seen == 1:
                    p1 = idx
                elif seen == k + 1:
                    p2 = idx
                elif seen == 2 * k + 1:
                    p3 = idx
        while p3 < n:
            if arr[p1] != arr[p3] or arr[p2] != arr[p3]:
                return [-1, -1]
            p1 += 1
            p2 += 1
            p3 += 1
        return [p1 - 1, p2]""",
        "java": """        int n = arr.length;
        int ones = 0;
        for (int v : arr) {
            ones += v;
        }
        if (ones == 0) {
            return new int[]{0, 2};
        }
        if (ones % 3 != 0) {
            return new int[]{-1, -1};
        }
        int k = ones / 3;
        int p1 = -1;
        int p2 = -1;
        int p3 = -1;
        int seen = 0;
        for (int i = 0; i < n; i++) {
            if (arr[i] == 1) {
                seen++;
                if (seen == 1) {
                    p1 = i;
                } else if (seen == k + 1) {
                    p2 = i;
                } else if (seen == 2 * k + 1) {
                    p3 = i;
                }
            }
        }
        while (p3 < n) {
            if (arr[p1] != arr[p3] || arr[p2] != arr[p3]) {
                return new int[]{-1, -1};
            }
            p1++;
            p2++;
            p3++;
        }
        return new int[]{p1 - 1, p2};""",
        "visible": [
            {"arr": [1, 0, 1, 0, 1]},
            {"arr": [1, 1, 0, 1, 1]},
            {"arr": [1, 1, 0, 0, 1]},
        ],
        "hidden": [
            {"arr": [0, 0, 0]},
            {"arr": [0, 0, 0, 0, 0]},
            {"arr": [1, 0, 1, 1, 0]},
            {"arr": [0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 1, 0]},
            {"arr": [1, 1, 1]},
            {"arr": [0, 0, 1, 0, 0, 1, 0, 0, 1, 0]},
            {"arr": [1, 0, 0, 1, 0, 1, 0, 0]},
            {"arr": _make_three_equal_parts(6601, 400, 15, 30, 50)},
            {"arr": _make_three_equal_parts(6602, 700, 0, 10, 5)[:-1] + [1]},
        ],
    },
    {
        "slug": "67-magical-string-ones-count",
        "title": "Magical String",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Meta", "Oracle"],
        "desc": (
            "A **magical string** `s` consists of only `'1'` and `'2'` and obeys the following rule: concatenating the lengths "
            "of contiguous runs of `'1'` and `'2'` in `s` generates the string `s` itself.\n\n"
            "The first few elements of `s` are `\"1221121221221121122...\"`. Grouping consecutive identical characters gives "
            "`\"1 22 11 2 1 22 1 22 11 2 11 22 ...\"`, whose run lengths are `1, 2, 2, 1, 1, 2, 1, 2, 2, ...` — reproducing `s`.\n\n"
            "Given an integer `n`, return the number of `'1'`s in the first `n` characters of the magical string `s`."
        ),
        "cons": [
            "1 <= n <= 10^5",
        ],
        "hints": [
            "Seed the sequence with `[1, 2, 2]` and use two pointers: a read pointer `head = 2` specifying the next run length, and a write pointer `tail = 3` appending the next run.",
            "Alternate the written digit between `1` and `2` (`num = 3 - num`) after each run, counting `'1'`s until `tail` reaches `n`.",
        ],
        "explanations": [
            "The first 6 characters are \"122112\", which contain three `'1'`s.",
            "The first 1 character is \"1\", which contains one `'1'`.",
            "The first 10 characters are \"1221121221\", which contain five `'1'`s.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "magicalString",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        if n <= 3:
            return 1
        s = [0] * (n + 1)
        s[0], s[1], s[2] = 1, 2, 2
        head = 2
        tail = 3
        num = 1
        ones = 1
        while tail < n:
            for _ in range(s[head]):
                s[tail] = num
                if num == 1 and tail < n:
                    ones += 1
                tail += 1
            num = 3 - num
            head += 1
        return ones""",
        "java": """        if (n <= 3) {
            return 1;
        }
        int[] s = new int[n + 1];
        s[0] = 1;
        s[1] = 2;
        s[2] = 2;
        int head = 2;
        int tail = 3;
        int num = 1;
        int ones = 1;
        while (tail < n) {
            for (int c = 0; c < s[head]; c++) {
                s[tail] = num;
                if (num == 1 && tail < n) {
                    ones++;
                }
                tail++;
            }
            num = 3 - num;
            head++;
        }
        return ones;""",
        "visible": [
            {"n": 6},
            {"n": 1},
            {"n": 10},
        ],
        "hidden": [
            {"n": 2},
            {"n": 3},
            {"n": 4},
            {"n": 5},
            {"n": 19},
            {"n": 100},
            {"n": 1000},
            {"n": 25000},
            {"n": 100000},
        ],
    },
    {
        "slug": "68-partition-array-into-disjoint-intervals",
        "title": "Partition Array into Disjoint Intervals",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "Given an integer array `nums`, partition it into two contiguous non-empty subarrays `left` and `right` such that:\n"
            "- Every element in `left` is less than or equal to every element in `right`.\n"
            "- `left` and `right` are both non-empty.\n"
            "- `left` has the **smallest** possible length.\n\n"
            "Return the length of `left` after such a partitioning. Test cases are generated such that a valid partition always exists."
        ),
        "cons": [
            "2 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^6",
            "There is guaranteed to be at least one valid partition.",
        ],
        "hints": [
            "Track `left_max` (the maximum inside the current `left` prefix), `curr_max` (the maximum seen so far), and `partition_idx`.",
            "Whenever `nums[i] < left_max`, element `i` must belong to `left`, so extend `partition_idx = i` and update `left_max = curr_max`.",
        ],
        "explanations": [
            "Partitioning into left = [5, 0, 3] (max 5) and right = [8, 6] (min 6) gives the shortest valid left length of 3.",
            "Partitioning into left = [1, 1, 1, 0] (max 1) and right = [6, 12] (min 6) gives length 4.",
            "With [1, 1], left = [1] and right = [1] satisfies 1 <= 1, giving minimum length 1.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "partitionDisjoint",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        left_max = nums[0]
        curr_max = nums[0]
        partition_idx = 0
        for i in range(1, len(nums)):
            if nums[i] > curr_max:
                curr_max = nums[i]
            if nums[i] < left_max:
                left_max = curr_max
                partition_idx = i
        return partition_idx + 1""",
        "java": """        int leftMax = nums[0];
        int currMax = nums[0];
        int partitionIdx = 0;
        for (int i = 1; i < nums.length; i++) {
            if (nums[i] > currMax) {
                currMax = nums[i];
            }
            if (nums[i] < leftMax) {
                leftMax = currMax;
                partitionIdx = i;
            }
        }
        return partitionIdx + 1;""",
        "visible": [
            {"nums": [5, 0, 3, 8, 6]},
            {"nums": [1, 1, 1, 0, 6, 12]},
            {"nums": [1, 1]},
        ],
        "hidden": [
            {"nums": [0, 1]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1, 5]},
            {"nums": [32, 57, 24, 19, 0, 24, 49, 67, 87, 87]},
            {"nums": [90, 47, 69, 10, 43, 92, 31, 73, 61, 97]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [2, 1, 3, 2, 4, 5]},
            {"nums": _rand_ints(6801, 1000, 0, 500) + [1000]},
            {"nums": _rand_ints(6802, 1200, 0, 500000) + _rand_ints(6803, 1200, 500000, 1000000)},
        ],
    },
    {
        "slug": "69-shortest-subarray-to-be-removed-to-make-sorted",
        "title": "Shortest Subarray to be Removed to Make Array Sorted",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "Given an integer array `arr`, remove at most one contiguous subarray (which may be empty) from `arr` such that "
            "the remaining elements are **non-decreasing**.\n\n"
            "Return the length of the **shortest** subarray you need to remove."
        ),
        "cons": [
            "1 <= arr.length <= 10^5",
            "0 <= arr[i] <= 10^9",
        ],
        "hints": [
            "Find the longest non-decreasing prefix `arr[0..left]` and longest non-decreasing suffix `arr[right..n-1]`; if `left == n - 1`, the array is already sorted.",
            "Try merging a prefix ending at `i <= left` with a suffix starting at `j >= right` using two pointers: whenever `arr[i] <= arr[j]`, removing `arr[i+1..j-1]` leaves a sorted array of length `n - (j - i - 1)`.",
        ],
        "explanations": [
            "Removing the subarray [10, 4, 2] of length 3 leaves [1, 2, 3, 3, 5], which is non-decreasing.",
            "The array is strictly decreasing, so we can keep only 1 element by removing 4 elements.",
            "The array [1, 2, 3] is already non-decreasing, requiring 0 removals.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "findLengthOfShortestSubarray",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        n = len(arr)
        left = 0
        while left + 1 < n and arr[left] <= arr[left + 1]:
            left += 1
        if left == n - 1:
            return 0
        right = n - 1
        while right > 0 and arr[right - 1] <= arr[right]:
            right -= 1
        ans = min(n - left - 1, right)
        i = 0
        j = right
        while i <= left and j < n:
            if arr[i] <= arr[j]:
                if j - i - 1 < ans:
                    ans = j - i - 1
                i += 1
            else:
                j += 1
        return ans""",
        "java": """        int n = arr.length;
        int left = 0;
        while (left + 1 < n && arr[left] <= arr[left + 1]) {
            left++;
        }
        if (left == n - 1) {
            return 0;
        }
        int right = n - 1;
        while (right > 0 && arr[right - 1] <= arr[right]) {
            right--;
        }
        int ans = Math.min(n - left - 1, right);
        int i = 0;
        int j = right;
        while (i <= left && j < n) {
            if (arr[i] <= arr[j]) {
                ans = Math.min(ans, j - i - 1);
                i++;
            } else {
                j++;
            }
        }
        return ans;""",
        "visible": [
            {"arr": [1, 2, 3, 10, 4, 2, 3, 5]},
            {"arr": [5, 4, 3, 2, 1]},
            {"arr": [1, 2, 3]},
        ],
        "hidden": [
            {"arr": [7]},
            {"arr": [2, 1]},
            {"arr": [1, 1, 1, 1]},
            {"arr": [10, 13, 17, 21, 15, 15, 9, 17, 22, 22, 13]},
            {"arr": [1, 2, 3, 10, 0, 7, 8, 9]},
            {"arr": [16, 10, 0, 3, 22, 1, 14, 7, 1, 12, 15]},
            {"arr": [100, 1, 2, 3, 4]},
            {"arr": _rand_sorted_asc(6901, 400, 0, 500) + _rand_ints(6902, 200, 0, 1000) + _rand_sorted_asc(6903, 400, 400, 1000)},
            {"arr": _rand_sorted_asc(6904, 800, 0, 1000000) + _rand_ints(6905, 500, 0, 1000000) + _rand_sorted_asc(6906, 800, 500000, 1000000000)},
        ],
    },
    {
        "slug": "70-largest-merge-of-two-strings",
        "title": "Largest Merge Of Two Strings",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Salesforce"],
        "desc": (
            "You are given two strings `word1` and `word2`. Construct a string `merge` as follows: while either `word1` or "
            "`word2` is non-empty, repeatedly choose one of the two non-empty strings, append its first character to `merge`, "
            "and remove that character from the chosen string.\n\n"
            "Return the **lexicographically largest** `merge` string you can construct."
        ),
        "cons": [
            "1 <= word1.length, word2.length <= 3000",
            "`word1` and `word2` consist only of lowercase English letters.",
        ],
        "hints": [
            "When `word1[i]` and `word2[j]` differ, greedily take the larger character.",
            "When `word1[i] == word2[j]`, break ties by comparing the entire remaining suffixes `word1[i:]` and `word2[j:]` so the larger upcoming character is unlocked sooner.",
        ],
        "explanations": [
            "Comparing remaining suffixes at each step greedily yields \"cbcabaaaaa\".",
            "Comparing suffixes breaks ties in favor of the string exposing a larger character sooner, yielding \"abdcabcabcaba\".",
            "Taking \"z\" before \"a\" produces \"za\".",
        ],
        "time": "O((n + m)^2)",
        "space": "O(n + m)",
        "method": "largestMerge",
        "params": [("word1", "String"), ("word2", "String")],
        "ret": "String",
        "py": """        i = 0
        j = 0
        n1 = len(word1)
        n2 = len(word2)
        out = []
        while i < n1 and j < n2:
            if word1[i:] >= word2[j:]:
                out.append(word1[i])
                i += 1
            else:
                out.append(word2[j])
                j += 1
        out.append(word1[i:])
        out.append(word2[j:])
        return "".join(out)""",
        "java": """        int i = 0;
        int j = 0;
        int n1 = word1.length();
        int n2 = word2.length();
        StringBuilder sb = new StringBuilder(n1 + n2);
        while (i < n1 && j < n2) {
            int p = i;
            int q = j;
            while (p < n1 && q < n2 && word1.charAt(p) == word2.charAt(q)) {
                p++;
                q++;
            }
            boolean takeFirst;
            if (p == n1 && q == n2) {
                takeFirst = true;
            } else if (p == n1) {
                takeFirst = false;
            } else if (q == n2) {
                takeFirst = true;
            } else {
                takeFirst = word1.charAt(p) > word2.charAt(q);
            }
            if (takeFirst) {
                sb.append(word1.charAt(i++));
            } else {
                sb.append(word2.charAt(j++));
            }
        }
        while (i < n1) {
            sb.append(word1.charAt(i++));
        }
        while (j < n2) {
            sb.append(word2.charAt(j++));
        }
        return sb.toString();""",
        "visible": [
            {"word1": "cabaa", "word2": "bcaaa"},
            {"word1": "abcabc", "word2": "abdcaba"},
            {"word1": "a", "word2": "z"},
        ],
        "hidden": [
            {"word1": "a", "word2": "a"},
            {"word1": "aaaa", "word2": "aaab"},
            {"word1": "guguuuuuuuuuuuuuuguguuuuguug", "word2": "gguggggggguuggguugggggg"},
            {"word1": "uuurruuuruuuuuuuuruuuuu", "word2": "urrrurrrrrrrruurrrurrrurrrrruu"},
            {"word1": "zzz", "word2": "zz"},
            {"word1": "ababab", "word2": "bababa"},
            {"word1": "abcde", "word2": "fghij"},
            {"word1": _rand_str(7001, 300, "ab"), "word2": _rand_str(7002, 300, "ab")},
            {"word1": _rand_str(7003, 500, "abcd"), "word2": _rand_str(7004, 500, "abcd")},
        ],
    },
    {
        "slug": "71-number-of-subarrays-with-bounded-maximum",
        "title": "Number of Subarrays with Bounded Maximum",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Given an integer array `nums` and two integers `left` and `right`, return the number of contiguous non-empty "
            "subarrays such that the value of the maximum array element in that subarray is in the closed range `[left, right]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^9",
            "0 <= left <= right <= 10^9",
        ],
        "hints": [
            "Elements strictly greater than `right` act as hard partition walls that no valid subarray can cross.",
            "Maintain two partition pointers: `last_bad` (most recent index with `nums[k] > right`) and `last_valid` (most recent index with `left <= nums[k] <= right`). At index `i`, exactly `max(0, last_valid - last_bad)` valid subarrays end at `i`.",
        ],
        "explanations": [
            "The 3 valid subarrays with maximum in [2, 3] are [2], [2, 1], and [3].",
            "The 7 valid subarrays are [2] (at index 0), and all 6 non-empty subarrays of [2, 5, 6].",
            "Every element exceeds right = 2, so 0 valid subarrays exist.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numSubarrayBoundedMax",
        "params": [("nums", "int[]"), ("left", "int"), ("right", "int")],
        "ret": "int",
        "py": """        ans = 0
        last_bad = -1
        last_valid = -1
        for i, x in enumerate(nums):
            if x > right:
                last_bad = i
            elif x >= left:
                last_valid = i
            if last_valid > last_bad:
                ans += last_valid - last_bad
        return ans""",
        "java": """        int ans = 0;
        int lastBad = -1;
        int lastValid = -1;
        for (int i = 0; i < nums.length; i++) {
            int x = nums[i];
            if (x > right) {
                lastBad = i;
            } else if (x >= left) {
                lastValid = i;
            }
            if (lastValid > lastBad) {
                ans += lastValid - lastBad;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [2, 1, 4, 3], "left": 2, "right": 3},
            {"nums": [2, 9, 2, 5, 6], "left": 2, "right": 8},
            {"nums": [5, 6, 7], "left": 1, "right": 2},
        ],
        "hidden": [
            {"nums": [3], "left": 3, "right": 3},
            {"nums": [1], "left": 2, "right": 5},
            {"nums": [0, 0, 0, 0], "left": 0, "right": 0},
            {"nums": [1, 1, 1, 1], "left": 2, "right": 5},
            {"nums": [73, 55, 36, 5, 55, 14, 9, 7, 72, 52], "left": 32, "right": 69},
            {"nums": [1000000000, 500000000, 0, 500000000, 1000000000], "left": 500000000, "right": 500000000},
            {"nums": [2, 1, 1, 2, 1, 1, 2], "left": 2, "right": 2},
            {"nums": _rand_ints(7101, 1000, 0, 100), "left": 25, "right": 75},
            {"nums": _rand_ints(7102, 2500, 0, 1000), "left": 100, "right": 800},
        ],
    },
    {
        "slug": "72-max-chunks-to-make-sorted-ii",
        "title": "Max Chunks To Make Sorted II",
        "difficulty": "Hard",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an integer array `arr` (which may contain duplicates).\n\n"
            "We split `arr` into some number of **chunks** (contiguous partitions), and individually sort each chunk. "
            "After concatenating them in their original chunk order, the result must equal the fully sorted array.\n\n"
            "Return the **largest** number of chunks we can make to sort the array."
        ),
        "cons": [
            "1 <= arr.length <= 2000",
            "0 <= arr[i] <= 10^8",
        ],
        "hints": [
            "A valid partition boundary can be placed between index `i` and `i + 1` if and only if every element in `arr[0..i]` is less than or equal to every element in `arr[i+1..n-1]`.",
            "Precompute suffix minimums `suffix_min[i] = min(arr[i..n-1])`, then scan left to right maintaining `prefix_max` and count every index `i < n - 1` where `prefix_max <= suffix_min[i + 1]`.",
        ],
        "explanations": [
            "Because the array is strictly decreasing, any split leaves an inversion across the boundary, so at most 1 chunk is possible.",
            "We can split into 4 chunks: [2, 1], [3], [4], [4].",
            "The array is already sorted, so every element can be its own chunk (5 chunks).",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxChunksToSorted",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        n = len(arr)
        suffix_min = [0] * n
        suffix_min[n - 1] = arr[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = arr[i] if arr[i] < suffix_min[i + 1] else suffix_min[i + 1]
        chunks = 1
        prefix_max = arr[0]
        for i in range(n - 1):
            if arr[i] > prefix_max:
                prefix_max = arr[i]
            if prefix_max <= suffix_min[i + 1]:
                chunks += 1
        return chunks""",
        "java": """        int n = arr.length;
        int[] suffixMin = new int[n];
        suffixMin[n - 1] = arr[n - 1];
        for (int i = n - 2; i >= 0; i--) {
            suffixMin[i] = Math.min(arr[i], suffixMin[i + 1]);
        }
        int chunks = 1;
        int prefixMax = arr[0];
        for (int i = 0; i < n - 1; i++) {
            if (arr[i] > prefixMax) {
                prefixMax = arr[i];
            }
            if (prefixMax <= suffixMin[i + 1]) {
                chunks++;
            }
        }
        return chunks;""",
        "visible": [
            {"arr": [5, 4, 3, 2, 1]},
            {"arr": [2, 1, 3, 4, 4]},
            {"arr": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"arr": [0]},
            {"arr": [7, 7, 7, 7, 7]},
            {"arr": [1, 1, 0, 0, 1]},
            {"arr": [0, 3, 0, 3, 2]},
            {"arr": [100000000, 0, 100000000]},
            {"arr": [2, 1, 4, 3, 6, 5, 8, 7]},
            {"arr": [4, 2, 2, 1, 1]},
            {"arr": _rand_ints(7201, 500, 0, 50)},
            {"arr": [x for block in range(40) for x in _rand_ints(7200 + block, 50, block * 100, block * 100 + 99)]},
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

    print(f"Generated {len(TASKS)} two-pointers problems (45-72) cleanly.")


if __name__ == "__main__":
    main()
