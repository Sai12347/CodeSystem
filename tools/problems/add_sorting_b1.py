#!/usr/bin/env python3
"""Generate sorting problems 12-41 (Batch 1: Merge Sort & Quick Sort) for AlgoPlay."""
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


def _rng_sorted(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return sorted(r.randint(lo, hi) for _ in range(n))


def _rng_perm(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    arr = list(range(n))
    r.shuffle(arr)
    return arr


def _rng_ideal_perm(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    arr = list(range(n))
    i = 0
    while i + 1 < n:
        if r.random() < 0.5:
            arr[i], arr[i + 1] = arr[i + 1], arr[i]
            i += 2
        else:
            i += 1
    return arr


def _rng_k_sorted_arrays(seed: int, k: int, min_len: int, max_len: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    out = []
    for _ in range(k):
        m = r.randint(min_len, max_len)
        out.append(sorted(r.randint(lo, hi) for _ in range(m)))
    return out


def _rng_runs(seed: int, num_runs: int, min_len: int, max_len: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    out: list[int] = []
    for _ in range(num_runs):
        m = r.randint(min_len, max_len)
        out.extend(sorted(r.randint(lo, hi) for _ in range(m)))
    return out


def _rng_one_swap_sorted(seed: int, n: int, lo: int, hi: int, do_extra_swap: bool) -> list[int]:
    r = random.Random(seed)
    arr = sorted(r.randint(lo, hi) for _ in range(n))
    i, j = r.sample(range(n), 2)
    arr[i], arr[j] = arr[j], arr[i]
    if do_extra_swap:
        a, b = r.sample(range(n), 2)
        while arr[a] == arr[b] or {a, b} == {i, j}:
            a, b = r.sample(range(n), 2)
        arr[a], arr[b] = arr[b], arr[a]
    return arr


def _rng_unique_k_closest(seed: int, n: int, k: int, bound: int = 10000) -> list[list[int]]:
    r = random.Random(seed)
    pts: list[list[int]] = []
    used_dists: set[int] = set()
    # Guarantee strictly unique squared distances around k-th boundary by avoiding collisions
    while len(pts) < n:
        x = r.randint(-bound, bound)
        y = r.randint(-bound, bound)
        d = x * x + y * y
        if d not in used_dists:
            used_dists.add(d)
            pts.append([x, y])
    return pts


def _rng_points_nonneg(seed: int, n: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(0, hi), r.randint(0, hi)] for _ in range(n)]


def _rng_big_num_strings(seed: int, n: int, min_digits: int, max_digits: int) -> list[str]:
    r = random.Random(seed)
    out: list[str] = []
    for _ in range(n):
        d = r.randint(min_digits, max_digits)
        if d == 1:
            out.append(str(r.randint(0, 9)))
        else:
            first = str(r.randint(1, 9))
            rest = "".join(str(r.randint(0, 9)) for _ in range(d - 1))
            out.append(first + rest)
    return out


TASKS: list[dict] = [
    # 12
    {
        "slug": "12-count-inversions",
        "title": "Count Inversions",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Adobe"],
        "desc": "Given an integer array `nums` of length `n`, return the total number of inversions in `nums`. An inversion is a pair of indices `(i, j)` such that `0 <= i < j < n` and `nums[i] > nums[j]`. Equal elements do not form an inversion. Your solution should run in `O(n log n)` time using merge sort.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "During the merge step of merge sort, both the left half `nums[l..mid]` and the right half `nums[mid+1..r]` are already sorted.",
            "Whenever `left[i] > right[j]`, every remaining element `left[i..mid]` is also strictly greater than `right[j]`, contributing `mid - i + 1` inversions at once.",
        ],
        "explanations": [
            "The inversions are (2, 1), (4, 1), and (4, 3) — 3 pairs in total.",
            "The array is already sorted in non-decreasing order, so there are 0 inversions.",
            "Every pair of indices forms an inversion in a strictly decreasing array of length 4: 4 * 3 / 2 = 6.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countInversions",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            inv = sort(l, mid) + sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    inv += mid - i + 1
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return inv

        return sort(0, len(arr) - 1)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1);""",
        "java_helpers": """    private long sort(int[] arr, int[] tmp, int l, int r) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long inv = sort(arr, tmp, l, mid) + sort(arr, tmp, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) {
                tmp[k++] = arr[i++];
            } else {
                tmp[k++] = arr[j++];
                inv += (mid - i + 1);
            }
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return inv;
    }""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                if a > nums[j]:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [2, 4, 1, 3, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [3, 1, 2, 3, 1, 2]},
            {"nums": [-5, -1, -10, 0, -10, 7]},
            {"nums": [1000000000, -1000000000, 1000000000, -1000000000]},
            {"nums": list(range(1000, 0, -1))},
            {"nums": _rng_ints(1201, 1500, -1000000000, 1000000000)},
        ],
    },
    # 13
    {
        "slug": "13-count-k-factor-reverse-pairs",
        "title": "Count K-Factor Reverse Pairs",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": "Given an integer array `nums` of length `n` and a positive integer `k`, return the number of index pairs `(i, j)` such that `0 <= i < j < n` and `nums[i] > k * nums[j]`. Perform the multiplication using 64-bit integer arithmetic so that `k * nums[j]` does not overflow.",
        "cons": [
            "1 <= nums.length <= 5 * 10^4",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "Because `k >= 1`, `k * x` is monotonically non-decreasing in `x`. Thus, once both halves of merge sort are sorted, you can count valid cross-half pairs in linear time using two pointers before merging.",
            "In languages with fixed-width integers (such as Java), cast both `nums[i]` and `k * nums[j]` to `long` to avoid 32-bit overflow.",
        ],
        "explanations": [
            "With k = 2, the valid pairs are (1, 4) since 3 > 2*1 and (3, 4) since 3 > 2*1, giving 2 pairs.",
            "With k = 3, (0, 2) has 10 > 3*3, (0, 3) has 10 > 3*1, (1, 3) has 4 > 3*1, and (2, 3) does not satisfy 3 > 3*1; total is 3.",
            "With negative values and k = 2: (-1, -2), (-1, -3), and (-2, -3) all satisfy nums[i] > 2 * nums[j] (-1 > -4, -1 > -6, -2 > -6), giving 3 pairs.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countReversePairs",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and arr[i] > k * arr[j]:
                    j += 1
                cnt += j - (mid + 1)
            i, j, p = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[p] = arr[i]
                    i += 1
                else:
                    tmp[p] = arr[j]
                    j += 1
                p += 1
            while i <= mid:
                tmp[p] = arr[i]
                i += 1
                p += 1
            while j <= r:
                tmp[p] = arr[j]
                j += 1
                p += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, len(arr) - 1)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1, k);""",
        "java_helpers": """    private long sort(int[] arr, int[] tmp, int l, int r, long k) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(arr, tmp, l, mid, k) + sort(arr, tmp, mid + 1, r, k);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && (long) arr[i] > k * (long) arr[j]) {
                j++;
            }
            cnt += (j - (mid + 1));
        }
        int i = l;
        j = mid + 1;
        int p = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) tmp[p++] = arr[i++];
            else tmp[p++] = arr[j++];
        }
        while (i <= mid) tmp[p++] = arr[i++];
        while (j <= r) tmp[p++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return cnt;
    }""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                if a > k * nums[j]:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [1, 3, 2, 3, 1], "k": 2},
            {"nums": [10, 4, 3, 1], "k": 3},
            {"nums": [-1, -2, -3], "k": 2},
        ],
        "hidden": [
            {"nums": [7], "k": 2},
            {"nums": [0, 0, 0, 0], "k": 5},
            {"nums": [-5, -5, -5], "k": 2},
            {"nums": [5, 5, 5], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [1000000000, 1, -1, -1000000000], "k": 1000000000},
            {"nums": [1000000000, 500000000, 499999999, -500000000], "k": 2},
            {"nums": _rng_ints(1301, 1200, -100000, 100000), "k": 3},
            {"nums": _rng_ints(1302, 1500, -1000000000, 1000000000), "k": 10},
        ],
    },
    # 14
    {
        "slug": "14-count-smaller-elements-on-left",
        "title": "Count Smaller Elements on Left",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Amazon", "Uber", "Microsoft"],
        "desc": "Given an integer array `nums` of length `n`, return an integer array `ans` of length `n` where `ans[i]` is the number of indices `j` such that `0 <= j < i` and `nums[j] < nums[i]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Sort index positions with merge sort so each element remembers its original index.",
            "When merging sorted left and right index halves, if you place a right-half element `idx[j]` whenever `nums[idx[i]] >= nums[idx[j]]`, the number of left-half elements already placed before it (`i - l`) is the exact number of elements in the left half strictly smaller than `nums[idx[j]]`.",
        ],
        "explanations": [
            "For [5, 2, 6, 1]: 0 smaller left of 5, 0 left of 2, 2 left of 6 (5 and 2), and 0 left of 1.",
            "In a strictly increasing array, every element to the left is smaller, giving [0, 1, 2, 3].",
            "Equal elements are not strictly smaller, so [3, 3, 4, 2, 4] yields [0, 0, 2, 0, 3].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countSmallerLeft",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        ans = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if nums[idx[i]] < nums[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    ans[idx[j]] += i - l
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                ans[idx[j]] += mid - l + 1
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        return ans""",
        "java": """        int n = nums.length;
        int[] ans = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, ans, 0, n - 1);
        return ans;""",
        "java_helpers": """    private void sort(int[] nums, int[] idx, int[] tmp, int[] ans, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, ans, l, mid);
        sort(nums, idx, tmp, ans, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] < nums[idx[j]]) {
                tmp[k++] = idx[i++];
            } else {
                ans[idx[j]] += (i - l);
                tmp[k++] = idx[j++];
            }
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) {
            ans[idx[j]] += (mid - l + 1);
            tmp[k++] = idx[j++];
        }
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }""",
        "brute": """        n = len(nums)
        ans = [0] * n
        for i in range(n):
            v = nums[i]
            cnt = 0
            for j in range(i):
                if nums[j] < v:
                    cnt += 1
            ans[i] = cnt
        return ans""",
        "visible": [
            {"nums": [5, 2, 6, 1]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [3, 3, 4, 2, 4]},
        ],
        "hidden": [
            {"nums": [9]},
            {"nums": [4, 4, 4, 4]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [-10, -20, -5, -20, 0]},
            {"nums": [1000000000, -1000000000, 0, 1000000000]},
            {"nums": [1, 2, 1, 2, 1, 2]},
            {"nums": [2, 1]},
            {"nums": _rng_ints(1401, 1000, -50, 50)},
            {"nums": _rng_ints(1402, 1500, -1000000000, 1000000000)},
        ],
    },
    # 15
    {
        "slug": "15-count-greater-elements-on-right",
        "title": "Count Greater Elements on Right",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Google", "Oracle", "Adobe"],
        "desc": "Given an integer array `nums` of length `n`, return an integer array `ans` of length `n` where `ans[i]` is the number of indices `j` such that `i < j < n` and `nums[j] > nums[i]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Run merge sort on the array of original indices, ordering them by non-decreasing `nums[idx]`.",
            "Before merging the sorted left half `[l..mid]` and right half `[mid+1..r]`, use a single forward-moving pointer `j` in the right half to skip elements `<= nums[idx[i]]`; all remaining right-half elements `r - j + 1` are strictly greater than `nums[idx[i]]`.",
        ],
        "explanations": [
            "For [3, 4, 2, 7, 5]: elements greater on right are [4,7,5] (3), [7,5] (2), [7,5] (2), [] (0), [] (0).",
            "In a strictly decreasing array, no element has a greater element to its right.",
            "Duplicates are not strictly greater: for [2, 2, 5, 2, 5], counts are [2, 2, 0, 1, 0].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countGreaterRight",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        ans = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and nums[idx[j]] <= nums[idx[i]]:
                    j += 1
                ans[idx[i]] += r - j + 1
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if nums[idx[i]] <= nums[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        return ans""",
        "java": """        int n = nums.length;
        int[] ans = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, ans, 0, n - 1);
        return ans;""",
        "java_helpers": """    private void sort(int[] nums, int[] idx, int[] tmp, int[] ans, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, ans, l, mid);
        sort(nums, idx, tmp, ans, mid + 1, r);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && nums[idx[j]] <= nums[idx[i]]) j++;
            ans[idx[i]] += (r - j + 1);
        }
        int i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] <= nums[idx[j]]) tmp[k++] = idx[i++];
            else tmp[k++] = idx[j++];
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) tmp[k++] = idx[j++];
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }""",
        "brute": """        n = len(nums)
        ans = [0] * n
        for i in range(n):
            v = nums[i]
            cnt = 0
            for j in range(i + 1, n):
                if nums[j] > v:
                    cnt += 1
            ans[i] = cnt
        return ans""",
        "visible": [
            {"nums": [3, 4, 2, 7, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [2, 2, 5, 2, 5]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-100, -50, -200, 0, -50]},
            {"nums": [-1000000000, 1000000000, -1000000000]},
            {"nums": [1, 5, 2, 5, 3, 5]},
            {"nums": [10, 20]},
            {"nums": _rng_ints(1501, 1000, -25, 25)},
            {"nums": _rng_ints(1502, 1500, -1000000000, 1000000000)},
        ],
    },
    # 16
    {
        "slug": "16-sum-of-smaller-elements-after-self",
        "title": "Sum of Smaller Elements After Self",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": "Given an integer array `nums` of length `n`, return an array `ans` of 64-bit integers of length `n` where `ans[i]` is the sum of `nums[j]` over all indices `j > i` such that `nums[j] < nums[i]`. If no element to the right of `i` is strictly smaller than `nums[i]`, then `ans[i] = 0`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "This generalizes Count of Smaller Numbers After Self: instead of counting right-half elements strictly smaller than `nums[idx[i]]`, accumulate their sum.",
            "Before merging the sorted left half `[l..mid]` and sorted right half `[mid+1..r]`, maintain a running `rightSum` as pointer `j` advances over all right-half elements `< nums[idx[i]]`, and add `rightSum` to `ans[idx[i]]`.",
        ],
        "explanations": [
            "For [5, 2, 6, 1]: right smaller of 5 are 2,1 (sum 3); of 2 is 1 (sum 1); of 6 is 1 (sum 1); of 1 is none (0).",
            "For [3, -2, -5, 1]: right smaller of 3 are -2,-5,1 (sum -6); of -2 is -5 (sum -5); of -5 is none (0); of 1 is none (0).",
            "In a non-decreasing array, no element has a strictly smaller element after it, so all sums are 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "sumSmallerAfterSelf",
        "params": [("nums", "int[]")],
        "ret": "long[]",
        "py": """        n = len(nums)
        ans = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            j = mid + 1
            right_sum = 0
            for i in range(l, mid + 1):
                while j <= r and nums[idx[j]] < nums[idx[i]]:
                    right_sum += nums[idx[j]]
                    j += 1
                ans[idx[i]] += right_sum
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if nums[idx[i]] <= nums[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        return ans""",
        "java": """        int n = nums.length;
        long[] ans = new long[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, ans, 0, n - 1);
        return ans;""",
        "java_helpers": """    private void sort(int[] nums, int[] idx, int[] tmp, long[] ans, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, ans, l, mid);
        sort(nums, idx, tmp, ans, mid + 1, r);
        int j = mid + 1;
        long rightSum = 0L;
        for (int i = l; i <= mid; i++) {
            while (j <= r && nums[idx[j]] < nums[idx[i]]) {
                rightSum += nums[idx[j]];
                j++;
            }
            ans[idx[i]] += rightSum;
        }
        int i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] <= nums[idx[j]]) tmp[k++] = idx[i++];
            else tmp[k++] = idx[j++];
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) tmp[k++] = idx[j++];
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }""",
        "brute": """        n = len(nums)
        ans = [0] * n
        for i in range(n):
            v = nums[i]
            s = 0
            for j in range(i + 1, n):
                if nums[j] < v:
                    s += nums[j]
            ans[i] = s
        return ans""",
        "visible": [
            {"nums": [5, 2, 6, 1]},
            {"nums": [3, -2, -5, 1]},
            {"nums": [1, 2, 2, 5]},
        ],
        "hidden": [
            {"nums": [-7]},
            {"nums": [4, 4, 4, 4]},
            {"nums": [10, 9, 8, 7, 6]},
            {"nums": [1000000000, 999999999, 999999999, 999999999]},
            {"nums": [-1000000000, -999999999, -1000000000, -1000000000]},
            {"nums": [0, -1, 0, -1, 0]},
            {"nums": [5, 3, 5, 3, 1]},
            {"nums": _rng_ints(1601, 1000, -100, 100)},
            {"nums": _rng_ints(1602, 1500, -1000000000, 1000000000)},
        ],
    },
    # 17
    {
        "slug": "17-number-of-pairs-satisfying-inequality",
        "title": "Number of Pairs Satisfying Inequality",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "You are given two 0-indexed integer arrays `nums1` and `nums2` of equal length `n`, and an integer `diff`. Return the total number of pairs `(i, j)` such that `0 <= i < j < n` and `nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff`.",
        "cons": [
            "2 <= nums1.length == nums2.length <= 10^5",
            "-10^4 <= nums1[i], nums2[i] <= 10^4",
            "-10^4 <= diff <= 10^4",
        ],
        "hints": [
            "Rearrange the inequality to group indices `i` and `j` separately: `(nums1[i] - nums2[i]) <= (nums1[j] - nums2[j]) + diff`.",
            "Define `d[k] = nums1[k] - nums2[k]`. Now use merge sort on `d`: before merging two sorted halves, count pairs `(i, j)` with `d[i] <= d[j] + diff` in linear time using two pointers.",
        ],
        "explanations": [
            "d = [1, 0, 4]; with diff = 1, pairs (0,1), (0,2), and (1,2) all satisfy d[i] <= d[j] + 1, so the answer is 3.",
            "d = [0, -4, 4]; with diff = -1, both (0, 2) (0 <= 3) and (1, 2) (-4 <= 3) satisfy d[i] <= d[j] - 1, giving 2 pairs.",
            "d = [3, 1, -1]; with diff = -5, no pair satisfies d[i] <= d[j] - 5, so the answer is 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "numberOfPairs",
        "params": [("nums1", "int[]"), ("nums2", "int[]"), ("diff", "int")],
        "ret": "long",
        "py": """        n = len(nums1)
        d = [nums1[i] - nums2[i] for i in range(n)]
        tmp = [0] * n

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and d[i] > d[j] + diff:
                    j += 1
                cnt += r - j + 1
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if d[i] <= d[j]:
                    tmp[k] = d[i]
                    i += 1
                else:
                    tmp[k] = d[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = d[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = d[j]
                j += 1
                k += 1
            d[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, n - 1)""",
        "java": """        int n = nums1.length;
        int[] d = new int[n];
        for (int i = 0; i < n; i++) d[i] = nums1[i] - nums2[i];
        int[] tmp = new int[n];
        return sort(d, tmp, 0, n - 1, diff);""",
        "java_helpers": """    private long sort(int[] d, int[] tmp, int l, int r, int diff) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(d, tmp, l, mid, diff) + sort(d, tmp, mid + 1, r, diff);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && (long) d[i] > (long) d[j] + diff) j++;
            cnt += (r - j + 1);
        }
        int i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (d[i] <= d[j]) tmp[k++] = d[i++];
            else tmp[k++] = d[j++];
        }
        while (i <= mid) tmp[k++] = d[i++];
        while (j <= r) tmp[k++] = d[j++];
        System.arraycopy(tmp, l, d, l, r - l + 1);
        return cnt;
    }""",
        "brute": """        n = len(nums1)
        ans = 0
        for i in range(n):
            for j in range(i + 1, n):
                if nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff:
                    ans += 1
        return ans""",
        "visible": [
            {"nums1": [3, 2, 5], "nums2": [2, 2, 1], "diff": 1},
            {"nums1": [3, -1, 5], "nums2": [3, 3, 1], "diff": -1},
            {"nums1": [3, 2, 1], "nums2": [0, 1, 2], "diff": -5},
        ],
        "hidden": [
            {"nums1": [1, 1], "nums2": [1, 1], "diff": 0},
            {"nums1": [1, 1], "nums2": [1, 1], "diff": -1},
            {"nums1": [5, 5, 5, 5], "nums2": [5, 5, 5, 5], "diff": 0},
            {"nums1": [-10000, 10000, -10000], "nums2": [10000, -10000, 10000], "diff": 10000},
            {"nums1": [10000, -10000, 10000], "nums2": [-10000, 10000, -10000], "diff": -10000},
            {"nums1": [1, 2, 3, 4, 5], "nums2": [5, 4, 3, 2, 1], "diff": 2},
            {"nums1": [5, 4, 3, 2, 1], "nums2": [1, 2, 3, 4, 5], "diff": 0},
            {"nums1": _rng_ints(1701, 1000, -10000, 10000), "nums2": _rng_ints(1702, 1000, -10000, 10000), "diff": 500},
            {"nums1": _rng_ints(1703, 1500, -10000, 10000), "nums2": _rng_ints(1704, 1500, -10000, 10000), "diff": -1500},
        ],
    },
    # 18
    {
        "slug": "18-merge-k-sorted-arrays",
        "title": "Merge K Sorted Arrays",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Uber"],
        "desc": "You are given an array `arrays` of `k` integer arrays, where each array is already sorted in non-decreasing order (some arrays may be empty, and `arrays` itself may be empty). Merge all `k` arrays into a single array sorted in non-decreasing order and return it. Use divide-and-conquer pairwise merging for `O(N log k)` time complexity, where `N` is the total number of elements.",
        "cons": [
            "0 <= arrays.length <= 10^4",
            "0 <= arrays[i].length <= 10^4",
            "Total number of elements across all arrays <= 10^5",
            "-10^9 <= arrays[i][j] <= 10^9",
            "Each arrays[i] is sorted in non-decreasing order.",
        ],
        "hints": [
            "Merging arrays one by one sequentially takes `O(N * k)` time in the worst case.",
            "Instead, split `arrays` into two halves `[l..mid]` and `[mid+1..r]`, recursively merge each half, and combine the two sorted results with a linear two-pointer merge.",
        ],
        "explanations": [
            "Merging [1, 4, 5], [1, 3, 4], and [2, 6] produces [1, 1, 2, 3, 4, 4, 5, 6].",
            "Empty subarrays contribute no elements, leaving [-5, 0, 2, 7].",
            "When arrays is empty, the merged result is an empty array [].",
        ],
        "time": "O(N log k)",
        "space": "O(N)",
        "method": "mergeKSortedArrays",
        "params": [("arrays", "int[][]")],
        "ret": "int[]",
        "py": """        if not arrays:
            return []

        def merge_two(a: List[int], b: List[int]) -> List[int]:
            res = []
            i = j = 0
            na, nb = len(a), len(b)
            while i < na and j < nb:
                if a[i] <= b[j]:
                    res.append(a[i])
                    i += 1
                else:
                    res.append(b[j])
                    j += 1
            if i < na:
                res.extend(a[i:])
            if j < nb:
                res.extend(b[j:])
            return res

        def merge_range(l: int, r: int) -> List[int]:
            if l == r:
                return list(arrays[l])
            mid = (l + r) // 2
            return merge_two(merge_range(l, mid), merge_range(mid + 1, r))

        return merge_range(0, len(arrays) - 1)""",
        "java": """        if (arrays.length == 0) return new int[0];
        return mergeRange(arrays, 0, arrays.length - 1);""",
        "java_helpers": """    private int[] mergeRange(int[][] arrays, int l, int r) {
        if (l == r) return Arrays.copyOf(arrays[l], arrays[l].length);
        int mid = (l + r) >>> 1;
        return mergeTwo(mergeRange(arrays, l, mid), mergeRange(arrays, mid + 1, r));
    }

    private int[] mergeTwo(int[] a, int[] b) {
        int[] res = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            if (a[i] <= b[j]) res[k++] = a[i++];
            else res[k++] = b[j++];
        }
        while (i < a.length) res[k++] = a[i++];
        while (j < b.length) res[k++] = b[j++];
        return res;
    }""",
        "brute": """        res = []
        for a in arrays:
            res.extend(a)
        res.sort()
        return res""",
        "visible": [
            {"arrays": [[1, 4, 5], [1, 3, 4], [2, 6]]},
            {"arrays": [[], [-5, 2], [], [0, 7]]},
            {"arrays": []},
        ],
        "hidden": [
            {"arrays": [[]]},
            {"arrays": [[], [], []]},
            {"arrays": [[42]]},
            {"arrays": [[5, 5], [5, 5, 5], [5]]},
            {"arrays": [[-1000000000, 0], [0, 1000000000], [-1000000000, 1000000000]]},
            {"arrays": [[10, 20, 30], [1, 2, 3], [4, 5, 6]]},
            {"arrays": [[i] for i in range(50, 0, -1)]},
            {"arrays": _rng_k_sorted_arrays(1801, 40, 0, 50, -10000, 10000)},
            {"arrays": _rng_k_sorted_arrays(1802, 100, 5, 30, -1000000000, 1000000000)},
        ],
    },
    # 19
    {
        "slug": "19-global-and-local-inversions",
        "title": "Global and Local Inversions",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Google", "Apple", "Adobe"],
        "desc": "You are given an integer array `nums` of length `n` that is a permutation of all integers in the range `[0, n - 1]`. A global inversion is a pair `(i, j)` with `0 <= i < j < n` and `nums[i] > nums[j]`. A local inversion is an index `i` with `0 <= i < n - 1` and `nums[i] > nums[i + 1]`. Return `true` if the number of global inversions equals the number of local inversions, and `false` otherwise.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] < nums.length",
            "All elements of nums are unique (a permutation of 0..n-1).",
        ],
        "hints": [
            "Every local inversion is also a global inversion, so their counts are equal if and only if there is no non-local inversion (`j >= i + 2` with `nums[i] > nums[j]`).",
            "Because `nums` is a permutation of `0..n-1`, there is no non-local inversion if and only if every value is displaced by at most 1 from its sorted index: `|nums[i] - i| <= 1` for all `i`.",
        ],
        "explanations": [
            "[1, 0, 2] has 1 global inversion (1,0) and 1 local inversion (1,0), so return true.",
            "[1, 2, 0] has 2 global inversions (1,0) and (2,0), but only 1 local inversion (2,0), so return false.",
            "[0, 1, 2, 3] has 0 global inversions and 0 local inversions, so return true.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "isIdealPermutation",
        "params": [("nums", "int[]")],
        "ret": "boolean",
        "py": """        for i, v in enumerate(nums):
            if abs(v - i) > 1:
                return False
        return True""",
        "java": """        for (int i = 0; i < nums.length; i++) {
            if (Math.abs(nums[i] - i) > 1) return false;
        }
        return true;""",
        "brute": """        n = len(nums)
        glob = 0
        loc = 0
        for i in range(n):
            if i + 1 < n and nums[i] > nums[i + 1]:
                loc += 1
            for j in range(i + 1, n):
                if nums[i] > nums[j]:
                    glob += 1
        return glob == loc""",
        "visible": [
            {"nums": [1, 0, 2]},
            {"nums": [1, 2, 0]},
            {"nums": [0, 1, 2, 3]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1, 0]},
            {"nums": [0, 1]},
            {"nums": [2, 1, 0]},
            {"nums": [1, 0, 3, 2, 5, 4]},
            {"nums": [0, 2, 1, 4, 3, 5]},
            {"nums": [0, 1, 2, 4, 5, 3]},
            {"nums": _rng_ideal_perm(1901, 1200)},
            {"nums": _rng_perm(1902, 1200)},
        ],
    },
    # 20
    {
        "slug": "20-minimum-adjacent-swaps-to-sort-array",
        "title": "Minimum Adjacent Swaps to Sort Array",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs", "Uber"],
        "desc": "Given an integer array `nums` of length `n` (which may contain duplicate values), return the minimum number of adjacent element swaps required to sort `nums` in non-decreasing order. In one operation, you may swap `nums[i]` and `nums[i + 1]` for any `0 <= i < n - 1`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Swapping two equal elements never helps, and every swap of two adjacent elements changes the number of strict inversions `(i < j, nums[i] > nums[j])` by at most 1.",
            "Therefore, the minimum number of adjacent swaps equals the exact number of strict inversions in `nums`, which can be computed in `O(n log n)` time with merge sort.",
        ],
        "explanations": [
            "For [3, 1, 2]: swap (3,1) -> [1, 3, 2], swap (3,2) -> [1, 2, 3], taking 2 swaps.",
            "For [2, 1, 2, 1]: 3 adjacent swaps yield [1, 1, 2, 2] without ever swapping equal elements.",
            "The array [-3, -1, 0, 4] is already sorted, requiring 0 swaps.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minAdjacentSwaps",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            swaps = sort(l, mid) + sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    swaps += mid - i + 1
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return swaps

        return sort(0, len(arr) - 1)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1);""",
        "java_helpers": """    private long sort(int[] arr, int[] tmp, int l, int r) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long swaps = sort(arr, tmp, l, mid) + sort(arr, tmp, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) {
                tmp[k++] = arr[i++];
            } else {
                tmp[k++] = arr[j++];
                swaps += (mid - i + 1);
            }
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return swaps;
    }""",
        "brute": """        arr = list(nums)
        swaps = 0
        for i in range(1, len(arr)):
            j = i
            while j > 0 and arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swaps += 1
                j -= 1
        return swaps""",
        "visible": [
            {"nums": [3, 1, 2]},
            {"nums": [2, 1, 2, 1]},
            {"nums": [-3, -1, 0, 4]},
        ],
        "hidden": [
            {"nums": [7]},
            {"nums": [8, 8, 8, 8]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [10, 5]},
            {"nums": [-5, -10, -5, -10, 0]},
            {"nums": [1000000000, 0, -1000000000, 0]},
            {"nums": [1, 3, 2, 4, 3, 5, 4]},
            {"nums": _rng_ints(2001, 1000, -10, 10)},
            {"nums": _rng_ints(2002, 1200, -1000000000, 1000000000)},
        ],
    },
    # 21
    {
        "slug": "21-union-of-two-sorted-arrays",
        "title": "Union of Two Sorted Arrays",
        "difficulty": "Easy",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Microsoft", "Meta", "Oracle"],
        "desc": "Given two integer arrays `a` and `b` sorted in non-decreasing order (either may be empty or contain duplicates), return a new integer array containing all distinct elements present in either `a` or `b`, sorted in strictly increasing order.",
        "cons": [
            "0 <= a.length, b.length <= 10^5",
            "-10^9 <= a[i], b[i] <= 10^9",
            "Both a and b are sorted in non-decreasing order.",
        ],
        "hints": [
            "Use the linear two-pointer merge scan from merge sort to traverse `a` and `b` in parallel.",
            "Before appending the smaller candidate value to the result, check whether it equals the last appended element to eliminate duplicates in `O(1)` time.",
        ],
        "explanations": [
            "Combining distinct elements of [1, 2, 2, 4] and [2, 3, 4, 5] gives [1, 2, 3, 4, 5].",
            "When one array is empty, we simply return the deduplicated elements of the other array.",
            "Negative values and duplicates across both arrays collapse into [-5, -2, 0, 3].",
        ],
        "time": "O(n + m)",
        "space": "O(n + m)",
        "method": "unionSorted",
        "params": [("a", "int[]"), ("b", "int[]")],
        "ret": "int[]",
        "py": """        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] <= b[j]:
                val = a[i]
                i += 1
            else:
                val = b[j]
                j += 1
            if not res or res[-1] != val:
                res.append(val)
        while i < na:
            if not res or res[-1] != a[i]:
                res.append(a[i])
            i += 1
        while j < nb:
            if not res or res[-1] != b[j]:
                res.append(b[j])
            j += 1
        return res""",
        "java": """        int na = a.length, nb = b.length;
        int[] buf = new int[na + nb];
        int i = 0, j = 0, k = 0;
        while (i < na && j < nb) {
            int val = (a[i] <= b[j]) ? a[i++] : b[j++];
            if (k == 0 || buf[k - 1] != val) buf[k++] = val;
        }
        while (i < na) {
            if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
            i++;
        }
        while (j < nb) {
            if (k == 0 || buf[k - 1] != b[j]) buf[k++] = b[j];
            j++;
        }
        return Arrays.copyOf(buf, k);""",
        "brute": """        return sorted(set(a) | set(b))""",
        "visible": [
            {"a": [1, 2, 2, 4], "b": [2, 3, 4, 5]},
            {"a": [], "b": [1, 1, 2]},
            {"a": [-5, -2, -2], "b": [-2, 0, 3, 3]},
        ],
        "hidden": [
            {"a": [], "b": []},
            {"a": [7], "b": [7]},
            {"a": [5, 5, 5], "b": [5, 5]},
            {"a": [1, 2, 3], "b": [4, 5, 6]},
            {"a": [-1000000000, 0], "b": [0, 1000000000]},
            {"a": [1, 3, 5, 7], "b": []},
            {"a": [-10, -10, -5, 0, 0], "b": [-10, -3, 0, 5, 5]},
            {"a": _rng_sorted(2101, 2000, -500, 500), "b": _rng_sorted(2102, 2000, -500, 500)},
            {"a": _rng_sorted(2103, 3000, -1000000000, 1000000000), "b": _rng_sorted(2104, 3000, -1000000000, 1000000000)},
        ],
    },
    # 22
    {
        "slug": "22-intersection-of-two-sorted-arrays-unique",
        "title": "Intersection of Two Sorted Arrays",
        "difficulty": "Easy",
        "subtopic": "Merge Sort",
        "companies": ["Meta", "Google", "Amazon", "Apple", "LinkedIn"],
        "desc": "Given two integer arrays `a` and `b` sorted in non-decreasing order (either may be empty or contain duplicates), return a new integer array containing all distinct elements present in both `a` and `b`, sorted in strictly increasing order.",
        "cons": [
            "0 <= a.length, b.length <= 10^5",
            "-10^9 <= a[i], b[i] <= 10^9",
            "Both a and b are sorted in non-decreasing order.",
        ],
        "hints": [
            "Advance two pointers `i` and `j` across `a` and `b`: whenever `a[i] < b[j]`, increment `i`; whenever `a[i] > b[j]`, increment `j`.",
            "When `a[i] == b[j]`, append the value only if the result is empty or its last element differs from `a[i]`, then advance both pointers.",
        ],
        "explanations": [
            "The elements appearing in both arrays are 2 and 4, deduplicated to [2, 4].",
            "The two arrays share no common elements, so return [].",
            "All occurrences of -3 and 0 collapse to single entries [-3, 0].",
        ],
        "time": "O(n + m)",
        "space": "O(min(n, m))",
        "method": "intersectionSorted",
        "params": [("a", "int[]"), ("b", "int[]")],
        "ret": "int[]",
        "py": """        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] < b[j]:
                i += 1
            elif a[i] > b[j]:
                j += 1
            else:
                if not res or res[-1] != a[i]:
                    res.append(a[i])
                i += 1
                j += 1
        return res""",
        "java": """        int na = a.length, nb = b.length;
        int[] buf = new int[Math.min(na, nb)];
        int i = 0, j = 0, k = 0;
        while (i < na && j < nb) {
            if (a[i] < b[j]) {
                i++;
            } else if (a[i] > b[j]) {
                j++;
            } else {
                if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
                i++;
                j++;
            }
        }
        return Arrays.copyOf(buf, k);""",
        "brute": """        return sorted(set(a) & set(b))""",
        "visible": [
            {"a": [1, 2, 2, 4, 6], "b": [2, 2, 3, 4, 4]},
            {"a": [1, 3, 5], "b": [2, 4, 6]},
            {"a": [-3, -3, 0, 5], "b": [-5, -3, 0, 0, 7]},
        ],
        "hidden": [
            {"a": [], "b": []},
            {"a": [], "b": [1, 2, 3]},
            {"a": [4], "b": [4]},
            {"a": [4], "b": [5]},
            {"a": [9, 9, 9], "b": [9, 9, 9, 9]},
            {"a": [-1000000000, 0, 1000000000], "b": [-1000000000, 1000000000]},
            {"a": [1, 2, 3, 4, 5], "b": [1, 2, 3, 4, 5]},
            {"a": _rng_sorted(2201, 2000, -400, 400), "b": _rng_sorted(2202, 2000, -400, 400)},
            {"a": _rng_sorted(2203, 3000, -1000000000, 1000000000), "b": _rng_sorted(2204, 3000, -1000000000, 1000000000)},
        ],
    },
    # 23
    {
        "slug": "23-symmetric-difference-of-sorted-arrays",
        "title": "Symmetric Difference of Two Sorted Arrays",
        "difficulty": "Easy",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Microsoft", "Salesforce", "Atlassian"],
        "desc": "Given two integer arrays `a` and `b` sorted in non-decreasing order (either may be empty or contain duplicates), return a new integer array containing all distinct elements that appear in `a` or `b`, but not in both, sorted in strictly increasing order.",
        "cons": [
            "0 <= a.length, b.length <= 10^5",
            "-10^9 <= a[i], b[i] <= 10^9",
            "Both a and b are sorted in non-decreasing order.",
        ],
        "hints": [
            "Walk `a` and `b` together with two pointers `i` and `j` just like the merge step of merge sort.",
            "When `a[i] == b[j]`, skip every duplicate equal to that shared value in both arrays so none of them enter the result; when one side is strictly smaller, emit it once (deduplicating against the previous output).",
        ],
        "explanations": [
            "2 and 4 appear in both arrays and are excluded; 1, 3, and 5 appear in only one array.",
            "Every distinct value appears in both arrays, so their symmetric difference is empty [].",
            "When b is empty, all distinct elements of a belong to the symmetric difference: [-4, 0, 2].",
        ],
        "time": "O(n + m)",
        "space": "O(n + m)",
        "method": "symmetricDifference",
        "params": [("a", "int[]"), ("b", "int[]")],
        "ret": "int[]",
        "py": """        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] < b[j]:
                if not res or res[-1] != a[i]:
                    res.append(a[i])
                i += 1
            elif a[i] > b[j]:
                if not res or res[-1] != b[j]:
                    res.append(b[j])
                j += 1
            else:
                v = a[i]
                while i < na and a[i] == v:
                    i += 1
                while j < nb and b[j] == v:
                    j += 1
        while i < na:
            if not res or res[-1] != a[i]:
                res.append(a[i])
            i += 1
        while j < nb:
            if not res or res[-1] != b[j]:
                res.append(b[j])
            j += 1
        return res""",
        "java": """        int na = a.length, nb = b.length;
        int[] buf = new int[na + nb];
        int i = 0, j = 0, k = 0;
        while (i < na && j < nb) {
            if (a[i] < b[j]) {
                if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
                i++;
            } else if (a[i] > b[j]) {
                if (k == 0 || buf[k - 1] != b[j]) buf[k++] = b[j];
                j++;
            } else {
                int v = a[i];
                while (i < na && a[i] == v) i++;
                while (j < nb && b[j] == v) j++;
            }
        }
        while (i < na) {
            if (k == 0 || buf[k - 1] != a[i]) buf[k++] = a[i];
            i++;
        }
        while (j < nb) {
            if (k == 0 || buf[k - 1] != b[j]) buf[k++] = b[j];
            j++;
        }
        return Arrays.copyOf(buf, k);""",
        "brute": """        return sorted(set(a) ^ set(b))""",
        "visible": [
            {"a": [1, 2, 2, 4], "b": [2, 3, 4, 4, 5]},
            {"a": [1, 1, 2], "b": [1, 2, 2]},
            {"a": [-4, -4, 0, 2], "b": []},
        ],
        "hidden": [
            {"a": [], "b": []},
            {"a": [], "b": [3, 3, 9]},
            {"a": [5], "b": [5]},
            {"a": [5], "b": [6]},
            {"a": [1, 3, 5], "b": [2, 4, 6]},
            {"a": [-1000000000, -1000000000, 0], "b": [0, 1000000000, 1000000000]},
            {"a": [1, 1, 2, 2, 3, 3], "b": [2, 2, 2]},
            {"a": _rng_sorted(2301, 2000, -300, 300), "b": _rng_sorted(2302, 2000, -300, 300)},
            {"a": _rng_sorted(2303, 3000, -1000000000, 1000000000), "b": _rng_sorted(2304, 3000, -1000000000, 1000000000)},
        ],
    },
    # 24
    {
        "slug": "24-count-merge-sort-comparisons",
        "title": "Count Merge Sort Comparisons",
        "difficulty": "Easy",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Amazon", "Adobe", "Bloomberg"],
        "desc": "Simulate standard top-down merge sort on `nums` and return the exact total number of element-to-element comparisons performed across all merge steps. Specifically, on subarray `[l..r]`: if `l >= r`, return immediately; otherwise let `mid = (l + r) // 2`, recursively sort `[l..mid]` and `[mid + 1..r]`, and merge them by comparing `left[i] <= right[j]` while both halves are non-empty (taking `left[i]` when `left[i] <= right[j]` and `right[j]` otherwise). Each evaluation of `left[i] <= right[j]` counts as 1 comparison; copying remaining elements after one half is exhausted performs 0 comparisons.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Implement exact top-down merge sort with `mid = (l + r) // 2` splitting into `[l..mid]` and `[mid + 1..r]`.",
            "Increment a 64-bit counter once per iteration of the `while (i <= mid && j <= r)` merge loop; do not count the tail copy loops.",
        ],
        "explanations": [
            "Sorting [1, 2, 3, 4]: merging [1],[2] takes 1 comparison, [3],[4] takes 1, and [1,2],[3,4] takes 2 comparisons before left runs out; total = 4.",
            "Sorting [3, 1, 2]: [3],[1] takes 1 comparison to produce [1,3]; merging [1,3] with [2] compares 1<=2 then 3<=2 (2 comparisons); total = 3.",
            "A single-element array requires 0 comparisons.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countMergeComparisons",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            comps = sort(l, mid) + sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                comps += 1
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return comps

        return sort(0, len(arr) - 1)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1);""",
        "java_helpers": """    private long sort(int[] arr, int[] tmp, int l, int r) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long comps = sort(arr, tmp, l, mid) + sort(arr, tmp, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            comps++;
            if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
            else tmp[k++] = arr[j++];
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return comps;
    }""",
        "brute": """        def rec(a: List[int]):
            n = len(a)
            if n <= 1:
                return a, 0
            left_len = (n + 1) // 2
            left, c1 = rec(a[:left_len])
            right, c2 = rec(a[left_len:])
            merged = []
            i = j = 0
            c = c1 + c2
            while i < len(left) and j < len(right):
                c += 1
                if left[i] <= right[j]:
                    merged.append(left[i])
                    i += 1
                else:
                    merged.append(right[j])
                    j += 1
            merged.extend(left[i:])
            merged.extend(right[j:])
            return merged, c

        _, total = rec(list(nums))
        return total""",
        "visible": [
            {"nums": [1, 2, 3, 4]},
            {"nums": [3, 1, 2]},
            {"nums": [42]},
        ],
        "hidden": [
            {"nums": [2, 1]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [4, 3, 2, 1]},
            {"nums": [1, 3, 2, 4]},
            {"nums": [2, 4, 1, 3, 5]},
            {"nums": [-10, 5, -20, 0, 15, -5, 10]},
            {"nums": [1000000000, -1000000000, 0, 1000000000, -1000000000]},
            {"nums": _rng_ints(2401, 2000, -10000, 10000)},
            {"nums": _rng_ints(2402, 4096, -1000000000, 1000000000)},
        ],
    },
    # 25
    {
        "slug": "25-count-ordered-pairs-difference-in-range",
        "title": "Count Ordered Pairs With Difference in Range",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": "Given an integer array `nums` of length `n` and two integers `lower` and `upper` (`lower <= upper`), return the total number of index pairs `(i, j)` with `0 <= i < j < n` such that `lower <= nums[j] - nums[i] <= upper`. Use 64-bit integer arithmetic so that differences and bounds do not overflow.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-2 * 10^9 <= lower <= upper <= 2 * 10^9",
        ],
        "hints": [
            "For a fixed `i` in the left half `[l..mid]`, we want all `j` in the sorted right half `[mid+1..r]` satisfying `nums[i] + lower <= nums[j] <= nums[i] + upper`.",
            "As `nums[i]` increases across the sorted left half, both the lower-bound pointer `lo` and upper-bound pointer `hi` in the sorted right half only move forward, giving `O(r - l + 1)` counting per merge level.",
        ],
        "explanations": [
            "Valid pairs (i, j) with 1 <= nums[j] - nums[i] <= 3 are (0,1) diff 2, (0,2) diff 1, (1,3) diff 2, and (2,3) diff 3; total = 4.",
            "With lower = upper = 0, we count pairs with equal values: (0,2) and (1,3), giving 2.",
            "No pair has a difference in [10, 20], so return 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countPairsInRange",
        "params": [("nums", "int[]"), ("lower", "int"), ("upper", "int")],
        "ret": "long",
        "py": """        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            lo = hi = mid + 1
            for i in range(l, mid + 1):
                need_lo = arr[i] + lower
                need_hi = arr[i] + upper
                while lo <= r and arr[lo] < need_lo:
                    lo += 1
                while hi <= r and arr[hi] <= need_hi:
                    hi += 1
                cnt += hi - lo
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, len(arr) - 1)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        return sort(arr, tmp, 0, n - 1, lower, upper);""",
        "java_helpers": """    private long sort(int[] arr, int[] tmp, int l, int r, long lower, long upper) {
        if (l >= r) return 0L;
        int mid = (l + r) >>> 1;
        long cnt = sort(arr, tmp, l, mid, lower, upper) + sort(arr, tmp, mid + 1, r, lower, upper);
        int lo = mid + 1, hi = mid + 1;
        for (int i = l; i <= mid; i++) {
            long needLo = (long) arr[i] + lower;
            long needHi = (long) arr[i] + upper;
            while (lo <= r && (long) arr[lo] < needLo) lo++;
            while (hi <= r && (long) arr[hi] <= needHi) hi++;
            cnt += (hi - lo);
        }
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
            else tmp[k++] = arr[j++];
        }
        while (i <= mid) tmp[k++] = arr[i++];
        while (j <= r) tmp[k++] = arr[j++];
        System.arraycopy(tmp, l, arr, l, r - l + 1);
        return cnt;
    }""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                d = nums[j] - a
                if lower <= d <= upper:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [1, 3, 2, 5], "lower": 1, "upper": 3},
            {"nums": [4, 2, 4, 2], "lower": 0, "upper": 0},
            {"nums": [5, 4, 3, 2], "lower": 10, "upper": 20},
        ],
        "hidden": [
            {"nums": [7], "lower": -5, "upper": 5},
            {"nums": [3, 3, 3, 3], "lower": 0, "upper": 0},
            {"nums": [3, 3, 3, 3], "lower": -1, "upper": 1},
            {"nums": [5, 4, 3, 2, 1], "lower": -3, "upper": -1},
            {"nums": [-1000000000, 1000000000, -1000000000], "lower": 2000000000, "upper": 2000000000},
            {"nums": [1000000000, -1000000000, 0], "lower": -2000000000, "upper": -1000000000},
            {"nums": [-5, 0, -5, 5, 0], "lower": -5, "upper": 5},
            {"nums": _rng_ints(2501, 1000, -1000, 1000), "lower": -200, "upper": 300},
            {"nums": _rng_ints(2502, 1500, -1000000000, 1000000000), "lower": -500000000, "upper": 500000000},
        ],
    },
    # 26
    {
        "slug": "26-count-good-triplets-in-an-array",
        "title": "Count Good Triplets in an Array",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": "You are given two 0-indexed integer arrays `nums1` and `nums2` of equal length `n`, both of which are permutations of `[0, 1, ..., n - 1]`. A good triplet is a set of 3 distinct values `(x, y, z)` that appear in strictly increasing index order in both `nums1` and `nums2`; that is, `pos1[x] < pos1[y] < pos1[z]` and `pos2[x] < pos2[y] < pos2[z]`. Return the total number of good triplets.",
        "cons": [
            "3 <= nums1.length == nums2.length <= 10^5",
            "nums1 and nums2 are permutations of [0, 1, ..., n - 1].",
        ],
        "hints": [
            "Map every value `v` to its position `pos2[v]` in `nums2`, and define `arr[i] = pos2[nums1[i]]`. A good triplet corresponds to indices `i < j < k` with `arr[i] < arr[j] < arr[k]`.",
            "Fix the middle index `j`. Use merge sort to compute `leftSmaller[j]` (count of `i < j` with `arr[i] < arr[j]`). Since `arr` is a permutation of `0..n-1`, the number of elements `> arr[j]` to its right is `(n - 1 - j) - (arr[j] - leftSmaller[j])`.",
        ],
        "explanations": [
            "The only value triplet appearing in increasing order in both [2,0,1,3] and [0,1,2,3] is (0, 1, 3).",
            "In [4,0,1,3,2] and [4,1,0,2,3], the 4 good triplets are (4,0,3), (4,0,2), (4,1,3), and (4,1,2).",
            "When nums2 is the reverse of nums1, no two values preserve order, so there are 0 good triplets.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "goodTriplets",
        "params": [("nums1", "int[]"), ("nums2", "int[]")],
        "ret": "long",
        "py": """        n = len(nums1)
        pos2 = [0] * n
        for i, v in enumerate(nums2):
            pos2[v] = i
        arr = [pos2[v] for v in nums1]

        left_smaller = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[idx[i]] < arr[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    left_smaller[idx[j]] += i - l
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                left_smaller[idx[j]] += mid - l + 1
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        ans = 0
        for j in range(n):
            ls = left_smaller[j]
            right_smaller = arr[j] - ls
            rg = (n - 1 - j) - right_smaller
            ans += ls * rg
        return ans""",
        "java": """        int n = nums1.length;
        int[] pos2 = new int[n];
        for (int i = 0; i < n; i++) pos2[nums2[i]] = i;
        int[] arr = new int[n];
        for (int i = 0; i < n; i++) arr[i] = pos2[nums1[i]];
        int[] leftSmaller = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(arr, idx, tmp, leftSmaller, 0, n - 1);
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            long ls = leftSmaller[j];
            long rightSmaller = arr[j] - ls;
            long rg = (n - 1 - j) - rightSmaller;
            ans += ls * rg;
        }
        return ans;""",
        "java_helpers": """    private void sort(int[] arr, int[] idx, int[] tmp, int[] leftSmaller, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(arr, idx, tmp, leftSmaller, l, mid);
        sort(arr, idx, tmp, leftSmaller, mid + 1, r);
        int i = l, j = mid + 1, k = l;
        while (i <= mid && j <= r) {
            if (arr[idx[i]] < arr[idx[j]]) {
                tmp[k++] = idx[i++];
            } else {
                leftSmaller[idx[j]] += (i - l);
                tmp[k++] = idx[j++];
            }
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) {
            leftSmaller[idx[j]] += (mid - l + 1);
            tmp[k++] = idx[j++];
        }
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }""",
        "brute": """        n = len(nums1)
        pos2 = [0] * n
        for i, v in enumerate(nums2):
            pos2[v] = i
        arr = [pos2[v] for v in nums1]
        ans = 0
        for j in range(1, n - 1):
            vj = arr[j]
            ls = 0
            for i in range(j):
                if arr[i] < vj:
                    ls += 1
            rg = 0
            for k in range(j + 1, n):
                if arr[k] > vj:
                    rg += 1
            ans += ls * rg
        return ans""",
        "visible": [
            {"nums1": [2, 0, 1, 3], "nums2": [0, 1, 2, 3]},
            {"nums1": [4, 0, 1, 3, 2], "nums2": [4, 1, 0, 2, 3]},
            {"nums1": [0, 1, 2, 3], "nums2": [3, 2, 1, 0]},
        ],
        "hidden": [
            {"nums1": [0, 1, 2], "nums2": [0, 1, 2]},
            {"nums1": [0, 1, 2], "nums2": [2, 1, 0]},
            {"nums1": [0, 1, 2], "nums2": [1, 0, 2]},
            {"nums1": [0, 1, 2, 3, 4], "nums2": [0, 1, 2, 3, 4]},
            {"nums1": [1, 0, 3, 2, 5, 4], "nums2": [0, 1, 2, 3, 4, 5]},
            {"nums1": [3, 0, 4, 1, 5, 2], "nums2": [0, 1, 2, 3, 4, 5]},
            {"nums1": [5, 4, 3, 2, 1, 0], "nums2": [5, 4, 3, 2, 1, 0]},
            {"nums1": _rng_perm(2601, 1000), "nums2": _rng_perm(2602, 1000)},
            {"nums1": _rng_perm(2603, 1500), "nums2": _rng_perm(2604, 1500)},
        ],
    },
    # 27
    {
        "slug": "27-count-strictly-decreasing-triplets",
        "title": "Count Strictly Decreasing Triplets",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Amazon", "Microsoft", "Goldman Sachs"],
        "desc": "Given an integer array `nums` of length `n` (which may contain duplicates or negative numbers), return the total number of index triplets `(i, j, k)` such that `0 <= i < j < k < n` and `nums[i] > nums[j] > nums[k]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Pivot on the middle index `j`: the number of strictly decreasing triplets centered at `j` is `leftGreater[j] * rightSmaller[j]`.",
            "Both `leftGreater[j]` and `rightSmaller[j]` can be accumulated in a single merge sort pass over indices using two linear scans before merging the sorted halves.",
        ],
        "explanations": [
            "In [5, 4, 3, 2], every combination of 3 indices forms a strictly decreasing triplet: C(4, 3) = 4.",
            "In [5, 2, 4, 1, 3], the strictly decreasing triplets are (5,2,1), (5,4,1), and (5,4,3), giving 3.",
            "Equal values are not strictly decreasing, so [3, 3, 2, 2, 1] has 2 * 2 * 1 = 4 triplets.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countDecreasingTriplets",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        n = len(nums)
        left_greater = [0] * n
        right_smaller = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and nums[idx[j]] < nums[idx[i]]:
                    j += 1
                right_smaller[idx[i]] += j - (mid + 1)
            i = l
            for j in range(mid + 1, r + 1):
                while i <= mid and nums[idx[i]] <= nums[idx[j]]:
                    i += 1
                left_greater[idx[j]] += mid - i + 1
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if nums[idx[i]] <= nums[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        ans = 0
        for j in range(n):
            ans += left_greater[j] * right_smaller[j]
        return ans""",
        "java": """        int n = nums.length;
        int[] leftGreater = new int[n];
        int[] rightSmaller = new int[n];
        int[] idx = new int[n];
        int[] tmp = new int[n];
        for (int i = 0; i < n; i++) idx[i] = i;
        sort(nums, idx, tmp, leftGreater, rightSmaller, 0, n - 1);
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            ans += (long) leftGreater[j] * rightSmaller[j];
        }
        return ans;""",
        "java_helpers": """    private void sort(int[] nums, int[] idx, int[] tmp, int[] lg, int[] rs, int l, int r) {
        if (l >= r) return;
        int mid = (l + r) >>> 1;
        sort(nums, idx, tmp, lg, rs, l, mid);
        sort(nums, idx, tmp, lg, rs, mid + 1, r);
        int j = mid + 1;
        for (int i = l; i <= mid; i++) {
            while (j <= r && nums[idx[j]] < nums[idx[i]]) j++;
            rs[idx[i]] += (j - (mid + 1));
        }
        int i = l;
        for (j = mid + 1; j <= r; j++) {
            while (i <= mid && nums[idx[i]] <= nums[idx[j]]) i++;
            lg[idx[j]] += (mid - i + 1);
        }
        i = l;
        j = mid + 1;
        int k = l;
        while (i <= mid && j <= r) {
            if (nums[idx[i]] <= nums[idx[j]]) tmp[k++] = idx[i++];
            else tmp[k++] = idx[j++];
        }
        while (i <= mid) tmp[k++] = idx[i++];
        while (j <= r) tmp[k++] = idx[j++];
        System.arraycopy(tmp, l, idx, l, r - l + 1);
    }""",
        "brute": """        n = len(nums)
        ans = 0
        for j in range(1, n - 1):
            vj = nums[j]
            lg = 0
            for i in range(j):
                if nums[i] > vj:
                    lg += 1
            rs = 0
            for k in range(j + 1, n):
                if nums[k] < vj:
                    rs += 1
            ans += lg * rs
        return ans""",
        "visible": [
            {"nums": [5, 4, 3, 2]},
            {"nums": [5, 2, 4, 1, 3]},
            {"nums": [3, 3, 2, 2, 1]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [2, 1]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-1, -2, -3, -4]},
            {"nums": [1000000000, 0, -1000000000, -1000000000]},
            {"nums": [6, 5, 6, 4, 5, 3, 4, 2]},
            {"nums": list(range(1000, 0, -1))},
            {"nums": _rng_ints(2701, 1500, -1000000000, 1000000000)},
        ],
    },
    # 28
    {
        "slug": "28-merge-sorted-runs",
        "title": "Merge Sorted Runs",
        "difficulty": "Medium",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Apple", "Microsoft", "Oracle"],
        "desc": "Given an integer array `nums` (which may be empty or partially sorted), sort `nums` in non-decreasing order using natural merge sort: first scan `nums` to locate all maximal contiguous non-decreasing runs, then repeatedly merge adjacent pairs of runs in passes until a single sorted run remains. Return the sorted array.",
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Scan left to right to record run boundaries `[start, end)`: a run ends at index `i` whenever `nums[i] > nums[i + 1]` (or at `n - 1`).",
            "In each pass, merge run pairs `(0, 1), (2, 3), ...` into a scratch buffer (carrying over an odd last run as-is) and swap buffers; after `ceil(log2(r))` passes on `r` runs, the array is sorted.",
        ],
        "explanations": [
            "The maximal runs are [1, 4, 7], [2, 5, 6], and [0, 3]; pairwise merging yields [0, 1, 2, 3, 4, 5, 6, 7].",
            "The array is already a single non-decreasing run, so 0 merges are needed.",
            "In a strictly decreasing array each element is its own run of length 1, merging to [1, 2, 3, 4, 5].",
        ],
        "time": "O(n log r)",
        "space": "O(n)",
        "method": "mergeSortedRuns",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        if n <= 1:
            return list(nums)
        arr = list(nums)
        tmp = [0] * n

        runs: List[int] = [0]
        for i in range(1, n):
            if arr[i] < arr[i - 1]:
                runs.append(i)
        runs.append(n)

        while len(runs) > 2:
            next_runs = [0]
            num_runs = len(runs) - 1
            for r_idx in range(0, num_runs, 2):
                l = runs[r_idx]
                if r_idx + 1 < num_runs:
                    mid = runs[r_idx + 1]
                    end = runs[r_idx + 2]
                    i, j, k = l, mid, l
                    while i < mid and j < end:
                        if arr[i] <= arr[j]:
                            tmp[k] = arr[i]
                            i += 1
                        else:
                            tmp[k] = arr[j]
                            j += 1
                        k += 1
                    while i < mid:
                        tmp[k] = arr[i]
                        i += 1
                        k += 1
                    while j < end:
                        tmp[k] = arr[j]
                        j += 1
                        k += 1
                    next_runs.append(end)
                else:
                    end = runs[r_idx + 1]
                    tmp[l:end] = arr[l:end]
                    next_runs.append(end)
            arr, tmp = tmp, arr
            runs = next_runs

        return arr""",
        "java": """        int n = nums.length;
        if (n <= 1) return Arrays.copyOf(nums, n);
        int[] arr = Arrays.copyOf(nums, n);
        int[] tmp = new int[n];
        int[] runs = new int[n + 1];
        int rc = 0;
        runs[rc++] = 0;
        for (int i = 1; i < n; i++) {
            if (arr[i] < arr[i - 1]) runs[rc++] = i;
        }
        runs[rc++] = n;

        int[] nextRuns = new int[n + 1];
        while (rc > 2) {
            int nrc = 0;
            nextRuns[nrc++] = 0;
            int numRuns = rc - 1;
            for (int rIdx = 0; rIdx < numRuns; rIdx += 2) {
                int l = runs[rIdx];
                if (rIdx + 1 < numRuns) {
                    int mid = runs[rIdx + 1];
                    int end = runs[rIdx + 2];
                    int i = l, j = mid, k = l;
                    while (i < mid && j < end) {
                        if (arr[i] <= arr[j]) tmp[k++] = arr[i++];
                        else tmp[k++] = arr[j++];
                    }
                    while (i < mid) tmp[k++] = arr[i++];
                    while (j < end) tmp[k++] = arr[j++];
                    nextRuns[nrc++] = end;
                } else {
                    int end = runs[rIdx + 1];
                    System.arraycopy(arr, l, tmp, l, end - l);
                    nextRuns[nrc++] = end;
                }
            }
            int[] sw = arr; arr = tmp; tmp = sw;
            int[] sr = runs; runs = nextRuns; nextRuns = sr;
            rc = nrc;
        }
        return arr;""",
        "brute": """        return sorted(nums)""",
        "visible": [
            {"nums": [1, 4, 7, 2, 5, 6, 0, 3]},
            {"nums": [-2, 0, 0, 3, 8]},
            {"nums": [5, 4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [11]},
            {"nums": [2, 1]},
            {"nums": [6, 6, 6, 6, 6]},
            {"nums": [10, 20, 30, -10, 0, 5, 1000000000, -1000000000]},
            {"nums": [1, 2, 3, 1, 2, 3, 1, 2, 3]},
            {"nums": [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5]},
            {"nums": _rng_runs(2801, 20, 50, 150, -10000, 10000)},
            {"nums": _rng_ints(2802, 3000, -1000000000, 1000000000)},
        ],
    },
    # 29
    {
        "slug": "29-count-inversions-within-distance-k",
        "title": "Count Inversions Within Distance K",
        "difficulty": "Hard",
        "subtopic": "Merge Sort",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": "Given an integer array `nums` of length `n` and a positive integer `k`, return the total number of index pairs `(i, j)` such that `0 <= i < j < n`, `j - i <= k`, and `nums[i] > nums[j]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Coordinate-compress the values of `nums` into ranks `1..m` by sorting the unique values.",
            "Sweep `j` from `0` to `n - 1` while maintaining the frequencies of the sliding window `[max(0, j - k) .. j - 1]` in a Fenwick tree (Binary Indexed Tree); the number of window elements strictly greater than `nums[j]` is `windowSize - prefixSum(rank[nums[j]])`.",
        ],
        "explanations": [
            "For [5, 3, 2, 4, 1] with k = 2, valid pairs within distance 2 are (5,3), (5,2), (3,2), (2,1), and (4,1) — 5 pairs; (5,4), (5,1), and (3,1) are farther than k = 2 apart.",
            "With k = 1, only adjacent inversions count: (4,2) and (3,1), giving 2.",
            "When k >= n - 1, all inversions count; [3, 2, 1] has 3 inversions.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "countBoundedInversions",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        rank = {v: i + 1 for i, v in enumerate(vals)}
        bit = [0] * (m + 1)

        def add(i: int, delta: int) -> None:
            while i <= m:
                bit[i] += delta
                i += i & -i

        def query(i: int) -> int:
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        ans = 0
        for j, x in enumerate(nums):
            if j > k:
                add(rank[nums[j - k - 1]], -1)
            r = rank[x]
            win = j if j < k else k
            ans += win - query(r)
            add(r, 1)
        return ans""",
        "java": """        int n = nums.length;
        int[] sorted = Arrays.copyOf(nums, n);
        Arrays.sort(sorted);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || sorted[i] != sorted[i - 1]) sorted[m++] = sorted[i];
        }
        int[] bit = new int[m + 1];
        long ans = 0L;
        for (int j = 0; j < n; j++) {
            if (j > k) {
                int oldR = Arrays.binarySearch(sorted, 0, m, nums[j - k - 1]) + 1;
                add(bit, m, oldR, -1);
            }
            int r = Arrays.binarySearch(sorted, 0, m, nums[j]) + 1;
            int win = Math.min(j, k);
            ans += (win - query(bit, r));
            add(bit, m, r, 1);
        }
        return ans;""",
        "java_helpers": """    private void add(int[] bit, int m, int i, int delta) {
        for (; i <= m; i += i & -i) bit[i] += delta;
    }

    private int query(int[] bit, int i) {
        int s = 0;
        for (; i > 0; i -= i & -i) s += bit[i];
        return s;
    }""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            lim = min(n, i + k + 1)
            for j in range(i + 1, lim):
                if a > nums[j]:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [5, 3, 2, 4, 1], "k": 2},
            {"nums": [4, 2, 3, 1], "k": 1},
            {"nums": [3, 2, 1], "k": 5},
        ],
        "hidden": [
            {"nums": [10], "k": 1},
            {"nums": [5, 5, 5, 5, 5], "k": 3},
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [5, 4, 3, 2, 1], "k": 1},
            {"nums": [5, 4, 3, 2, 1], "k": 4},
            {"nums": [-10, -20, -10, -30, 0, -5], "k": 2},
            {"nums": [1000000000, -1000000000, 1000000000, -1000000000], "k": 2},
            {"nums": _rng_ints(2901, 1500, -100, 100), "k": 50},
            {"nums": _rng_ints(2902, 1500, -1000000000, 1000000000), "k": 2000},
        ],
    },
    # 30
    {
        "slug": "30-check-array-sorted-with-at-most-one-swap",
        "title": "Check If Array Can Be Sorted With One Swap",
        "difficulty": "Easy",
        "subtopic": "Merge Sort",
        "companies": ["Amazon", "Microsoft", "Meta", "Adobe"],
        "desc": "Given an integer array `nums` of length `n` (which may contain duplicates), return `true` if `nums` can be sorted in non-decreasing order by performing at most one swap of two elements at any two indices `i` and `j`, and `false` otherwise.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Let `s` be the sorted copy of `nums`. If swapping two indices `i` and `j` turns `nums` into `s`, then `nums` and `s` can differ in at most 2 positions.",
            "Conversely, because `nums` and `s` contain the exact same multiset of values, if they differ at 0 positions the array is already sorted, and if they differ at exactly 2 positions `i` and `j`, swapping `nums[i]` and `nums[j]` is guaranteed to make `nums == s` — even when duplicates exist.",
        ],
        "explanations": [
            "Swapping index 1 (5) and index 3 (2) turns [1, 5, 3, 2, 6] into [1, 2, 3, 5, 6].",
            "Swapping index 0 (3) and index 3 (1) turns [3, 2, 2, 1] into [1, 2, 2, 3].",
            "[2, 3, 1] differs from [1, 2, 3] in all 3 positions, so one swap cannot sort it.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "canSortWithOneSwap",
        "params": [("nums", "int[]")],
        "ret": "boolean",
        "py": """        s = sorted(nums)
        diff = 0
        for a, b in zip(nums, s):
            if a != b:
                diff += 1
                if diff > 2:
                    return False
        return True""",
        "java": """        int[] s = Arrays.copyOf(nums, nums.length);
        Arrays.sort(s);
        int diff = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] != s[i]) {
                diff++;
                if (diff > 2) return false;
            }
        }
        return true;""",
        "brute": """        n = len(nums)
        arr = list(nums)
        bad = 0
        for k in range(n - 1):
            if arr[k] > arr[k + 1]:
                bad += 1
        if bad == 0:
            return True
        for i in range(n):
            for j in range(i + 1, n):
                if arr[i] == arr[j]:
                    continue
                edges = set()
                for e in (i - 1, i, j - 1, j):
                    if 0 <= e < n - 1:
                        edges.add(e)
                before = sum(1 for e in edges if arr[e] > arr[e + 1])
                arr[i], arr[j] = arr[j], arr[i]
                after = sum(1 for e in edges if arr[e] > arr[e + 1])
                arr[i], arr[j] = arr[j], arr[i]
                if bad - before + after == 0:
                    return True
        return False""",
        "visible": [
            {"nums": [1, 5, 3, 2, 6]},
            {"nums": [3, 2, 2, 1]},
            {"nums": [2, 3, 1]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [2, 2, 1]},
            {"nums": [3, 1, 1]},
            {"nums": [1, 2, 2, 1, 1]},
            {"nums": [-1000000000, 1000000000, 0]},
            {"nums": _rng_one_swap_sorted(3001, 600, -1000, 1000, False)},
            {"nums": _rng_one_swap_sorted(3002, 600, -1000, 1000, True)},
        ],
    },
    # 31
    {
        "slug": "31-kth-smallest-element-in-array",
        "title": "Kth Smallest Element in an Array",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Apple"],
        "desc": "Given an integer array `nums` of length `n` and an integer `k` (`1 <= k <= n`), return the `k`-th smallest element in `nums` (1-indexed, counting duplicates; i.e., the element at index `k - 1` if `nums` were sorted in non-decreasing order). Aim for `O(n)` average time complexity using Quickselect.",
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Use Quickselect: choose a random pivot, partition `nums[lo..hi]` around it, and discard the half that cannot contain index `k - 1`.",
            "Using 3-way (Dutch National Flag) partitioning `< pivot`, `== pivot`, `> pivot` avoids `O(n^2)` degradation when the array has many duplicate elements.",
        ],
        "explanations": [
            "Sorted array is [3, 4, 7, 10, 15, 20]; the 3rd smallest element is 7.",
            "Sorted array is [1, 2, 2, 3, 3]; the 4th smallest element (counting duplicates) is 3.",
            "For a single-element array with k = 1, the answer is that element (-5).",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "kthSmallest",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        arr = list(nums)
        target = k - 1
        lo, hi = 0, len(arr) - 1
        rng = random.Random(42)
        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                return pivot
        return arr[target]""",
        "java": """        int[] arr = Arrays.copyOf(nums, nums.length);
        int target = k - 1;
        int lo = 0, hi = arr.length - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (arr[i] > pivot) {
                    int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else return pivot;
        }
        return arr[target];""",
        "brute": """        return sorted(nums)[k - 1]""",
        "visible": [
            {"nums": [7, 10, 4, 3, 20, 15], "k": 3},
            {"nums": [3, 2, 1, 3, 2], "k": 4},
            {"nums": [-5], "k": 1},
        ],
        "hidden": [
            {"nums": [9, 9, 9, 9, 9], "k": 3},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
            {"nums": [-1000000000, 1000000000, 0, -500000000], "k": 2},
            {"nums": [7] * 500 + [3] * 500 + [9] * 500, "k": 501},
            {"nums": [10, -10, 20, -20, 0], "k": 3},
            {"nums": _rng_ints(3101, 2500, -100, 100), "k": 1234},
            {"nums": _rng_ints(3102, 3500, -1000000000, 1000000000), "k": 2789},
        ],
    },
    # 32
    {
        "slug": "32-k-closest-points-to-origin",
        "title": "K Closest Points to Origin",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Meta", "Amazon", "Google", "Uber", "Apple"],
        "desc": "Given an array of `points` where `points[i] = [xi, yi]` represents a point on the XY-plane and an integer `k`, return the `k` closest points to the origin `(0, 0)` measured by Euclidean distance `sqrt(xi^2 + yi^2)`. You may return the `k` points in any order. Every test case guarantees that the set of `k` closest points is unique (no tie at the `k`-th distance boundary).",
        "cons": [
            "1 <= k <= points.length <= 10^4",
            "points[i].length == 2",
            "-10^4 <= xi, yi <= 10^4",
            "The set of k closest points is unique.",
        ],
        "hints": [
            "You do not need to compute square roots: comparing squared Euclidean distances `x*x + y*y` preserves exact distance order.",
            "Use Quickselect on squared distances to partition the `k` smallest-distance points into the prefix `points[0..k-1]` in `O(n)` average time.",
        ],
        "explanations": [
            "Squared distances are 10 for [1,3] and 8 for [-2,2], so the single closest point is [-2,2].",
            "Squared distances are 18 for [3,3], 26 for [5,-1], and 20 for [-2,4]; the 2 closest are [3,3] and [-2,4].",
            "When k equals the number of points, all points are returned.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "compare": "sorted",
        "method": "kClosest",
        "params": [("points", "int[][]"), ("k", "int")],
        "ret": "int[][]",
        "py": """        pts = [list(p) for p in points]
        n = len(pts)
        if k == n:
            return pts

        def dist(p: List[int]) -> int:
            return p[0] * p[0] + p[1] * p[1]

        lo, hi = 0, n - 1
        target = k - 1
        rng = random.Random(42)
        while lo <= hi:
            pivot = dist(pts[rng.randint(lo, hi)])
            lt, i, gt = lo, lo, hi
            while i <= gt:
                d = dist(pts[i])
                if d < pivot:
                    pts[lt], pts[i] = pts[i], pts[lt]
                    lt += 1
                    i += 1
                elif d > pivot:
                    pts[i], pts[gt] = pts[gt], pts[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                break
        return pts[:k]""",
        "java": """        int n = points.length;
        int[][] pts = new int[n][];
        for (int i = 0; i < n; i++) pts[i] = new int[]{points[i][0], points[i][1]};
        if (k == n) return pts;
        int lo = 0, hi = n - 1, target = k - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            long pivot = dist(pts[lo + rng.nextInt(hi - lo + 1)]);
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                long d = dist(pts[i]);
                if (d < pivot) {
                    int[] t = pts[lt]; pts[lt] = pts[i]; pts[i] = t;
                    lt++; i++;
                } else if (d > pivot) {
                    int[] t = pts[i]; pts[i] = pts[gt]; pts[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else break;
        }
        return Arrays.copyOf(pts, k);""",
        "java_helpers": """    private long dist(int[] p) {
        return (long) p[0] * p[0] + (long) p[1] * p[1];
    }""",
        "brute": """        return sorted(points, key=lambda p: p[0] * p[0] + p[1] * p[1])[:k]""",
        "visible": [
            {"points": [[1, 3], [-2, 2]], "k": 1},
            {"points": [[3, 3], [5, -1], [-2, 4]], "k": 2},
            {"points": [[0, 1], [1, 0]], "k": 2},
        ],
        "hidden": [
            {"points": [[0, 0]], "k": 1},
            {"points": [[0, 0], [1, 1], [-1, 1], [2, 2]], "k": 3},
            {"points": [[10000, 10000], [-10000, -9998], [9999, 10000], [0, 1]], "k": 2},
            {"points": [[5, 0], [4, 0], [3, 0], [2, 0], [1, 0]], "k": 3},
            {"points": [[1, 0], [2, 0], [3, 0], [4, 0], [5, 0]], "k": 2},
            {"points": [[2, 2], [-2, 2], [2, -2], [-2, -2], [1, 0], [5, 5]], "k": 5},
            {"points": [[-3, -4], [0, -2], [1, 1], [6, 8], [-1, 0]], "k": 3},
            {"points": _rng_unique_k_closest(3201, 1000, 250, 5000), "k": 250},
            {"points": _rng_unique_k_closest(3202, 1500, 700, 10000), "k": 700},
        ],
    },
    # 33
    {
        "slug": "33-minimum-moves-to-equal-array-elements-ii",
        "title": "Minimum Moves to Equal Array Elements II",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": "Given an integer array `nums` of length `n`, return the minimum number of moves required to make all array elements equal, where in a single move you can increment or decrement one element by `1`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "The sum of absolute deviations `sum(|nums[i] - x|)` is minimized when `x` is a median of `nums` (for even `n`, any value between the two middle sorted elements gives the exact same minimum).",
            "Find the median in `O(n)` average time with 3-way randomized Quickselect, then sum `|nums[i] - median|` using a 64-bit integer.",
        ],
        "explanations": [
            "The median of [1, 2, 3] is 2: moving 1 -> 2 and 3 -> 2 takes 2 moves.",
            "Sorted array is [1, 2, 9, 10]; targeting any value in [2, 9] (e.g. 9) costs |1-9|+|2-9|+|9-9|+|10-9| = 16.",
            "All elements are already equal, so 0 moves are required.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minMoves2",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        arr = list(nums)
        target = len(arr) // 2
        lo, hi = 0, len(arr) - 1
        rng = random.Random(42)
        median = arr[0]
        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                median = pivot
                break
        return sum(abs(x - median) for x in arr)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int target = n / 2;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        int median = arr[0];
        while (lo <= hi) {
            int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (arr[i] > pivot) {
                    int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else {
                median = pivot;
                break;
            }
        }
        long moves = 0L;
        for (int x : arr) moves += Math.abs((long) x - median);
        return moves;""",
        "brute": """        s = sorted(nums)
        m = s[len(s) // 2]
        return sum(abs(x - m) for x in s)""",
        "visible": [
            {"nums": [1, 2, 3]},
            {"nums": [1, 10, 2, 9]},
            {"nums": [5, 5, 5]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [-10, 10]},
            {"nums": [-1000000000, 1000000000]},
            {"nums": [-1000000000, -1000000000, 1000000000, 1000000000]},
            {"nums": [1, 2, 3, 4, 5, 6, 7]},
            {"nums": [7, 6, 5, 4, 3, 2, 1]},
            {"nums": [-5, -5, -5, 100, 100]},
            {"nums": _rng_ints(3301, 2500, -1000, 1000)},
            {"nums": _rng_ints(3302, 3000, -1000000000, 1000000000)},
        ],
    },
    # 34
    {
        "slug": "34-weighted-median-minimum-distance",
        "title": "Minimum Weighted Distance to Meeting Point",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Google", "Amazon", "Uber", "Goldman Sachs"],
        "desc": "You are given `n` points on a 1D line at integer coordinates `pos[i]` with positive integer weights `weights[i]`. Choose an integer meeting point `x` that minimizes the total weighted distance `sum(weights[i] * |pos[i] - x|)` over all `0 <= i < n`, and return this minimum total weighted distance.",
        "cons": [
            "1 <= pos.length == weights.length <= 10^5",
            "-10^6 <= pos[i] <= 10^6",
            "1 <= weights[i] <= 10^6",
        ],
        "hints": [
            "Just as the unweighted L1 distance is minimized at the median, the weighted L1 distance is minimized at the weighted median: the coordinate where cumulative weight reaches at least `(totalWeight + 1) // 2`.",
            "Adapt 3-way randomized Quickselect to sum the weights of the `< pivot` and `== pivot` partitions so you find the weighted median in `O(n)` average time.",
        ],
        "explanations": [
            "Total weight is 6; cumulative weight reaches 3 at pos = 5 (weight 1 at 1, weight 3 at 5), giving cost 1*4 + 3*0 + 2*5 = 14.",
            "Heavy weight 10 at pos = 2 pulls the weighted median to 2, yielding cost 10*0 + 1*8 = 8.",
            "With a single point, choosing x = pos[0] gives distance 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minWeightedDistance",
        "params": [("pos", "int[]"), ("weights", "int[]")],
        "ret": "long",
        "py": """        n = len(pos)
        idx = list(range(n))
        total_w = sum(weights)
        target = (total_w + 1) // 2
        lo, hi = 0, n - 1
        rng = random.Random(42)
        median = pos[0]
        while lo <= hi:
            pivot = pos[idx[rng.randint(lo, hi)]]
            lt, i, gt = lo, lo, hi
            left_w = eq_w = 0
            while i <= gt:
                v = pos[idx[i]]
                if v < pivot:
                    left_w += weights[idx[i]]
                    idx[lt], idx[i] = idx[i], idx[lt]
                    lt += 1
                    i += 1
                elif v > pivot:
                    idx[i], idx[gt] = idx[gt], idx[i]
                    gt -= 1
                else:
                    eq_w += weights[idx[i]]
                    i += 1
            if target <= left_w:
                hi = lt - 1
            elif target <= left_w + eq_w:
                median = pivot
                break
            else:
                target -= left_w + eq_w
                lo = gt + 1
        return sum(weights[i] * abs(pos[i] - median) for i in range(n))""",
        "java": """        int n = pos.length;
        int[] idx = new int[n];
        long totalW = 0L;
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            totalW += weights[i];
        }
        long target = (totalW + 1) / 2;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        int median = pos[0];
        while (lo <= hi) {
            int pivot = pos[idx[lo + rng.nextInt(hi - lo + 1)]];
            int lt = lo, i = lo, gt = hi;
            long leftW = 0L, eqW = 0L;
            while (i <= gt) {
                int v = pos[idx[i]];
                if (v < pivot) {
                    leftW += weights[idx[i]];
                    int t = idx[lt]; idx[lt] = idx[i]; idx[i] = t;
                    lt++; i++;
                } else if (v > pivot) {
                    int t = idx[i]; idx[i] = idx[gt]; idx[gt] = t;
                    gt--;
                } else {
                    eqW += weights[idx[i]];
                    i++;
                }
            }
            if (target <= leftW) {
                hi = lt - 1;
            } else if (target <= leftW + eqW) {
                median = pivot;
                break;
            } else {
                target -= (leftW + eqW);
                lo = gt + 1;
            }
        }
        long ans = 0L;
        for (int i = 0; i < n; i++) {
            ans += (long) weights[i] * Math.abs((long) pos[i] - median);
        }
        return ans;""",
        "brute": """        pairs = sorted(zip(pos, weights))
        total_w = sum(weights)
        half = (total_w + 1) // 2
        cum = 0
        med = pairs[0][0]
        for p, w in pairs:
            cum += w
            if cum >= half:
                med = p
                break
        return sum(w * abs(p - med) for p, w in pairs)""",
        "visible": [
            {"pos": [1, 5, 10], "weights": [1, 3, 2]},
            {"pos": [2, 10], "weights": [10, 1]},
            {"pos": [-7], "weights": [5]},
        ],
        "hidden": [
            {"pos": [0, 10], "weights": [5, 5]},
            {"pos": [3, 3, 3], "weights": [2, 4, 6]},
            {"pos": [-1000000, 1000000], "weights": [1000000, 1000000]},
            {"pos": [10, 1, 5, 1, 10], "weights": [2, 5, 1, 4, 3]},
            {"pos": [-50, -20, 0, 30, 100], "weights": [1, 1, 1, 1, 10]},
            {"pos": [-1000000, 0, 1000000], "weights": [1000000, 1, 999999]},
            {"pos": [5, 4, 3, 2, 1], "weights": [1, 2, 3, 4, 5]},
            {"pos": _rng_ints(3401, 2000, -1000, 1000), "weights": _rng_ints(3402, 2000, 1, 1000)},
            {"pos": _rng_ints(3403, 2500, -1000000, 1000000), "weights": _rng_ints(3404, 2500, 1, 1000000)},
        ],
    },
    # 35
    {
        "slug": "35-widest-vertical-area-between-points",
        "title": "Widest Vertical Area Between Two Points",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Google", "Amazon", "Meta", "Apple"],
        "desc": "Given `n` points on a 2D plane where `points[i] = [xi, yi]`, return the widest vertical area between two points such that no points lie strictly inside the area. A vertical area extends infinitely along the y-axis, so its width depends only on the horizontal gap `x[i] - x[i - 1]` between consecutive points after sorting by x-coordinate.",
        "cons": [
            "2 <= points.length <= 10^5",
            "points[i].length == 2",
            "0 <= xi, yi <= 10^9",
        ],
        "hints": [
            "The y-coordinates do not affect the width of an infinitely tall vertical strip — only the x-coordinates matter.",
            "Extract all x-coordinates, sort them in non-decreasing order, and return the maximum difference between adjacent x-coordinates.",
        ],
        "explanations": [
            "Sorted x-coordinates are [7, 8, 9, 9]; the maximum consecutive gap is 8 - 7 = 1 (or 9 - 8 = 1).",
            "Sorted x-coordinates are [1, 1, 3, 5, 8, 9]; the widest gap is 8 - 5 = 3.",
            "All points share x = 4, so the maximum vertical gap is 0.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "maxWidthOfVerticalArea",
        "params": [("points", "int[][]")],
        "ret": "int",
        "py": """        xs = sorted(p[0] for p in points)
        best = 0
        for i in range(1, len(xs)):
            gap = xs[i] - xs[i - 1]
            if gap > best:
                best = gap
        return best""",
        "java": """        int n = points.length;
        int[] xs = new int[n];
        for (int i = 0; i < n; i++) xs[i] = points[i][0];
        Arrays.sort(xs);
        int best = 0;
        for (int i = 1; i < n; i++) {
            int gap = xs[i] - xs[i - 1];
            if (gap > best) best = gap;
        }
        return best;""",
        "brute": """        xs = sorted(set(p[0] for p in points))
        if len(xs) < 2:
            return 0
        return max(xs[i] - xs[i - 1] for i in range(1, len(xs)))""",
        "visible": [
            {"points": [[8, 7], [9, 9], [7, 4], [9, 7]]},
            {"points": [[3, 1], [9, 0], [1, 0], [1, 4], [5, 3], [8, 8]]},
            {"points": [[4, 1], [4, 10], [4, 3]]},
        ],
        "hidden": [
            {"points": [[0, 0], [1000000000, 1000000000]]},
            {"points": [[5, 2], [5, 9]]},
            {"points": [[1, 1], [2, 2], [3, 3], [4, 4]]},
            {"points": [[100, 0], [50, 1], [10, 2], [0, 3]]},
            {"points": [[10, 5], [10, 6], [25, 1], [25, 2], [26, 3]]},
            {"points": [[0, 10], [999999999, 0], [1000000000, 5]]},
            {"points": [[7, 0], [14, 1], [21, 2], [28, 3], [35, 4]]},
            {"points": _rng_points_nonneg(3501, 1500, 10000)},
            {"points": _rng_points_nonneg(3502, 2000, 1000000000)},
        ],
    },
    # 36
    {
        "slug": "36-lomuto-partition-single-pass",
        "title": "Lomuto Partition Single Pass",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Microsoft", "Oracle", "Salesforce"],
        "desc": "Perform one standard Lomuto partition pass on `nums` using the last element `pivot = nums[n - 1]` as the pivot: initialize `store = 0`, iterate `j` from `0` to `n - 2`, and whenever `nums[j] <= pivot`, swap `nums[store]` with `nums[j]` and increment `store`. After the loop finishes, swap `nums[store]` with `nums[n - 1]`. Return the resulting array.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Maintain the invariant that `nums[0..store-1]` holds elements `<= pivot` and `nums[store..j-1]` holds elements `> pivot`.",
            "Remember to use `<=` (not `<`) when comparing `nums[j]` against `pivot`, and perform the final swap between `store` and `n - 1`.",
        ],
        "explanations": [
            "With pivot = 4: elements <= 4 (2 and 1) move to indices 0 and 1, then 4 swaps with 7 at store = 2, giving [2, 1, 4, 8, 5, 7].",
            "Every element is <= 5, so each element swaps with itself and the array remains [1, 2, 3, 4, 5].",
            "Every element before the last is > 1, so store stays 0 and 1 swaps with 5, yielding [1, 4, 3, 2, 5].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "lomutoPartition",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        arr = list(nums)
        n = len(arr)
        pivot = arr[n - 1]
        store = 0
        for j in range(n - 1):
            if arr[j] <= pivot:
                arr[store], arr[j] = arr[j], arr[store]
                store += 1
        arr[store], arr[n - 1] = arr[n - 1], arr[store]
        return arr""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int pivot = arr[n - 1];
        int store = 0;
        for (int j = 0; j < n - 1; j++) {
            if (arr[j] <= pivot) {
                int t = arr[store]; arr[store] = arr[j]; arr[j] = t;
                store++;
            }
        }
        int t = arr[store]; arr[store] = arr[n - 1]; arr[n - 1] = t;
        return arr;""",
        "brute": """        arr = list(nums)
        n = len(arr)
        pivot = arr[-1]
        store = 0
        for j in range(n - 1):
            if arr[j] <= pivot:
                arr[store], arr[j] = arr[j], arr[store]
                store += 1
        arr[store], arr[-1] = arr[-1], arr[store]
        assert arr[store] == pivot
        assert all(x <= pivot for x in arr[:store])
        assert all(x > pivot for x in arr[store + 1:])
        return arr""",
        "visible": [
            {"nums": [2, 8, 7, 1, 5, 4]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": [99]},
            {"nums": [3, 3, 3, 3]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [10, 5, 5, 1, 5, 9, 5]},
            {"nums": [-5, 10, -10, 0, -5, 3, -5]},
            {"nums": [1000000000, -1000000000, 0]},
            {"nums": _rng_ints(3601, 2000, -50, 50)},
            {"nums": _rng_ints(3602, 3000, -1000000000, 1000000000)},
        ],
    },
    # 37
    {
        "slug": "37-the-k-strongest-values-in-an-array",
        "title": "The K Strongest Values in an Array",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Google", "Amazon", "Meta", "Adobe"],
        "desc": "Given an integer array `arr` of length `n` and an integer `k` (`1 <= k <= n`), let `m` be the lower median of `arr`, defined as `sorted(arr)[(n - 1) // 2]`. A value `a` is said to be stronger than a value `b` if `|a - m| > |b - m|`, or if `|a - m| == |b - m|` and `a > b`. Return an integer array containing the `k` strongest values in `arr`, ordered from strongest to weakest.",
        "cons": [
            "1 <= k <= arr.length <= 10^5",
            "-10^5 <= arr[i] <= 10^5",
        ],
        "hints": [
            "First sort `arr` in non-decreasing order so the lower median is `m = arr[(n - 1) // 2]`.",
            "In a sorted array, the strongest remaining element is always at either the left end `l` or the right end `r`; compare `m - arr[l]` vs `arr[r] - m` (breaking ties in favor of `arr[r]`, which is larger) and emit `k` elements.",
        ],
        "explanations": [
            "Sorted arr is [1, 2, 3, 4, 5], lower median m = 3; 5 and 1 both have distance 2 from 3, and 5 > 1, so return [5, 1].",
            "Sorted arr is [6, 6, 7, 7, 8, 11], lower median m = 7; the 5 strongest in order are [11, 8, 6, 6, 7].",
            "All elements equal 1 so every element has distance 0 from m = 1; returning k = 2 elements gives [1, 1].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "getStrongest",
        "params": [("arr", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        s = sorted(arr)
        n = len(s)
        m = s[(n - 1) // 2]
        l, r = 0, n - 1
        res = [0] * k
        for idx in range(k):
            if m - s[l] > s[r] - m:
                res[idx] = s[l]
                l += 1
            else:
                res[idx] = s[r]
                r -= 1
        return res""",
        "java": """        int n = arr.length;
        int[] s = Arrays.copyOf(arr, n);
        Arrays.sort(s);
        int m = s[(n - 1) / 2];
        int l = 0, r = n - 1;
        int[] res = new int[k];
        for (int idx = 0; idx < k; idx++) {
            if (m - s[l] > s[r] - m) {
                res[idx] = s[l++];
            } else {
                res[idx] = s[r--];
            }
        }
        return res;""",
        "brute": """        s = sorted(arr)
        m = s[(len(s) - 1) // 2]
        return sorted(arr, key=lambda x: (-abs(x - m), -x))[:k]""",
        "visible": [
            {"arr": [1, 2, 3, 4, 5], "k": 2},
            {"arr": [6, 7, 11, 7, 6, 8], "k": 5},
            {"arr": [1, 1, 1, 1], "k": 2},
        ],
        "hidden": [
            {"arr": [-7], "k": 1},
            {"arr": [6, -3, 7, 2, 11], "k": 3},
            {"arr": [-7, 22, 17, 3], "k": 2},
            {"arr": [-100000, 100000, 0], "k": 3},
            {"arr": [1, 2, 3, 4, 5, 6], "k": 6},
            {"arr": [5, 5, 1, 1, 9, 9], "k": 4},
            {"arr": [-5, -4, -3, -2, -1], "k": 3},
            {"arr": _rng_ints(3701, 2000, -100, 100), "k": 500},
            {"arr": _rng_ints(3702, 3000, -100000, 100000), "k": 1500},
        ],
    },
    # 38
    {
        "slug": "38-find-the-kth-largest-integer-in-the-array",
        "title": "Find the Kth Largest Integer in the Array",
        "difficulty": "Medium",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "You are given an array of strings `nums` and an integer `k` (`1 <= k <= nums.length`). Each string in `nums` represents a non-negative integer without leading zeros (except `\"0\"` itself). Return the string representing the `k`-th largest integer in `nums` (1-indexed, counting duplicates). Note that values may have up to 100 digits and cannot fit in 64-bit integers.",
        "cons": [
            "1 <= k <= nums.length <= 10^4",
            "1 <= nums[i].length <= 100",
            "nums[i] consists of only digits and has no leading zeros (except \"0\").",
        ],
        "hints": [
            "Because there are no leading zeros, you can compare two numeric strings without BigInteger conversion: the longer string is strictly larger, and strings of equal length compare lexicographically.",
            "Use 3-way randomized Quickselect with this string comparator to find the `(k - 1)`-th largest value in `O(n * L)` average time, where `L` is the maximum string length.",
        ],
        "explanations": [
            "Sorted descending: ['10', '7', '6', '3']; the 4th largest is '3'.",
            "Sorted descending: ['21', '12', '2', '1']; the 3rd largest is '2'.",
            "Both elements are '0', so the 2nd largest is '0'.",
        ],
        "time": "O(n * L)",
        "space": "O(n)",
        "method": "kthLargestNumber",
        "params": [("nums", "String[]"), ("k", "int")],
        "ret": "String",
        "py": """        arr = list(nums)
        target = k - 1
        lo, hi = 0, len(arr) - 1
        rng = random.Random(42)

        def cmp_num(a: str, b: str) -> int:
            if len(a) != len(b):
                return 1 if len(a) > len(b) else -1
            if a == b:
                return 0
            return 1 if a > b else -1

        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                c = cmp_num(arr[i], pivot)
                if c > 0:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif c < 0:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                return pivot
        return arr[target]""",
        "java": """        String[] arr = Arrays.copyOf(nums, nums.length);
        int target = k - 1;
        int lo = 0, hi = arr.length - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            String pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                int c = cmpNum(arr[i], pivot);
                if (c > 0) {
                    String t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (c < 0) {
                    String t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else return pivot;
        }
        return arr[target];""",
        "java_helpers": """    private int cmpNum(String a, String b) {
        if (a.length() != b.length()) return Integer.compare(a.length(), b.length());
        return a.compareTo(b);
    }""",
        "brute": """        return sorted(nums, key=lambda s: int(s), reverse=True)[k - 1]""",
        "visible": [
            {"nums": ["3", "6", "7", "10"], "k": 4},
            {"nums": ["2", "21", "12", "1"], "k": 3},
            {"nums": ["0", "0"], "k": 2},
        ],
        "hidden": [
            {"nums": ["999"], "k": 1},
            {"nums": ["5", "5", "5", "5"], "k": 2},
            {"nums": ["1", "2", "3", "4", "5"], "k": 1},
            {"nums": ["1", "2", "3", "4", "5"], "k": 5},
            {"nums": ["99999999999999999999999999999", "100000000000000000000000000000", "99999999999999999999999999998"], "k": 2},
            {"nums": ["0", "1", "10", "100", "1000", "9", "99", "999"], "k": 4},
            {"nums": ["9" * 100, "1" + "0" * 99, "9" * 99, "8" * 100], "k": 2},
            {"nums": _rng_big_num_strings(3801, 500, 1, 25), "k": 123},
            {"nums": _rng_big_num_strings(3802, 400, 20, 60), "k": 250},
        ],
    },
    # 39
    {
        "slug": "39-smallest-k-elements-sorted",
        "title": "Smallest K Elements in Ascending Order",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Microsoft", "Uber"],
        "desc": "Given an integer array `nums` of length `n` and an integer `k` (`0 <= k <= n`), return an integer array containing the `k` smallest elements of `nums` (counting duplicates), sorted in non-decreasing order. If `k == 0`, return an empty array.",
        "cons": [
            "0 <= k <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Instead of sorting the entire array in `O(n log n)`, use 3-way randomized Quickselect to partition the `k` smallest elements into `nums[0..k-1]` in `O(n)` average time.",
            "Then sort only the prefix `nums[0..k-1]`, giving `O(n + k log k)` average time.",
        ],
        "explanations": [
            "The 3 smallest elements of [7, 2, 9, 1, 5] in ascending order are [1, 2, 5].",
            "Duplicates are retained: the 4 smallest of [4, 2, 2, 1, 4, 2] are [1, 2, 2, 2].",
            "When k = 0, return an empty array [].",
        ],
        "time": "O(n + k log k)",
        "space": "O(n)",
        "method": "smallestK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        if k == 0:
            return []
        arr = list(nums)
        if k < n:
            lo, hi = 0, n - 1
            target = k - 1
            rng = random.Random(42)
            while lo <= hi:
                pivot = arr[rng.randint(lo, hi)]
                lt, i, gt = lo, lo, hi
                while i <= gt:
                    if arr[i] < pivot:
                        arr[lt], arr[i] = arr[i], arr[lt]
                        lt += 1
                        i += 1
                    elif arr[i] > pivot:
                        arr[i], arr[gt] = arr[gt], arr[i]
                        gt -= 1
                    else:
                        i += 1
                if target < lt:
                    hi = lt - 1
                elif target > gt:
                    lo = gt + 1
                else:
                    break
        res = arr[:k]
        res.sort()
        return res""",
        "java": """        int n = nums.length;
        if (k == 0) return new int[0];
        int[] arr = Arrays.copyOf(nums, n);
        if (k < n) {
            int lo = 0, hi = n - 1, target = k - 1;
            Random rng = new Random(42);
            while (lo <= hi) {
                int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
                int lt = lo, i = lo, gt = hi;
                while (i <= gt) {
                    if (arr[i] < pivot) {
                        int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                        lt++; i++;
                    } else if (arr[i] > pivot) {
                        int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                        gt--;
                    } else {
                        i++;
                    }
                }
                if (target < lt) hi = lt - 1;
                else if (target > gt) lo = gt + 1;
                else break;
            }
        }
        int[] res = Arrays.copyOf(arr, k);
        Arrays.sort(res);
        return res;""",
        "brute": """        return sorted(nums)[:k]""",
        "visible": [
            {"nums": [7, 2, 9, 1, 5], "k": 3},
            {"nums": [4, 2, 2, 1, 4, 2], "k": 4},
            {"nums": [3, 1, 2], "k": 0},
        ],
        "hidden": [
            {"nums": [], "k": 0},
            {"nums": [8], "k": 1},
            {"nums": [5, 5, 5, 5], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
            {"nums": [-1000000000, 1000000000, -5, 0, -1000000000], "k": 3},
            {"nums": [10, -2, 0, -2, 5, -10], "k": 4},
            {"nums": _rng_ints(3901, 2000, -100, 100), "k": 50},
            {"nums": _rng_ints(3902, 3000, -1000000000, 1000000000), "k": 1200},
        ],
    },
    # 40
    {
        "slug": "40-sum-of-k-largest-elements",
        "title": "Sum of K Largest Elements",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Google", "Meta", "Oracle"],
        "desc": "Given an integer array `nums` of length `n` and an integer `k` (`0 <= k <= n`), return the 64-bit sum of the `k` largest elements in `nums` (counting duplicates). If `k == 0`, return `0`.",
        "cons": [
            "0 <= k <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "You do not need the `k` largest elements to be sorted in order to sum them.",
            "Use 3-way randomized Quickselect to partition the `(n - k)`-th smallest element so that `nums[n - k .. n - 1]` contains the `k` largest elements, then sum that suffix in `O(n)` average time.",
        ],
        "explanations": [
            "The 2 largest elements of [3, 1, 5, 2, 4] are 5 and 4, summing to 9.",
            "The 3 largest elements of [-5, -1, -3, -2] are -1, -2, and -3, summing to -6.",
            "When k = 0, the sum of 0 elements is 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "sumKLargest",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        if k == 0:
            return 0
        if k == n:
            return sum(nums)
        arr = list(nums)
        target = n - k
        lo, hi = 0, n - 1
        rng = random.Random(42)
        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                break
        return sum(arr[target:])""",
        "java": """        int n = nums.length;
        if (k == 0) return 0L;
        if (k == n) {
            long total = 0L;
            for (int x : nums) total += x;
            return total;
        }
        int[] arr = Arrays.copyOf(nums, n);
        int target = n - k;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        while (lo <= hi) {
            int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (arr[i] > pivot) {
                    int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else break;
        }
        long sum = 0L;
        for (int i = target; i < n; i++) sum += arr[i];
        return sum;""",
        "brute": """        return sum(sorted(nums, reverse=True)[:k])""",
        "visible": [
            {"nums": [3, 1, 5, 2, 4], "k": 2},
            {"nums": [-5, -1, -3, -2], "k": 3},
            {"nums": [10, 20, 30], "k": 0},
        ],
        "hidden": [
            {"nums": [], "k": 0},
            {"nums": [-100], "k": 1},
            {"nums": [7, 7, 7, 7], "k": 3},
            {"nums": [1000000000, 1000000000, 1000000000, -1000000000], "k": 3},
            {"nums": [-1000000000, -1000000000, -1000000000], "k": 3},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [5, 4, 3, 2, 1], "k": 1},
            {"nums": _rng_ints(4001, 2000, -100, 100), "k": 750},
            {"nums": _rng_ints(4002, 3000, -1000000000, 1000000000), "k": 1500},
        ],
    },
    # 41
    {
        "slug": "41-elements-strictly-greater-than-median",
        "title": "Elements Strictly Greater Than Median",
        "difficulty": "Easy",
        "subtopic": "Quick Sort",
        "companies": ["Amazon", "Microsoft", "Atlassian", "LinkedIn"],
        "desc": "Given an integer array `nums` of length `n`, let `m` be the lower median of `nums`, defined as `sorted(nums)[(n - 1) // 2]`. Return an integer array containing all elements in `nums` that are strictly greater than `m` (preserving duplicates), sorted in non-decreasing order.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Find the lower median `m` at index `(n - 1) // 2` using 3-way Quickselect (or sorting).",
            "Collect all elements strictly greater than `m` and return them sorted in non-decreasing order; note that when all elements equal `m`, the result is empty.",
        ],
        "explanations": [
            "Sorted array is [1, 2, 3, 4, 5], lower median m = 3; elements strictly greater than 3 are [4, 5].",
            "Sorted array is [1, 2, 2, 2, 5], lower median m = 2; only 5 is strictly greater than 2.",
            "Sorted array is [1, 2, 3, 4], lower median at index (4-1)//2 = 1 is 2; elements strictly greater are [3, 4].",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "greaterThanMedian",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        arr = list(nums)
        n = len(arr)
        target = (n - 1) // 2
        lo, hi = 0, n - 1
        rng = random.Random(42)
        median = arr[0]
        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                median = pivot
                break
        res = [x for x in arr if x > median]
        res.sort()
        return res""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        int target = (n - 1) / 2;
        int lo = 0, hi = n - 1;
        Random rng = new Random(42);
        int median = arr[0];
        while (lo <= hi) {
            int pivot = arr[lo + rng.nextInt(hi - lo + 1)];
            int lt = lo, i = lo, gt = hi;
            while (i <= gt) {
                if (arr[i] < pivot) {
                    int t = arr[lt]; arr[lt] = arr[i]; arr[i] = t;
                    lt++; i++;
                } else if (arr[i] > pivot) {
                    int t = arr[i]; arr[i] = arr[gt]; arr[gt] = t;
                    gt--;
                } else {
                    i++;
                }
            }
            if (target < lt) hi = lt - 1;
            else if (target > gt) lo = gt + 1;
            else {
                median = pivot;
                break;
            }
        }
        int cnt = 0;
        for (int x : arr) if (x > median) cnt++;
        int[] res = new int[cnt];
        int p = 0;
        for (int x : arr) if (x > median) res[p++] = x;
        Arrays.sort(res);
        return res;""",
        "brute": """        s = sorted(nums)
        m = s[(len(s) - 1) // 2]
        return [x for x in s if x > m]""",
        "visible": [
            {"nums": [5, 1, 4, 2, 3]},
            {"nums": [2, 2, 1, 5, 2]},
            {"nums": [4, 1, 3, 2]},
        ],
        "hidden": [
            {"nums": [7]},
            {"nums": [4, 4, 4, 4]},
            {"nums": [1, 2]},
            {"nums": [2, 1]},
            {"nums": [-10, -5, -10, -1, 0, -5]},
            {"nums": [-1000000000, 0, 1000000000, 1000000000]},
            {"nums": [5, 4, 3, 2, 1, 0]},
            {"nums": _rng_ints(4101, 2000, -50, 50)},
            {"nums": _rng_ints(4102, 3000, -1000000000, 1000000000)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(12, 42))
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

        if p["slug"] == "32-k-closest-points-to-origin":
            for t in p["visible"] + p["hidden"]:
                pts = t["points"]
                k = t["k"]
                dists = sorted(x * x + y * y for x, y in pts)
                assert k == len(pts) or dists[k - 1] < dists[k], f"Tie at k-th boundary in {p['slug']}: {t}"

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
        helpers = f"\n\n{p['java_helpers']}" if "java_helpers" in p else ""
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + f"\n    }}{helpers}\n}}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} sorting problems (12-41) cleanly.")


if __name__ == "__main__":
    main()
