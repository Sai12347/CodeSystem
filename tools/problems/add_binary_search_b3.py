#!/usr/bin/env python3
"""Generate binary-search problems 73-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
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


def _rand_ints(n: int, lo: int, hi: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_sorted_ints(n: int, lo: int, hi: int, seed: int) -> list[int]:
    arr = _rand_ints(n, lo, hi, seed)
    arr.sort()
    return arr


def _rand_sorted_binary_mat(m: int, n: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    mat: list[list[int]] = []
    for _ in range(m):
        zeros = rng.randint(0, n)
        mat.append([0] * zeros + [1] * (n - zeros))
    return mat


def _rand_rc_sorted_mat(m: int, n: int, start: int, max_step: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    mat = [[0] * n for _ in range(m)]
    for r in range(m):
        for c in range(n):
            if r == 0 and c == 0:
                mat[r][c] = start
            elif r == 0:
                mat[r][c] = mat[r][c - 1] + rng.randint(0, max_step)
            elif c == 0:
                mat[r][c] = mat[r - 1][c] + rng.randint(0, max_step)
            else:
                base = max(mat[r - 1][c], mat[r][c - 1])
                mat[r][c] = base + rng.randint(0, max_step)
    return mat


def _rand_row_major_sorted_mat(
    m: int, n: int, start: int, steps: list[int], seed: int
) -> list[list[int]]:
    rng = random.Random(seed)
    mat: list[list[int]] = []
    cur = start
    for r in range(m):
        row: list[int] = []
        for c in range(n):
            if r > 0 or c > 0:
                cur += rng.choice(steps)
            row.append(cur)
        mat.append(row)
    return mat


def _rand_row_sorted_mat(m: int, n: int, lo: int, hi: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [sorted(rng.randint(lo, hi) for _ in range(n)) for _ in range(m)]


def _rand_strict_row_sorted_mat(
    m: int, n: int, lo: int, hi: int, seed: int, guarantee_common: int | None = None
) -> list[list[int]]:
    rng = random.Random(seed)
    mat: list[list[int]] = []
    pool = list(range(lo, hi + 1))
    for _ in range(m):
        if guarantee_common is not None:
            others = [x for x in pool if x != guarantee_common]
            chosen = rng.sample(others, n - 1)
            chosen.append(guarantee_common)
        else:
            chosen = rng.sample(pool, n)
        chosen.sort()
        mat.append(chosen)
    return mat


def _rand_grid(m: int, n: int, lo: int, hi: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]


def _rand_cells_perm(row: int, col: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    cells = [[r, c] for r in range(1, row + 1) for c in range(1, col + 1)]
    rng.shuffle(cells)
    return cells


TASKS = [
    # -----------------------------------------------------------------------
    # 73. Find K-th Smallest Pair Distance
    # -----------------------------------------------------------------------
    {
        "slug": "73-find-kth-smallest-pair-distance",
        "title": "Find K-th Smallest Pair Distance",
        "difficulty": "Hard",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "The distance of a pair of integers `a` and `b` is defined as the absolute difference `|a - b|`. "
            "Given an integer array `nums` and a 1-indexed integer `k`, return the `k`-th smallest distance among all pairs "
            "`(nums[i], nums[j])` with `0 <= i < j < nums.length`."
        ),
        "cons": [
            "2 <= nums.length <= 10^4",
            "0 <= nums[i] <= 10^6",
            "1 <= k <= nums.length * (nums.length - 1) / 2",
        ],
        "hints": [
            "Sort `nums` first so pair distances are non-negative differences `nums[j] - nums[i]` for `j > i`.",
            "Binary search the answer distance `d` in `[0, nums[-1] - nums[0]]`, and count pairs with difference `<= d` in `O(n)` using a two-pointer sliding window.",
        ],
        "explanations": [
            "The pair distances are |1 - 3| = 2, |1 - 1| = 0, and |3 - 1| = 2; sorted they are [0, 2, 2], so the 1st smallest is 0.",
            "All three pairs have distance 0, so the 2nd smallest distance is 0.",
            "The pair distances are 0, 5, and 5; the 3rd smallest distance is 5.",
        ],
        "time": "O(n log n + n log M)",
        "space": "O(1)",
        "method": "smallestDistancePair",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        arr = sorted(nums)
        n = len(arr)
        lo, hi = 0, arr[-1] - arr[0]
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            left = 0
            for right in range(n):
                while arr[right] - arr[left] > mid:
                    left += 1
                cnt += right - left
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int[] arr = nums.clone();
        Arrays.sort(arr);
        int n = arr.length;
        int lo = 0, hi = arr[n - 1] - arr[0];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int left = 0;
            for (int right = 0; right < n; right++) {
                while (arr[right] - arr[left] > mid) {
                    left++;
                }
                cnt += right - left;
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        diffs = []
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                diffs.append(abs(nums[i] - nums[j]))
        diffs.sort()
        return diffs[k - 1]""",
        "visible": [
            {"nums": [1, 3, 1], "k": 1},
            {"nums": [1, 1, 1], "k": 2},
            {"nums": [1, 6, 1], "k": 3},
        ],
        "hidden": [
            {"nums": [0, 1000000], "k": 1},
            {"nums": [5, 5], "k": 1},
            {"nums": [9, 1, 0, 1, 10, 5, 5, 5, 0, 6], "k": 7},
            {"nums": [62, 100, 4], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 15},
            {"nums": [10, 8, 6, 4, 2, 0], "k": 1},
            {"nums": [0, 0, 0, 1000000, 1000000], "k": 5},
            {"nums": [3, 9, 12, 15, 20, 20, 25, 31], "k": 14},
            {"nums": _rand_ints(350, 0, 1000000, 7309), "k": 30000},
        ],
    },
    # -----------------------------------------------------------------------
    # 74. Minimum Time to Repair Cars
    # -----------------------------------------------------------------------
    {
        "slug": "74-minimum-time-to-repair-cars",
        "title": "Minimum Time to Repair Cars",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Amazon", "Google", "Uber", "Meta"],
        "desc": (
            "You are given an integer array `ranks` representing the ranks of some mechanics and an integer `cars` representing "
            "the total number of cars waiting in the garage to be repaired. A mechanic with rank `r` can repair `n` cars in "
            "`r * n * n` minutes, and all mechanics can work simultaneously. Return the minimum time (as a 64-bit integer `long`) "
            "required to repair all `cars`."
        ),
        "cons": [
            "1 <= ranks.length <= 10^5",
            "1 <= ranks[i] <= 100",
            "1 <= cars <= 10^6",
        ],
        "hints": [
            "If all cars can be repaired in `T` minutes, they can also be repaired in any time `> T`, making feasibility monotonic in `T`.",
            "In `T` minutes, a mechanic of rank `r` can repair `floor(sqrt(T / r))` cars. Binary search `T` in `[1, min(ranks) * cars^2]` using 64-bit arithmetic.",
        ],
        "explanations": [
            "In 16 minutes, mechanics with ranks 4, 2, 3, and 1 repair 2, 2, 2, and 4 cars respectively (total 10 cars); 15 minutes only repairs 9 cars.",
            "In 16 minutes, ranks 5, 1, and 8 repair 1, 4, and 1 cars respectively (total 6 cars).",
            "A single mechanic of rank 10 needs 10 * 3 * 3 = 90 minutes to repair 3 cars.",
        ],
        "time": "O(n log(minRank * cars^2))",
        "space": "O(1)",
        "method": "repairCars",
        "params": [("ranks", "int[]"), ("cars", "int")],
        "ret": "long",
        "py": """        lo = 1
        hi = min(ranks) * cars * cars
        while lo < hi:
            mid = (lo + hi) // 2
            done = 0
            for r in ranks:
                done += math.isqrt(mid // r)
                if done >= cars:
                    break
            if done >= cars:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int minRank = ranks[0];
        for (int r : ranks) {
            if (r < minRank) {
                minRank = r;
            }
        }
        long lo = 1L;
        long hi = (long) minRank * cars * cars;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long done = 0;
            for (int r : ranks) {
                long q = mid / r;
                long c = (long) Math.sqrt((double) q);
                while ((c + 1) * (c + 1) <= q) {
                    c++;
                }
                while (c * c > q) {
                    c--;
                }
                done += c;
                if (done >= cars) {
                    break;
                }
            }
            if (done >= cars) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        if len(ranks) == 1:
            return ranks[0] * cars * cars
        pq = [(r, r, 1) for r in ranks]
        heapq.heapify(pq)
        ans = 0
        for _ in range(cars):
            t, r, k = heapq.heappop(pq)
            ans = t
            nk = k + 1
            heapq.heappush(pq, (r * nk * nk, r, nk))
        return ans""",
        "visible": [
            {"ranks": [4, 2, 3, 1], "cars": 10},
            {"ranks": [5, 1, 8], "cars": 6},
            {"ranks": [10], "cars": 3},
        ],
        "hidden": [
            {"ranks": [1], "cars": 1},
            {"ranks": [100], "cars": 1000000},
            {"ranks": [100, 100, 100], "cars": 1},
            {"ranks": [1, 1, 1, 1], "cars": 100},
            {"ranks": [100, 99, 98], "cars": 50000},
            {"ranks": [2, 2, 2, 2, 2], "cars": 13},
            {"ranks": [1, 100, 100, 100], "cars": 20},
            {"ranks": [7, 3, 11, 5, 2, 13], "cars": 500},
            {"ranks": _rand_ints(400, 1, 100, 7409), "cars": 25000},
        ],
    },
    # -----------------------------------------------------------------------
    # 75. Minimize Maximum of Array
    # -----------------------------------------------------------------------
    {
        "slug": "75-minimize-maximum-of-array",
        "title": "Minimize Maximum of Array",
        "difficulty": "Medium",
        "subtopic": "Search on Answer Space",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": (
            "You are given a 0-indexed array `nums` comprising `n` non-negative integers. "
            "In one operation, you must choose an integer `i` such that `1 <= i < n` and `nums[i] > 0`, "
            "decrease `nums[i]` by `1`, and increase `nums[i - 1]` by `1`. "
            "Return the minimum possible value of the maximum integer of `nums` after performing any number of operations."
        ),
        "cons": [
            "2 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Value can only flow from right to left, never from left to right. Think about whether every element can be made `<= M` for a candidate cap `M`.",
            "Binary search `M` in `[0, max(nums)]`. Scanning right-to-left (or checking 64-bit prefix sums `prefix[i+1] <= M * (i+1)`), verify whether the excess pushed leftward leaves `nums[0] + carry <= M`.",
        ],
        "explanations": [
            "Moving 2 from index 1 to index 0 and 1 from index 3 to index 2 yields [5, 5, 2, 5], whose maximum is 5.",
            "Value cannot move from index 0 to index 1, so the maximum remains 10.",
            "Distributing 10 across the three slots yields [4, 3, 3], with minimum possible maximum 4.",
        ],
        "time": "O(n log(max(nums)))",
        "space": "O(1)",
        "method": "minimizeArrayValue",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        lo, hi = 0, max(nums)
        while lo < hi:
            mid = (lo + hi) // 2
            pref = 0
            ok = True
            for i, x in enumerate(nums):
                pref += x
                if pref > mid * (i + 1):
                    ok = False
                    break
            if ok:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int lo = 0, hi = 0;
        for (int x : nums) {
            if (x > hi) {
                hi = x;
            }
        }
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            long pref = 0;
            boolean ok = true;
            for (int i = 0; i < nums.length; i++) {
                pref += nums[i];
                if (pref > (long) mid * (i + 1)) {
                    ok = false;
                    break;
                }
            }
            if (ok) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            need = (pref + i) // (i + 1)
            if need > ans:
                ans = need
        return ans""",
        "visible": [
            {"nums": [3, 7, 1, 6]},
            {"nums": [10, 1]},
            {"nums": [0, 0, 10]},
        ],
        "hidden": [
            {"nums": [0, 0]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [0, 1000000000, 1000000000, 1000000000]},
            {"nums": [1000000000, 0, 0, 1000000000]},
            {"nums": [13, 13, 20, 0, 8, 9, 9]},
            {"nums": [4, 7, 2, 2, 9, 19, 16, 0, 3, 15]},
            {"nums": _rand_ints(1500, 0, 1000000000, 7509)},
        ],
    },
    # -----------------------------------------------------------------------
    # 76. Row With Maximum Ones in Sorted Binary Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "76-row-with-maximum-ones-sorted-matrix",
        "title": "Row With Maximum Ones in Sorted Binary Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Microsoft", "Oracle", "Bloomberg"],
        "desc": (
            "You are given an `m x n` binary matrix `mat` containing only `0`s and `1`s where every row is sorted in "
            "non-decreasing order (all `0`s appear before all `1`s). "
            "Return the 0-based index of the row with the maximum number of `1`s. "
            "If multiple rows tie for the maximum count (including when the entire matrix consists of `0`s), return the smallest row index."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "mat[i][j] is either 0 or 1.",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "Binary searching the first `1` in each row takes `O(m log n)` time, which already beats scanning every cell.",
            "You can achieve `O(m + n)` time by starting at the top-right corner `(0, n - 1)`: move left whenever you see a `1` (updating the best row) and move down whenever you see a `0`.",
        ],
        "explanations": [
            "Rows 0, 1, and 2 contain 1, 2, and 0 ones respectively, so row 1 has the maximum.",
            "Rows 0 and 1 both contain 2 ones; breaking ties by smallest index returns 0.",
            "Every row contains 0 ones, so the smallest index 0 is returned.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "rowWithMaxOnes",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        best_row = 0
        r, c = 0, n - 1
        while r < m and c >= 0:
            if mat[r][c] == 1:
                best_row = r
                c -= 1
            else:
                r += 1
        return best_row""",
        "java": """        int m = mat.length, n = mat[0].length;
        int bestRow = 0;
        int r = 0, c = n - 1;
        while (r < m && c >= 0) {
            if (mat[r][c] == 1) {
                bestRow = r;
                c--;
            } else {
                r++;
            }
        }
        return bestRow;""",
        "brute": """        best_row = 0
        best_cnt = -1
        for r, row in enumerate(mat):
            cnt = sum(row)
            if cnt > best_cnt:
                best_cnt = cnt
                best_row = r
        return best_row""",
        "visible": [
            {"mat": [[0, 0, 1], [0, 1, 1], [0, 0, 0]]},
            {"mat": [[0, 1, 1], [0, 1, 1], [0, 0, 1]]},
            {"mat": [[0, 0], [0, 0]]},
        ],
        "hidden": [
            {"mat": [[0]]},
            {"mat": [[1]]},
            {"mat": [[1, 1, 1], [1, 1, 1]]},
            {"mat": [[0, 0, 0], [0, 0, 0], [0, 0, 1]]},
            {"mat": [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 1, 1]]},
            {"mat": [[1], [0], [1], [1]]},
            {"mat": [[0, 0, 0, 0, 1, 1]]},
            {"mat": [[0, 1, 1, 1], [0, 0, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]},
            {"mat": _rand_sorted_binary_mat(60, 60, 7609)},
        ],
    },
    # -----------------------------------------------------------------------
    # 77. Rightmost Column With At Least One Zero
    # -----------------------------------------------------------------------
    {
        "slug": "77-rightmost-column-with-at-least-a-zero",
        "title": "Rightmost Column With At Least One Zero",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Meta", "Amazon", "Microsoft", "Apple"],
        "desc": (
            "You are given an `m x n` binary matrix `mat` containing only `0`s and `1`s where every row is sorted in "
            "non-decreasing order (all `0`s precede all `1`s in each row). "
            "Return the 0-based index of the rightmost column that contains at least one `0`, or `-1` if the matrix contains no `0`s."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "mat[i][j] is either 0 or 1.",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "In each row, `0`s form a prefix, so finding the last `0` in a row via binary search gives an `O(m log n)` solution.",
            "For `O(m + n)` time, start at the top-left corner `(0, 0)`: whenever `mat[r][c] == 0`, record `ans = c` and step right; otherwise step down.",
        ],
        "explanations": [
            "Row 1 has zeros at columns 0 and 1, while no row has a zero at column 2, so the rightmost column with a zero is 1.",
            "Every cell in the matrix is 1, so return -1.",
            "Row 0 has a zero at column 2 (the last column), so return 2.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "rightmostColumnWithZero",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        ans = -1
        r, c = 0, 0
        while r < m and c < n:
            if mat[r][c] == 0:
                ans = c
                c += 1
            else:
                r += 1
        return ans""",
        "java": """        int m = mat.length, n = mat[0].length;
        int ans = -1;
        int r = 0, c = 0;
        while (r < m && c < n) {
            if (mat[r][c] == 0) {
                ans = c;
                c++;
            } else {
                r++;
            }
        }
        return ans;""",
        "brute": """        ans = -1
        for row in mat:
            for c, v in enumerate(row):
                if v == 0 and c > ans:
                    ans = c
        return ans""",
        "visible": [
            {"mat": [[0, 1, 1], [0, 0, 1], [1, 1, 1]]},
            {"mat": [[1, 1], [1, 1]]},
            {"mat": [[0, 0, 0], [0, 1, 1]]},
        ],
        "hidden": [
            {"mat": [[0]]},
            {"mat": [[1]]},
            {"mat": [[1, 1, 1], [1, 1, 1], [0, 1, 1]]},
            {"mat": [[1, 1, 1, 1], [0, 1, 1, 1], [0, 0, 1, 1], [0, 0, 0, 0]]},
            {"mat": [[0], [1], [1]]},
            {"mat": [[0, 0, 1, 1, 1]]},
            {"mat": [[1, 1, 1, 1, 1]]},
            {"mat": [[0, 0, 1, 1], [0, 0, 0, 1], [0, 1, 1, 1]]},
            {"mat": _rand_sorted_binary_mat(60, 60, 7709)},
        ],
    },
    # -----------------------------------------------------------------------
    # 78. Count Strictly Positive Numbers in Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "78-count-positives-in-sorted-matrix",
        "title": "Count Strictly Positive Numbers in Sorted Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Adobe", "LinkedIn"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` where every row is sorted in non-decreasing order from left to right "
            "and every column is sorted in non-decreasing order from top to bottom. "
            "Return the total number of elements in `grid` that are strictly greater than `0` in `O(m + n)` time."
        ),
        "cons": [
            "1 <= grid.length <= 500",
            "1 <= grid[i].length <= 500",
            "-10^9 <= grid[i][j] <= 10^9",
            "Every row and every column of grid is sorted in non-decreasing order.",
        ],
        "hints": [
            "Because rows and columns are both non-decreasing, if `grid[r][c] > 0`, then every cell below it in column `c` is also strictly positive.",
            "Start from the top-right corner `(0, n - 1)`: if `grid[r][c] > 0`, add `m - r` to the count and move left; otherwise move down.",
        ],
        "explanations": [
            "The strictly positive entries are 2, 1, and 5 (zeros are not strictly positive), giving 3.",
            "All entries are <= 0, so there are 0 strictly positive elements.",
            "All 4 entries are strictly positive, giving 4.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "countPositives",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        r, c = 0, n - 1
        cnt = 0
        while r < m and c >= 0:
            if grid[r][c] > 0:
                cnt += m - r
                c -= 1
            else:
                r += 1
        return cnt""",
        "java": """        int m = grid.length, n = grid[0].length;
        int r = 0, c = n - 1;
        int cnt = 0;
        while (r < m && c >= 0) {
            if (grid[r][c] > 0) {
                cnt += m - r;
                c--;
            } else {
                r++;
            }
        }
        return cnt;""",
        "brute": """        return sum(1 for row in grid for x in row if x > 0)""",
        "visible": [
            {"grid": [[-3, -1, 0], [-2, 0, 2], [0, 1, 5]]},
            {"grid": [[-5, -2], [-1, 0]]},
            {"grid": [[1, 2], [3, 4]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[-1]]},
            {"grid": [[-10, -5, 0, 0, 1, 7]]},
            {"grid": [[-4], [0], [0], [2], [9]]},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[-1000000000, 0], [0, 1000000000]]},
            {"grid": [[-6, -4, -1, 2], [-5, -2, 1, 3], [-1, 0, 4, 8]]},
            {"grid": _rand_rc_sorted_mat(50, 50, -120, 4, 7809)},
        ],
    },
    # -----------------------------------------------------------------------
    # 79. First and Last Cell of Target in Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "79-first-and-last-in-strictly-sorted-matrix",
        "title": "First and Last Cell of Target in Sorted Matrix",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given an `m x n` integer matrix `matrix` whose flattened row-major sequence is sorted in non-decreasing order "
            "(each row is non-decreasing and the first element of each row is greater than or equal to the last element of the previous row), "
            "along with an integer `target`. "
            "Return an integer array `[firstRow, firstCol, lastRow, lastCol]` giving the first and last row-major coordinates where `target` appears, "
            "or `[-1, -1, -1, -1]` if `target` is not present. Your solution must run in `O(log(m * n))` time."
        ),
        "cons": [
            "1 <= matrix.length <= 500",
            "1 <= matrix[i].length <= 500",
            "-10^9 <= matrix[i][j], target <= 10^9",
            "Flattening matrix in row-major order yields a non-decreasing array.",
        ],
        "hints": [
            "Map any 1D index `idx` in `[0, m * n - 1]` to 2D coordinates `(idx / n, idx % n)` so the matrix behaves like a single sorted array.",
            "Run one binary search for the leftmost occurrence (lower bound) and a second binary search for the rightmost occurrence (upper bound minus 1).",
        ],
        "explanations": [
            "Target 2 first appears at (0, 1) and last appears at (1, 0) across the row wrap, so return [0, 1, 1, 0].",
            "Target 6 does not appear anywhere in the matrix, so return [-1, -1, -1, -1].",
            "Every cell equals 4, so the first cell is (0, 0) and the last cell is (1, 1).",
        ],
        "time": "O(log(m * n))",
        "space": "O(1)",
        "method": "searchRangeMatrix",
        "params": [("matrix", "int[][]"), ("target", "int")],
        "ret": "int[]",
        "py": """        m, n = len(matrix), len(matrix[0])
        total = m * n

        lo, hi = 0, total
        while lo < hi:
            mid = (lo + hi) // 2
            if matrix[mid // n][mid % n] < target:
                lo = mid + 1
            else:
                hi = mid
        first = lo
        if first == total or matrix[first // n][first % n] != target:
            return [-1, -1, -1, -1]

        lo, hi = first, total
        while lo < hi:
            mid = (lo + hi) // 2
            if matrix[mid // n][mid % n] <= target:
                lo = mid + 1
            else:
                hi = mid
        last = lo - 1
        return [first // n, first % n, last // n, last % n]""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int total = m * n;

        int lo = 0, hi = total;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (matrix[mid / n][mid % n] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int first = lo;
        if (first == total || matrix[first / n][first % n] != target) {
            return new int[]{-1, -1, -1, -1};
        }

        lo = first;
        hi = total;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (matrix[mid / n][mid % n] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        int last = lo - 1;
        return new int[]{first / n, first % n, last / n, last % n};""",
        "brute": """        first = None
        last = None
        for r, row in enumerate(matrix):
            for c, v in enumerate(row):
                if v == target:
                    if first is None:
                        first = (r, c)
                    last = (r, c)
        if first is None:
            return [-1, -1, -1, -1]
        return [first[0], first[1], last[0], last[1]]""",
        "visible": [
            {"matrix": [[1, 2, 2], [2, 3, 5], [5, 8, 9]], "target": 2},
            {"matrix": [[1, 3, 5], [7, 9, 11]], "target": 6},
            {"matrix": [[4, 4], [4, 4]], "target": 4},
        ],
        "hidden": [
            {"matrix": [[7]], "target": 7},
            {"matrix": [[7]], "target": 8},
            {"matrix": [[-10, -10, -5, 0, 0, 9]], "target": -10},
            {"matrix": [[-10], [-3], [-3], [-3], [4]], "target": -3},
            {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "target": 1},
            {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "target": 9},
            {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "target": 0},
            {"matrix": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "target": 10},
            {
                "matrix": _rand_row_major_sorted_mat(50, 50, -500, [0, 0, 0, 1, 2], 7909),
                "target": 100,
            },
        ],
    },
    # -----------------------------------------------------------------------
    # 80. Kth Smallest Sum of Squares in Grid
    # -----------------------------------------------------------------------
    {
        "slug": "80-kth-smallest-square-sum-table",
        "title": "Kth Smallest Sum of Squares in Grid",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Bloomberg", "Goldman Sachs"],
        "desc": (
            "Consider a virtual `m x n` grid `M` (1-indexed) where `M[i][j] = i * i + j * j` for `1 <= i <= m` and `1 <= j <= n`. "
            "Given integers `m`, `n`, and a 1-indexed 64-bit integer `k`, return the `k`-th smallest value in the grid "
            "(counting duplicates with their multiplicity) as a `long`."
        ),
        "cons": [
            "1 <= m, n <= 5 * 10^4",
            "1 <= k <= m * n",
        ],
        "hints": [
            "Materializing all `m * n` entries is infeasible when `m` and `n` are large. Instead, binary search the answer value `x` in `[2, m^2 + n^2]`.",
            "For a candidate `x`, count pairs `(i, j)` with `i^2 + j^2 <= x` in `O(m + n)` using a two-pointer staircase: as `i` increases from `1` to `m`, decrement `j` from `n` while `i^2 + j^2 > x`.",
        ],
        "explanations": [
            "The 2x2 table values are [2, 5, 5, 8], so the 3rd smallest value is 5.",
            "The 3x3 table values sorted are [2, 5, 5, 8, 10, 10, 13, 13, 18], so the 5th smallest value is 10.",
            "The 1x4 table values are [2, 5, 10, 17], so the 4th smallest value is 17.",
        ],
        "time": "O((m + n) log(m^2 + n^2))",
        "space": "O(1)",
        "method": "kthSmallestSquareSum",
        "params": [("m", "int"), ("n", "int"), ("k", "long")],
        "ret": "long",
        "py": """        if m > n:
            m, n = n, m
        lo = 2
        hi = m * m + n * n
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            j = n
            for i in range(1, m + 1):
                i2 = i * i
                while j >= 1 and i2 + j * j > mid:
                    j -= 1
                if j == 0:
                    break
                cnt += j
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        if (m > n) {
            int tmp = m;
            m = n;
            n = tmp;
        }
        long lo = 2L;
        long hi = (long) m * m + (long) n * n;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int j = n;
            for (int i = 1; i <= m; i++) {
                long i2 = (long) i * i;
                while (j >= 1 && i2 + (long) j * j > mid) {
                    j--;
                }
                if (j == 0) {
                    break;
                }
                cnt += j;
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        vals = [i * i + j * j for i in range(1, m + 1) for j in range(1, n + 1)]
        vals.sort()
        return vals[k - 1]""",
        "visible": [
            {"m": 2, "n": 2, "k": 3},
            {"m": 3, "n": 3, "k": 5},
            {"m": 1, "n": 4, "k": 4},
        ],
        "hidden": [
            {"m": 1, "n": 1, "k": 1},
            {"m": 5, "n": 5, "k": 1},
            {"m": 5, "n": 5, "k": 25},
            {"m": 10, "n": 7, "k": 35},
            {"m": 7, "n": 10, "k": 35},
            {"m": 50000, "n": 2, "k": 100000},
            {"m": 3, "n": 48000, "k": 143998},
            {"m": 100, "n": 100, "k": 5000},
            {"m": 350, "n": 350, "k": 77777},
        ],
    },
    # -----------------------------------------------------------------------
    # 81. Median in a Row-Wise Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "81-median-in-a-row-wise-sorted-matrix",
        "title": "Median in a Row-Wise Sorted Matrix",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": (
            "You are given an `m x n` integer matrix `mat` where every row is sorted in non-decreasing order and the total number "
            "of elements `m * n` is guaranteed to be odd. "
            "Return the exact median of all elements in the matrix without flattening and sorting the matrix."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "mat.length * mat[0].length is odd.",
            "-10^9 <= mat[i][j] <= 10^9",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "The median is the smallest integer `x` such that at least `(m * n + 1) / 2` elements in the matrix are `<= x`.",
            "Binary search `x` in `[min(row[0]), max(row[-1])]` and count elements `<= x` by summing `upper_bound(row, x)` over all `m` rows.",
        ],
        "explanations": [
            "All 9 elements sorted are [1, 2, 3, 3, 5, 6, 6, 9, 9], whose 5th (middle) element is 5.",
            "The single sorted row [1, 2, 3] has median 2.",
            "All 9 elements sorted are [-5, -3, -1, 0, 1, 2, 3, 4, 10], whose middle element is 1.",
        ],
        "time": "O(m log n log(max - min))",
        "space": "O(1)",
        "method": "matrixMedian",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        lo = min(row[0] for row in mat)
        hi = max(row[-1] for row in mat)
        need = (m * n + 1) // 2
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            for row in mat:
                cnt += bisect.bisect_right(row, mid)
            if cnt >= need:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = mat.length, n = mat[0].length;
        long lo = mat[0][0], hi = mat[0][n - 1];
        for (int i = 1; i < m; i++) {
            if (mat[i][0] < lo) lo = mat[i][0];
            if (mat[i][n - 1] > hi) hi = mat[i][n - 1];
        }
        int need = (m * n + 1) / 2;
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            int cnt = 0;
            for (int[] row : mat) {
                int l = 0, r = n;
                while (l < r) {
                    int c = (l + r) >>> 1;
                    if (row[c] <= mid) {
                        l = c + 1;
                    } else {
                        r = c;
                    }
                }
                cnt += l;
            }
            if (cnt >= need) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;""",
        "brute": """        vals = sorted(x for row in mat for x in row)
        return vals[len(vals) // 2]""",
        "visible": [
            {"mat": [[1, 3, 5], [2, 6, 9], [3, 6, 9]]},
            {"mat": [[1, 2, 3]]},
            {"mat": [[-5, 0, 2], [-3, 1, 4], [-1, 3, 10]]},
        ],
        "hidden": [
            {"mat": [[42]]},
            {"mat": [[-1000000000], [0], [1000000000]]},
            {"mat": [[5, 5, 5], [5, 5, 5], [5, 5, 5]]},
            {"mat": [[-1000000000, -1000000000, 1000000000], [-1000000000, 1000000000, 1000000000], [-1000000000, 0, 1000000000]]},
            {"mat": [[1, 1, 2], [2, 2, 2], [2, 3, 3]]},
            {"mat": [[-9, -8, -7, -6, -5]]},
            {"mat": [[10, 20, 30], [1, 2, 3], [100, 200, 300]]},
            {"mat": [[-50, -10, 0, 4, 8], [-40, -5, 1, 9, 12], [-30, 0, 2, 10, 15]]},
            {"mat": _rand_row_sorted_mat(51, 51, -1000000, 1000000, 8109)},
        ],
    },
    # -----------------------------------------------------------------------
    # 82. Count Sorted Binary Matrix Rows With At Least K Ones
    # -----------------------------------------------------------------------
    {
        "slug": "82-count-rows-with-at-least-k-ones",
        "title": "Count Sorted Binary Matrix Rows With At Least K Ones",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Microsoft", "Salesforce", "Atlassian"],
        "desc": (
            "You are given an `m x n` binary matrix `mat` where every row is sorted in non-decreasing order (`0`s followed by `1`s) "
            "and an integer `k`. "
            "Return the number of rows in `mat` that contain at least `k` ones in `O(m log n)` time."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "0 <= k <= mat[0].length",
            "mat[i][j] is either 0 or 1.",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "In a row sorted as `0`s then `1`s, binary search the index `firstOne` of the first `1` in `O(log n)` time.",
            "The number of `1`s in that row is `n - firstOne`; increment the answer whenever `n - firstOne >= k`.",
        ],
        "explanations": [
            "Row 1 has 2 ones and row 2 has 3 ones, so 2 rows have at least k = 2 ones.",
            "Rows 0 and 2 each have at least 1 one, giving 2.",
            "Every row has at least k = 0 ones, so all 2 rows qualify.",
        ],
        "time": "O(m log n)",
        "space": "O(1)",
        "method": "countRowsWithAtLeastKOnes",
        "params": [("mat", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(mat[0])
        ans = 0
        for row in mat:
            lo, hi = 0, n
            while lo < hi:
                mid = (lo + hi) // 2
                if row[mid] == 0:
                    lo = mid + 1
                else:
                    hi = mid
            if n - lo >= k:
                ans += 1
        return ans""",
        "java": """        int n = mat[0].length;
        int ans = 0;
        for (int[] row : mat) {
            int lo = 0, hi = n;
            while (lo < hi) {
                int mid = (lo + hi) >>> 1;
                if (row[mid] == 0) {
                    lo = mid + 1;
                } else {
                    hi = mid;
                }
            }
            if (n - lo >= k) {
                ans++;
            }
        }
        return ans;""",
        "brute": """        return sum(1 for row in mat if sum(row) >= k)""",
        "visible": [
            {"mat": [[0, 0, 1], [0, 1, 1], [1, 1, 1], [0, 0, 0]], "k": 2},
            {"mat": [[0, 1], [0, 0], [1, 1]], "k": 1},
            {"mat": [[0, 0], [0, 1]], "k": 0},
        ],
        "hidden": [
            {"mat": [[0]], "k": 1},
            {"mat": [[1]], "k": 1},
            {"mat": [[0, 0, 0], [0, 0, 0]], "k": 1},
            {"mat": [[1, 1, 1], [1, 1, 1], [0, 1, 1]], "k": 3},
            {"mat": [[0, 0, 1, 1], [0, 1, 1, 1], [0, 0, 0, 1]], "k": 4},
            {"mat": [[0], [1], [0], [1], [1]], "k": 1},
            {"mat": [[0, 0, 0, 1, 1, 1]], "k": 3},
            {"mat": [[0, 0, 1, 1, 1], [0, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 0, 0, 0, 1]], "k": 3},
            {"mat": _rand_sorted_binary_mat(60, 60, 8209), "k": 30},
        ],
    },
    # -----------------------------------------------------------------------
    # 83. Count Elements Less Than or Equal to Target in Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "83-count-elements-lte-x-in-sorted-matrix",
        "title": "Count Elements Less Than or Equal to Target in Sorted Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an `m x n` integer matrix `matrix` where every row is sorted in non-decreasing order and every column "
            "is sorted in non-decreasing order, along with an integer `target`. "
            "Return the number of elements in `matrix` that are less than or equal to `target` in `O(m + n)` time."
        ),
        "cons": [
            "1 <= matrix.length <= 500",
            "1 <= matrix[i].length <= 500",
            "-10^9 <= matrix[i][j], target <= 10^9",
            "Every row and every column of matrix is sorted in non-decreasing order.",
        ],
        "hints": [
            "Start at the bottom-left corner `(m - 1, 0)` (or top-right corner `(0, n - 1)`).",
            "At `(r, c)`, if `matrix[r][c] <= target`, then every cell above it in column `c` is also `<= target`, so add `r + 1` and move right; otherwise move up.",
        ],
        "explanations": [
            "The elements <= 12 are 1, 5, 9, 10, 11, and 12, totaling 6.",
            "The elements <= -1 are -5, -2, and -1, totaling 3.",
            "Every element in the matrix is strictly greater than 1, so return 0.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "countLessOrEqual",
        "params": [("matrix", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        m, n = len(matrix), len(matrix[0])
        r, c = m - 1, 0
        cnt = 0
        while r >= 0 and c < n:
            if matrix[r][c] <= target:
                cnt += r + 1
                c += 1
            else:
                r -= 1
        return cnt""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int r = m - 1, c = 0;
        int cnt = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] <= target) {
                cnt += r + 1;
                c++;
            } else {
                r--;
            }
        }
        return cnt;""",
        "brute": """        return sum(1 for row in matrix for x in row if x <= target)""",
        "visible": [
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "target": 12},
            {"matrix": [[-5, -2], [-1, 3]], "target": -1},
            {"matrix": [[2, 4], [6, 8]], "target": 1},
        ],
        "hidden": [
            {"matrix": [[5]], "target": 5},
            {"matrix": [[5]], "target": 4},
            {"matrix": [[1, 2, 3], [4, 5, 6]], "target": 100},
            {"matrix": [[3, 3, 3], [3, 3, 3]], "target": 3},
            {"matrix": [[-1000000000, 0, 1000000000]], "target": 0},
            {"matrix": [[-10], [-5], [0], [5], [10]], "target": -5},
            {"matrix": [[1, 2, 2, 4], [2, 2, 3, 5], [2, 3, 3, 6]], "target": 2},
            {"matrix": [[-9, -4, 0, 7], [-6, -2, 3, 9], [-1, 1, 5, 12]], "target": 3},
            {"matrix": _rand_rc_sorted_mat(50, 50, -100, 5, 8309), "target": 150},
        ],
    },
    # -----------------------------------------------------------------------
    # 84. Count Elements Within Value Range in Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "84-count-elements-in-range-sorted-matrix",
        "title": "Count Elements Within Value Range in Sorted Matrix",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Oracle"],
        "desc": (
            "You are given an `m x n` integer matrix `matrix` where every row and every column is sorted in non-decreasing order, "
            "and two integers `low` and `high` (`low <= high`). "
            "Return the number of elements `x` in `matrix` satisfying `low <= x <= high` in `O(m + n)` time."
        ),
        "cons": [
            "1 <= matrix.length <= 500",
            "1 <= matrix[i].length <= 500",
            "-10^9 <= matrix[i][j] <= 10^9",
            "-10^9 <= low <= high <= 10^9",
            "Every row and every column of matrix is sorted in non-decreasing order.",
        ],
        "hints": [
            "The count of elements in `[low, high]` equals `count(x <= high) - count(x < low)`.",
            "Compute both counts in `O(m + n)` using a bottom-left staircase sweep (using `< low` directly avoids any off-by-one or underflow issues).",
        ],
        "explanations": [
            "The elements in [9, 13] are 9, 10, 11, 12, 13, and 13, giving 6.",
            "The elements in [-1, 3] are -1, 0, 2, and 3, giving 4.",
            "No matrix element lies in [5, 10], so return 0.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "countInRange",
        "params": [("matrix", "int[][]"), ("low", "int"), ("high", "int")],
        "ret": "int",
        "py": """        m, n = len(matrix), len(matrix[0])

        def count_le(bound: int) -> int:
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= bound:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            return cnt

        def count_lt(bound: int) -> int:
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] < bound:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            return cnt

        return count_le(high) - count_lt(low)""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int leHigh = 0;
        int r = m - 1, c = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] <= high) {
                leHigh += r + 1;
                c++;
            } else {
                r--;
            }
        }
        int ltLow = 0;
        r = m - 1;
        c = 0;
        while (r >= 0 && c < n) {
            if (matrix[r][c] < low) {
                ltLow += r + 1;
                c++;
            } else {
                r--;
            }
        }
        return leHigh - ltLow;""",
        "brute": """        return sum(1 for row in matrix for x in row if low <= x <= high)""",
        "visible": [
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "low": 9, "high": 13},
            {"matrix": [[-4, -1, 2], [0, 3, 5]], "low": -1, "high": 3},
            {"matrix": [[1, 2], [3, 4]], "low": 5, "high": 10},
        ],
        "hidden": [
            {"matrix": [[7]], "low": 7, "high": 7},
            {"matrix": [[7]], "low": 8, "high": 9},
            {"matrix": [[5, 5, 5], [5, 5, 5]], "low": 5, "high": 5},
            {"matrix": [[-1000000000, 0], [0, 1000000000]], "low": -1000000000, "high": 1000000000},
            {"matrix": [[-10, -5, 0, 5, 10]], "low": -5, "high": 5},
            {"matrix": [[-8], [-4], [0], [4], [8]], "low": -3, "high": 3},
            {"matrix": [[1, 2, 2, 3], [2, 2, 3, 4], [2, 3, 4, 5]], "low": 2, "high": 3},
            {"matrix": [[-20, -10, -5], [-15, -8, 0], [-10, -2, 5]], "low": -12, "high": -5},
            {"matrix": _rand_rc_sorted_mat(50, 50, -100, 5, 8409), "low": 50, "high": 200},
        ],
    },
    # -----------------------------------------------------------------------
    # 85. Kth Largest Element in a Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "85-kth-largest-element-in-sorted-matrix",
        "title": "Kth Largest Element in a Sorted Matrix",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given an `m x n` integer matrix `matrix` where every row and every column is sorted in non-decreasing order, "
            "and a 1-indexed integer `k`. "
            "Return the `k`-th largest element in the matrix (counting duplicates according to their multiplicity, not distinct values)."
        ),
        "cons": [
            "1 <= matrix.length <= 300",
            "1 <= matrix[i].length <= 300",
            "1 <= k <= matrix.length * matrix[0].length",
            "-10^9 <= matrix[i][j] <= 10^9",
            "Every row and every column of matrix is sorted in non-decreasing order.",
        ],
        "hints": [
            "The `k`-th largest element among `m * n` values is identical to the `(m * n - k + 1)`-th smallest element.",
            "Binary search the value space `[matrix[0][0], matrix[m-1][n-1]]` and count how many cells are `<= mid` in `O(m + n)` via a staircase sweep.",
        ],
        "explanations": [
            "The elements in descending order begin [15, 13, 13, 12, ...], so the 2nd largest element is 13.",
            "The 4th largest of [-5, -2, -1, 3] is the smallest element, -5.",
            "There is only one element 7, so the 1st largest is 7.",
        ],
        "time": "O((m + n) log(max - min))",
        "space": "O(1)",
        "method": "kthLargest",
        "params": [("matrix", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(matrix), len(matrix[0])
        target_rank = m * n - k + 1
        lo, hi = matrix[0][0], matrix[m - 1][n - 1]
        while lo < hi:
            mid = (lo + hi) // 2
            r, c, cnt = m - 1, 0, 0
            while r >= 0 and c < n:
                if matrix[r][c] <= mid:
                    cnt += r + 1
                    c += 1
                else:
                    r -= 1
            if cnt >= target_rank:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int targetRank = m * n - k + 1;
        long lo = matrix[0][0], hi = matrix[m - 1][n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            int r = m - 1, c = 0, cnt = 0;
            while (r >= 0 && c < n) {
                if (matrix[r][c] <= mid) {
                    cnt += r + 1;
                    c++;
                } else {
                    r--;
                }
            }
            if (cnt >= targetRank) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return (int) lo;""",
        "brute": """        vals = sorted((x for row in matrix for x in row), reverse=True)
        return vals[k - 1]""",
        "visible": [
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "k": 2},
            {"matrix": [[-5, -2], [-1, 3]], "k": 4},
            {"matrix": [[7]], "k": 1},
        ],
        "hidden": [
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "k": 1},
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "k": 9},
            {"matrix": [[4, 4, 4], [4, 4, 4]], "k": 3},
            {"matrix": [[-1000000000, 0], [0, 1000000000]], "k": 2},
            {"matrix": [[-10, -5, 0, 5, 10]], "k": 3},
            {"matrix": [[-8], [-4], [0], [4], [8]], "k": 2},
            {"matrix": [[1, 2, 2], [2, 2, 3], [2, 3, 4]], "k": 5},
            {"matrix": [[-50, -30, -10], [-40, -20, -5], [-25, -15, -1]], "k": 4},
            {"matrix": _rand_rc_sorted_mat(50, 50, -1000, 10, 8509), "k": 777},
        ],
    },
    # -----------------------------------------------------------------------
    # 86. Maximum Minimum Element of Any K by K Submatrix
    # -----------------------------------------------------------------------
    {
        "slug": "86-maximum-minimum-of-k-by-k-submatrix",
        "title": "Maximum Minimum Element of Any K by K Submatrix",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Uber", "Goldman Sachs"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and a positive integer `k` (`1 <= k <= min(m, n)`). "
            "For every contiguous `k x k` submatrix of `grid`, consider the minimum element inside that submatrix. "
            "Return the maximum possible value of this minimum element across all `k x k` submatrices."
        ),
        "cons": [
            "1 <= grid.length <= 300",
            "1 <= grid[i].length <= 300",
            "1 <= k <= min(grid.length, grid[0].length)",
            "-10^9 <= grid[i][j] <= 10^9",
        ],
        "hints": [
            "If there exists a `k x k` submatrix whose minimum is `>= T`, then any smaller threshold `T' < T` is also feasible, enabling binary search on `T`.",
            "To test a candidate `T` in `O(m * n)`, build a 2D prefix sum of 'bad' cells (`grid[r][c] < T`) and check if any `k x k` square has sum `0`.",
        ],
        "explanations": [
            "The four 2x2 submatrices have minimums 3, 2, 1, and 6 (bottom-right [[6, 7], [8, 9]]), so the maximum is 6.",
            "For k = 1, the largest 1x1 submatrix minimum is simply the maximum element 40.",
            "Only one 3x3 submatrix exists (the whole grid), and its minimum element is -5.",
        ],
        "time": "O(m * n * log(max - min))",
        "space": "O(m * n)",
        "method": "maxMinSubmatrix",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        lo = min(min(row) for row in grid)
        hi = max(max(row) for row in grid)

        def feasible(thresh: int) -> bool:
            pref = [[0] * (n + 1) for _ in range(m + 1)]
            for r in range(m):
                row_g = grid[r]
                row_p = pref[r + 1]
                prev_p = pref[r]
                run = 0
                for c in range(n):
                    if row_g[c] < thresh:
                        run += 1
                    row_p[c + 1] = prev_p[c + 1] + run
            for r in range(k, m + 1):
                for c in range(k, n + 1):
                    bad = pref[r][c] - pref[r - k][c] - pref[r][c - k] + pref[r - k][c - k]
                    if bad == 0:
                        return True
            return False

        while lo < hi:
            mid = lo + (hi - lo + 1) // 2
            if feasible(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int m = grid.length, n = grid[0].length;
        long lo = grid[0][0], hi = grid[0][0];
        for (int[] row : grid) {
            for (int v : row) {
                if (v < lo) lo = v;
                if (v > hi) hi = v;
            }
        }
        int[][] pref = new int[m + 1][n + 1];
        while (lo < hi) {
            long mid = lo + (hi - lo + 1) / 2;
            for (int r = 0; r < m; r++) {
                int run = 0;
                for (int c = 0; c < n; c++) {
                    if (grid[r][c] < mid) {
                        run++;
                    }
                    pref[r + 1][c + 1] = pref[r][c + 1] + run;
                }
            }
            boolean ok = false;
            for (int r = k; r <= m && !ok; r++) {
                for (int c = k; c <= n; c++) {
                    int bad = pref[r][c] - pref[r - k][c] - pref[r][c - k] + pref[r - k][c - k];
                    if (bad == 0) {
                        ok = true;
                        break;
                    }
                }
            }
            if (ok) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return (int) lo;""",
        "brute": """        m, n = len(grid), len(grid[0])
        ans = -10**18
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                cur = min(grid[i][j] for i in range(r, r + k) for j in range(c, c + k))
                if cur > ans:
                    ans = cur
        return ans""",
        "visible": [
            {"grid": [[5, 4, 2], [3, 6, 7], [1, 8, 9]], "k": 2},
            {"grid": [[10, 20], [30, 40]], "k": 1},
            {"grid": [[-3, -1, 2], [-5, 4, 5], [1, 6, 7]], "k": 3},
        ],
        "hidden": [
            {"grid": [[-7]], "k": 1},
            {"grid": [[5, 5, 5], [5, 5, 5], [5, 5, 5]], "k": 2},
            {"grid": [[-1000000000, 1000000000], [1000000000, 1000000000]], "k": 2},
            {"grid": [[-1000000000, 1000000000], [1000000000, 1000000000]], "k": 1},
            {"grid": [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]], "k": 2},
            {"grid": [[9, 8], [7, 6], [5, 4], [3, 2]], "k": 2},
            {"grid": [[10, 1, 10, 10], [1, 10, 10, 10], [10, 10, 9, 8], [10, 10, 7, 9]], "k": 2},
            {"grid": [[-10, -2, -3, -4], [-5, -1, -2, -3], [-6, -2, -1, -2]], "k": 2},
            {"grid": _rand_grid(35, 35, -10000, 10000, 8609), "k": 7},
        ],
    },
    # -----------------------------------------------------------------------
    # 87. Find the Kth Smallest Sum of a Matrix With Sorted Rows
    # -----------------------------------------------------------------------
    {
        "slug": "87-kth-smallest-sum-of-sorted-matrix-rows",
        "title": "Find the Kth Smallest Sum of a Matrix With Sorted Rows",
        "difficulty": "Hard",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given an `m x n` integer matrix `mat` where every row is sorted in non-decreasing order, and a positive integer `k`. "
            "You are allowed to pick exactly one element from each row to form an array of length `m`. "
            "Return the `k`-th smallest array sum among all `n^m` possible arrays (1-indexed, counting multiplicity)."
        ),
        "cons": [
            "1 <= mat.length, mat[i].length <= 40",
            "1 <= mat[i][j] <= 5000",
            "1 <= k <= min(200, n^m)",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "Binary search the target sum `S` between `sum(row[0])` and `sum(row[-1])`.",
            "To check whether at least `k` combinations have sum `<= S`, run a bounded DFS starting from `base = sum(row[0])`, replacing `mat[r][0]` with `mat[r][c]` while `curSum <= S` and stopping as soon as the count reaches `k`. Every valid branch reaches at least one leaf (via `c = 0`), so at most `m * k` calls occur.",
        ],
        "explanations": [
            "All 9 row-choice sums sorted are [3, 5, 5, 7, 7, 9, 13, 15, 17], so the 5th smallest sum is 7.",
            "The 9th (largest) sum is 11 + 6 = 17.",
            "The smallest 7 sums are [4, 5, 7, 8, 8, 8, 9], so the 7th smallest sum is 9.",
        ],
        "time": "O(m * k * log(maxSum - minSum))",
        "space": "O(m)",
        "method": "kthSmallest",
        "params": [("mat", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        lo = sum(row[0] for row in mat)
        hi = sum(row[-1] for row in mat)
        base = lo

        def count_le(limit_sum: int) -> int:
            def dfs(r: int, cur: int, rem: int) -> int:
                if r == m:
                    return 1
                total = dfs(r + 1, cur, rem)
                if total >= rem:
                    return rem
                row = mat[r]
                base_r = row[0]
                for c in range(1, n):
                    nxt = cur + row[c] - base_r
                    if nxt > limit_sum:
                        break
                    total += dfs(r + 1, nxt, rem - total)
                    if total >= rem:
                        return rem
                return total

            return dfs(0, base, k)

        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = mat.length, n = mat[0].length;
        int lo = 0, hi = 0;
        for (int[] row : mat) {
            lo += row[0];
            hi += row[n - 1];
        }
        int base = lo;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (countLe(mat, 0, base, mid, k) >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "java_helpers": """    private int countLe(int[][] mat, int r, int cur, int limitSum, int rem) {
        if (r == mat.length) {
            return 1;
        }
        int total = countLe(mat, r + 1, cur, limitSum, rem);
        if (total >= rem) {
            return rem;
        }
        int[] row = mat[r];
        int baseR = row[0];
        for (int c = 1; c < row.length; c++) {
            int nxt = cur + row[c] - baseR;
            if (nxt > limitSum) {
                break;
            }
            total += countLe(mat, r + 1, nxt, limitSum, rem - total);
            if (total >= rem) {
                return rem;
            }
        }
        return total;
    }""",
        "brute": """        sums = [0]
        for row in mat:
            nxt = [a + b for a in sums for b in row]
            nxt.sort()
            sums = nxt[:k]
        return sums[k - 1]""",
        "visible": [
            {"mat": [[1, 3, 11], [2, 4, 6]], "k": 5},
            {"mat": [[1, 3, 11], [2, 4, 6]], "k": 9},
            {"mat": [[1, 10, 10], [1, 4, 5], [2, 3, 6]], "k": 7},
        ],
        "hidden": [
            {"mat": [[5]], "k": 1},
            {"mat": [[1, 2, 3, 4, 5]], "k": 4},
            {"mat": [[10], [20], [30]], "k": 1},
            {"mat": [[2, 2, 2], [2, 2, 2], [2, 2, 2]], "k": 20},
            {"mat": [[1, 1, 10], [2, 2, 9]], "k": 7},
            {"mat": [[1, 5000], [1, 5000], [1, 5000], [1, 5000]], "k": 16},
            {"mat": [[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]], "k": 50},
            {"mat": [[5, 8, 12, 20], [2, 4, 9, 15], [1, 6, 7, 11], [3, 3, 10, 14]], "k": 100},
            {"mat": _rand_row_sorted_mat(30, 25, 1, 5000, 8709), "k": 200},
        ],
    },
    # -----------------------------------------------------------------------
    # 88. Find Smallest Common Element in All Rows
    # -----------------------------------------------------------------------
    {
        "slug": "88-smallest-common-element-in-all-rows",
        "title": "Find Smallest Common Element in All Rows",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Microsoft", "Amazon", "Meta", "Google"],
        "desc": (
            "You are given an `m x n` integer matrix `mat` where every row is sorted in strictly increasing order. "
            "Return the smallest integer that is present in every row of `mat`. If there is no common element across all rows, return `-1`."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "1 <= mat[i][j] <= 10^4",
            "Every row of mat is sorted in strictly increasing order.",
        ],
        "hints": [
            "Any common element must appear in row `0`, and row `0` is already sorted in ascending order.",
            "For each candidate `x` in row `0`, binary search for `x` in rows `1..m-1`. You can optionally maintain a per-row lower bound index so each row is searched monotonically.",
        ],
        "explanations": [
            "The value 5 appears in all four rows and no smaller element appears in all rows.",
            "Both 2 and 3 appear in all rows; the smallest common element is 2.",
            "Row 0 and row 1 share no elements, so return -1.",
        ],
        "time": "O(m * n * log n)",
        "space": "O(1)",
        "method": "smallestCommonElement",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        if m == 1:
            return mat[0][0]
        for x in mat[0]:
            found_all = True
            for r in range(1, m):
                row = mat[r]
                idx = bisect.bisect_left(row, x)
                if idx == n or row[idx] != x:
                    found_all = False
                    break
            if found_all:
                return x
        return -1""",
        "java": """        int m = mat.length, n = mat[0].length;
        if (m == 1) {
            return mat[0][0];
        }
        for (int x : mat[0]) {
            boolean foundAll = true;
            for (int r = 1; r < m; r++) {
                int[] row = mat[r];
                int lo = 0, hi = n - 1;
                boolean found = false;
                while (lo <= hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] == x) {
                        found = true;
                        break;
                    } else if (row[mid] < x) {
                        lo = mid + 1;
                    } else {
                        hi = mid - 1;
                    }
                }
                if (!found) {
                    foundAll = false;
                    break;
                }
            }
            if (foundAll) {
                return x;
            }
        }
        return -1;""",
        "brute": """        common = set(mat[0])
        for row in mat[1:]:
            common &= set(row)
        return min(common) if common else -1""",
        "visible": [
            {"mat": [[1, 2, 3, 4, 5], [2, 4, 5, 8, 10], [3, 5, 7, 9, 11], [1, 3, 5, 7, 9]]},
            {"mat": [[1, 2, 3], [2, 3, 4], [2, 3, 5]]},
            {"mat": [[1, 2, 3], [4, 5, 6]]},
        ],
        "hidden": [
            {"mat": [[42]]},
            {"mat": [[10, 20, 30]]},
            {"mat": [[5], [5], [5]]},
            {"mat": [[5], [5], [6]]},
            {"mat": [[1, 10, 100, 10000], [2, 20, 200, 10000], [3, 30, 300, 10000]]},
            {"mat": [[1, 2, 3, 4], [2, 3, 4, 5], [3, 4, 5, 6], [4, 5, 6, 7]]},
            {"mat": [[1, 3, 5, 7], [2, 4, 6, 8], [1, 2, 3, 4]]},
            {"mat": _rand_strict_row_sorted_mat(25, 40, 1, 200, 8808, guarantee_common=137)},
            {"mat": _rand_strict_row_sorted_mat(40, 50, 1, 5000, 8809, guarantee_common=None)},
        ],
    },
    # -----------------------------------------------------------------------
    # 89. First Row Containing Target in Row-Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "89-first-row-containing-target-sorted-matrix",
        "title": "First Row Containing Target in Row-Sorted Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Microsoft", "Adobe", "Oracle"],
        "desc": (
            "You are given an `m x n` integer matrix `mat` where every row is sorted in non-decreasing order (columns are not "
            "necessarily sorted) and an integer `target`. "
            "Return the smallest 0-based row index that contains `target`, or `-1` if `target` does not appear in any row."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "-10^9 <= mat[i][j], target <= 10^9",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "Scan rows from `0` to `m - 1` so the first match you find is guaranteed to have the smallest row index.",
            "Skip rows where `target < mat[r][0]` or `target > mat[r][n - 1]`, and run standard binary search on candidate rows for `O(m log n)` time.",
        ],
        "explanations": [
            "Both row 1 and row 2 contain 5; the smallest row index is 1.",
            "Target 7 is absent from every row, so return -1.",
            "Row 0 already contains -2 at index 1, so return 0.",
        ],
        "time": "O(m log n)",
        "space": "O(1)",
        "method": "firstRowWithTarget",
        "params": [("mat", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(mat[0])
        for r, row in enumerate(mat):
            if row[0] <= target <= row[-1]:
                idx = bisect.bisect_left(row, target)
                if idx < n and row[idx] == target:
                    return r
        return -1""",
        "java": """        int n = mat[0].length;
        for (int r = 0; r < mat.length; r++) {
            int[] row = mat[r];
            if (row[0] <= target && target <= row[n - 1]) {
                int lo = 0, hi = n - 1;
                while (lo <= hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] == target) {
                        return r;
                    } else if (row[mid] < target) {
                        lo = mid + 1;
                    } else {
                        hi = mid - 1;
                    }
                }
            }
        }
        return -1;""",
        "brute": """        for r, row in enumerate(mat):
            if target in row:
                return r
        return -1""",
        "visible": [
            {"mat": [[1, 4, 7], [2, 5, 9], [0, 5, 8]], "target": 5},
            {"mat": [[1, 2, 3], [4, 5, 6]], "target": 7},
            {"mat": [[-5, -2, 0], [-2, 1, 3]], "target": -2},
        ],
        "hidden": [
            {"mat": [[9]], "target": 9},
            {"mat": [[9]], "target": 8},
            {"mat": [[10, 20, 30], [1, 2, 3], [4, 5, 6]], "target": 6},
            {"mat": [[1, 1, 1], [2, 2, 2], [3, 3, 3]], "target": 2},
            {"mat": [[-1000000000, 0, 1000000000]], "target": 1000000000},
            {"mat": [[5], [3], [1], [3], [5]], "target": 1},
            {"mat": [[1, 3, 5], [2, 4, 6], [0, 2, 4]], "target": 0},
            {"mat": [[1, 10, 20], [5, 15, 25], [2, 12, 22]], "target": 11},
            {"mat": _rand_row_sorted_mat(60, 60, -200, 200, 8909), "target": 42},
        ],
    },
    # -----------------------------------------------------------------------
    # 90. Count Occurrences of Target in Row-Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "90-count-occurrences-in-row-sorted-matrix",
        "title": "Count Occurrences of Target in Row-Sorted Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Bloomberg", "Atlassian"],
        "desc": (
            "You are given an `m x n` integer matrix `mat` where every row is sorted in non-decreasing order (columns are not "
            "necessarily sorted) and an integer `target`. "
            "Return the total number of times `target` appears across all rows of `mat` in `O(m log n)` time."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "-10^9 <= mat[i][j], target <= 10^9",
            "Every row of mat is sorted in non-decreasing order.",
        ],
        "hints": [
            "Because each row is sorted, all occurrences of `target` in a row are contiguous.",
            "For each row where `row[0] <= target <= row[n - 1]`, add `upper_bound(row, target) - lower_bound(row, target)` in `O(log n)` time.",
        ],
        "explanations": [
            "Target 2 appears 2 times in row 0, 2 times in row 1, and 1 time in row 2, totaling 5.",
            "Target 7 does not appear in any row, so return 0.",
            "All 4 entries equal 4, giving 4.",
        ],
        "time": "O(m log n)",
        "space": "O(1)",
        "method": "countOccurrencesMatrix",
        "params": [("mat", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        total = 0
        for row in mat:
            if row[0] <= target <= row[-1]:
                total += bisect.bisect_right(row, target) - bisect.bisect_left(row, target)
        return total""",
        "java": """        int n = mat[0].length;
        int total = 0;
        for (int[] row : mat) {
            if (row[0] <= target && target <= row[n - 1]) {
                int lo = 0, hi = n;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] < target) {
                        lo = mid + 1;
                    } else {
                        hi = mid;
                    }
                }
                int left = lo;
                lo = left;
                hi = n;
                while (lo < hi) {
                    int mid = (lo + hi) >>> 1;
                    if (row[mid] <= target) {
                        lo = mid + 1;
                    } else {
                        hi = mid;
                    }
                }
                total += lo - left;
            }
        }
        return total;""",
        "brute": """        return sum(1 for row in mat for x in row if x == target)""",
        "visible": [
            {"mat": [[1, 2, 2, 3], [2, 2, 4, 5], [0, 1, 2, 6]], "target": 2},
            {"mat": [[1, 3, 5], [2, 4, 6]], "target": 7},
            {"mat": [[4, 4], [4, 4]], "target": 4},
        ],
        "hidden": [
            {"mat": [[0]], "target": 0},
            {"mat": [[0]], "target": 1},
            {"mat": [[-5, -5, -5, -1, 0]], "target": -5},
            {"mat": [[3], [3], [1], [3]], "target": 3},
            {"mat": [[-1000000000, -1000000000], [-1000000000, 1000000000]], "target": -1000000000},
            {"mat": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "target": 5},
            {"mat": [[1, 5, 5, 5], [5, 5, 5, 9], [0, 5, 10, 10]], "target": 5},
            {"mat": [[-10, -2, 0, 0], [0, 0, 0, 1], [-1, 0, 2, 3]], "target": 0},
            {"mat": _rand_row_sorted_mat(60, 60, -15, 15, 9009), "target": 3},
        ],
    },
    # -----------------------------------------------------------------------
    # 91. Floor of Target in Strictly Sorted 2D Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "91-find-floor-in-sorted-2d-matrix",
        "title": "Floor of Target in Strictly Sorted 2D Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Microsoft", "Apple"],
        "desc": (
            "You are given an `m x n` matrix `mat` of non-negative integers that is strictly increasing in row-major order "
            "(each row is strictly increasing, and the first element of each row is strictly greater than the last element of the previous row), "
            "along with an integer `target`. "
            "Return the floor of `target` in `mat` — the largest element in `mat` that is less than or equal to `target` — "
            "or `-1` if no such element exists. Your solution must run in `O(log(m * n))` time."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "0 <= mat[i][j] <= 10^9",
            "-10^9 <= target <= 10^9",
            "Flattening mat in row-major order yields a strictly increasing array.",
        ],
        "hints": [
            "Because the matrix is strictly sorted in row-major order, treat it as a 1D sorted array of length `m * n` via `(mid / n, mid % n)`.",
            "Maintain `ans = -1`; whenever `val <= target`, update `ans = val` and search the right half (`lo = mid + 1`), otherwise search the left half (`hi = mid - 1`).",
        ],
        "explanations": [
            "The largest element <= 11 in the matrix is 10.",
            "Target 6 is present in the matrix, so its floor is 6.",
            "Every element in the matrix is greater than 3, so return -1.",
        ],
        "time": "O(log(m * n))",
        "space": "O(1)",
        "method": "findFloorMatrix",
        "params": [("mat", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        lo, hi = 0, m * n - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = mat[mid // n][mid % n]
            if val <= target:
                ans = val
                lo = mid + 1
            else:
                hi = mid - 1
        return ans""",
        "java": """        int m = mat.length, n = mat[0].length;
        int lo = 0, hi = m * n - 1;
        int ans = -1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int val = mat[mid / n][mid % n];
            if (val <= target) {
                ans = val;
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return ans;""",
        "brute": """        ans = -1
        for row in mat:
            for x in row:
                if x <= target and x > ans:
                    ans = x
        return ans""",
        "visible": [
            {"mat": [[1, 3, 5], [7, 10, 12], [15, 20, 25]], "target": 11},
            {"mat": [[2, 4, 6], [8, 10, 12]], "target": 6},
            {"mat": [[5, 8], [12, 20]], "target": 3},
        ],
        "hidden": [
            {"mat": [[0]], "target": 0},
            {"mat": [[0]], "target": -1},
            {"mat": [[1, 5, 9], [12, 18, 25]], "target": 100},
            {"mat": [[1, 5, 9], [12, 18, 25]], "target": 1},
            {"mat": [[0, 10, 20, 30, 40]], "target": 25},
            {"mat": [[2], [6], [11], [19]], "target": 10},
            {"mat": [[0, 500000000], [999999999, 1000000000]], "target": 999999998},
            {"mat": [[10, 20, 30], [40, 50, 60]], "target": -1000000000},
            {"mat": _rand_row_major_sorted_mat(50, 50, 0, [1, 2, 3, 5, 7], 9109), "target": 4500},
        ],
    },
    # -----------------------------------------------------------------------
    # 92. Ceiling of Target in Strictly Sorted 2D Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "92-find-ceil-in-sorted-2d-matrix",
        "title": "Ceiling of Target in Strictly Sorted 2D Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Microsoft", "Salesforce"],
        "desc": (
            "You are given an `m x n` matrix `mat` of non-negative integers that is strictly increasing in row-major order "
            "(each row is strictly increasing, and the first element of each row is strictly greater than the last element of the previous row), "
            "along with an integer `target`. "
            "Return the ceiling of `target` in `mat` — the smallest element in `mat` that is greater than or equal to `target` — "
            "or `-1` if no such element exists. Your solution must run in `O(log(m * n))` time."
        ),
        "cons": [
            "1 <= mat.length <= 500",
            "1 <= mat[i].length <= 500",
            "0 <= mat[i][j] <= 10^9",
            "-10^9 <= target <= 10^9",
            "Flattening mat in row-major order yields a strictly increasing array.",
        ],
        "hints": [
            "Treat the strictly sorted matrix as a virtual 1D array of size `m * n` using `r = mid / n` and `c = mid % n`.",
            "Maintain `ans = -1`; whenever `val >= target`, record `ans = val` and shrink the right boundary (`hi = mid - 1`), otherwise set `lo = mid + 1`.",
        ],
        "explanations": [
            "The smallest element >= 11 in the matrix is 12.",
            "Target 6 is present in the matrix, so its ceiling is 6.",
            "Every element in the matrix is smaller than 25, so return -1.",
        ],
        "time": "O(log(m * n))",
        "space": "O(1)",
        "method": "findCeilMatrix",
        "params": [("mat", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        lo, hi = 0, m * n - 1
        ans = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = mat[mid // n][mid % n]
            if val >= target:
                ans = val
                hi = mid - 1
            else:
                lo = mid + 1
        return ans""",
        "java": """        int m = mat.length, n = mat[0].length;
        int lo = 0, hi = m * n - 1;
        int ans = -1;
        while (lo <= hi) {
            int mid = (lo + hi) >>> 1;
            int val = mat[mid / n][mid % n];
            if (val >= target) {
                ans = val;
                hi = mid - 1;
            } else {
                lo = mid + 1;
            }
        }
        return ans;""",
        "brute": """        ans = None
        for row in mat:
            for x in row:
                if x >= target and (ans is None or x < ans):
                    ans = x
        return -1 if ans is None else ans""",
        "visible": [
            {"mat": [[1, 3, 5], [7, 10, 12], [15, 20, 25]], "target": 11},
            {"mat": [[2, 4, 6], [8, 10, 12]], "target": 6},
            {"mat": [[5, 8], [12, 20]], "target": 25},
        ],
        "hidden": [
            {"mat": [[0]], "target": 0},
            {"mat": [[0]], "target": 1},
            {"mat": [[0]], "target": -5},
            {"mat": [[1, 5, 9], [12, 18, 25]], "target": 25},
            {"mat": [[0, 10, 20, 30, 40]], "target": 21},
            {"mat": [[2], [6], [11], [19]], "target": 12},
            {"mat": [[0, 500000000], [999999999, 1000000000]], "target": 500000001},
            {"mat": [[10, 20, 30], [40, 50, 60]], "target": -1000000000},
            {"mat": _rand_row_major_sorted_mat(50, 50, 0, [1, 2, 3, 5, 7], 9209), "target": 4500},
        ],
    },
    # -----------------------------------------------------------------------
    # 93. Count Elements Strictly Greater Than Target in Sorted Matrix
    # -----------------------------------------------------------------------
    {
        "slug": "93-count-strictly-greater-in-sorted-matrix",
        "title": "Count Elements Strictly Greater Than Target in Sorted Matrix",
        "difficulty": "Easy",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Adobe", "LinkedIn"],
        "desc": (
            "You are given an `m x n` integer matrix `matrix` where every row and every column is sorted in non-decreasing order, "
            "along with an integer `target`. "
            "Return the number of elements in `matrix` that are strictly greater than `target` in `O(m + n)` time."
        ),
        "cons": [
            "1 <= matrix.length <= 500",
            "1 <= matrix[i].length <= 500",
            "-10^9 <= matrix[i][j], target <= 10^9",
            "Every row and every column of matrix is sorted in non-decreasing order.",
        ],
        "hints": [
            "Start at the top-right corner `(0, n - 1)` where moving left decreases values and moving down increases values.",
            "Whenever `matrix[r][c] > target`, every cell below it in column `c` is also `> target`, so add `m - r` and move left; otherwise move down.",
        ],
        "explanations": [
            "The elements strictly greater than 11 are 12, 13, 13, and 15, totaling 4.",
            "No element is strictly greater than 3, so return 0.",
            "All 4 elements are strictly greater than -5, so return 4.",
        ],
        "time": "O(m + n)",
        "space": "O(1)",
        "method": "countStrictlyGreater",
        "params": [("matrix", "int[][]"), ("target", "int")],
        "ret": "int",
        "py": """        m, n = len(matrix), len(matrix[0])
        r, c = 0, n - 1
        cnt = 0
        while r < m and c >= 0:
            if matrix[r][c] > target:
                cnt += m - r
                c -= 1
            else:
                r += 1
        return cnt""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int r = 0, c = n - 1;
        int cnt = 0;
        while (r < m && c >= 0) {
            if (matrix[r][c] > target) {
                cnt += m - r;
                c--;
            } else {
                r++;
            }
        }
        return cnt;""",
        "brute": """        return sum(1 for row in matrix for x in row if x > target)""",
        "visible": [
            {"matrix": [[1, 5, 9], [10, 11, 13], [12, 13, 15]], "target": 11},
            {"matrix": [[-5, -2], [-1, 3]], "target": 3},
            {"matrix": [[-2, 0], [1, 4]], "target": -5},
        ],
        "hidden": [
            {"matrix": [[0]], "target": 0},
            {"matrix": [[0]], "target": -1},
            {"matrix": [[5, 5, 5], [5, 5, 5]], "target": 5},
            {"matrix": [[5, 5, 5], [5, 5, 5]], "target": 4},
            {"matrix": [[-1000000000, 0, 1000000000]], "target": 0},
            {"matrix": [[-10], [-5], [0], [5], [10]], "target": -1},
            {"matrix": [[1, 2, 2, 4], [2, 2, 3, 5], [2, 3, 3, 6]], "target": 2},
            {"matrix": [[-9, -4, 0, 7], [-6, -2, 3, 9], [-1, 1, 5, 12]], "target": 0},
            {"matrix": _rand_rc_sorted_mat(50, 50, -100, 5, 9309), "target": 150},
        ],
    },
    # -----------------------------------------------------------------------
    # 94. Kth Smallest Sum in Grid Addition Table
    # -----------------------------------------------------------------------
    {
        "slug": "94-kth-smallest-in-addition-table",
        "title": "Kth Smallest Sum in Grid Addition Table",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": (
            "You are given two non-decreasing integer arrays `rowVals` of length `m` and `colVals` of length `n`, "
            "which define a virtual `m x n` addition table `M` with `M[i][j] = rowVals[i] + colVals[j]`. "
            "Given a 1-indexed 64-bit integer `k`, return the `k`-th smallest value in `M` (counting duplicates with multiplicity) as a `long`."
        ),
        "cons": [
            "1 <= rowVals.length, colVals.length <= 5 * 10^4",
            "-10^9 <= rowVals[i], colVals[j] <= 10^9",
            "rowVals and colVals are sorted in non-decreasing order.",
            "1 <= k <= rowVals.length * colVals.length",
        ],
        "hints": [
            "The virtual grid `M` has non-decreasing rows and columns, with minimum `rowVals[0] + colVals[0]` and maximum `rowVals[m-1] + colVals[n-1]`.",
            "Binary search the 64-bit sum `mid`, and count pairs with `rowVals[i] + colVals[j] <= mid` in `O(m + n)` using a two-pointer staircase sweep.",
        ],
        "explanations": [
            "The 9 pairwise sums sorted are [3, 5, 5, 7, 7, 7, 9, 9, 11], so the 4th smallest sum is 7.",
            "The 6 pairwise sums sorted are [-8, -3, -1, -1, 4, 6], so the 3rd smallest sum is -1.",
            "The sums are [11, 12, 13], so the 2nd smallest is 12.",
        ],
        "time": "O((m + n) log(maxSum - minSum))",
        "space": "O(1)",
        "method": "kthSmallestAdditionTable",
        "params": [("rowVals", "int[]"), ("colVals", "int[]"), ("k", "long")],
        "ret": "long",
        "py": """        m, n = len(rowVals), len(colVals)
        lo = rowVals[0] + colVals[0]
        hi = rowVals[-1] + colVals[-1]
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            j = n - 1
            for a in rowVals:
                while j >= 0 and a + colVals[j] > mid:
                    j -= 1
                if j < 0:
                    break
                cnt += j + 1
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = rowVals.length, n = colVals.length;
        long lo = (long) rowVals[0] + colVals[0];
        long hi = (long) rowVals[m - 1] + colVals[n - 1];
        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = 0;
            int j = n - 1;
            for (int a : rowVals) {
                while (j >= 0 && (long) a + colVals[j] > mid) {
                    j--;
                }
                if (j < 0) {
                    break;
                }
                cnt += j + 1;
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        vals = [a + b for a in rowVals for b in colVals]
        vals.sort()
        return vals[k - 1]""",
        "visible": [
            {"rowVals": [1, 3, 5], "colVals": [2, 4, 6], "k": 4},
            {"rowVals": [-5, 0, 2], "colVals": [-3, 4], "k": 3},
            {"rowVals": [10], "colVals": [1, 2, 3], "k": 2},
        ],
        "hidden": [
            {"rowVals": [0], "colVals": [0], "k": 1},
            {"rowVals": [-1000000000, 1000000000], "colVals": [-1000000000, 1000000000], "k": 1},
            {"rowVals": [-1000000000, 1000000000], "colVals": [-1000000000, 1000000000], "k": 4},
            {"rowVals": [5, 5, 5], "colVals": [5, 5, 5], "k": 5},
            {"rowVals": [-10, -8, -3, -1], "colVals": [-7, -4, -2], "k": 9},
            {"rowVals": [-2, 0, 0, 3], "colVals": [-1, 0, 2, 2], "k": 8},
            {"rowVals": [1, 1, 2, 5, 8], "colVals": [3, 4, 4, 9], "k": 1},
            {"rowVals": [1, 1, 2, 5, 8], "colVals": [3, 4, 4, 9], "k": 20},
            {
                "rowVals": _rand_sorted_ints(300, -1000000000, 1000000000, 9408),
                "colVals": _rand_sorted_ints(300, -1000000000, 1000000000, 9409),
                "k": 45678,
            },
        ],
    },
    # -----------------------------------------------------------------------
    # 95. Kth Smallest Product of Two Sorted Arrays
    # -----------------------------------------------------------------------
    {
        "slug": "95-kth-smallest-product-of-two-sorted-arrays",
        "title": "Kth Smallest Product of Two Sorted Arrays",
        "difficulty": "Hard",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Netflix"],
        "desc": (
            "Given two sorted (non-decreasing) 0-indexed integer arrays `nums1` and `nums2` (which may contain negative, zero, "
            "and positive values) and a 1-indexed 64-bit integer `k`, return the `k`-th smallest product `nums1[i] * nums2[j]` "
            "over all `0 <= i < nums1.length` and `0 <= j < nums2.length` as a `long`."
        ),
        "cons": [
            "1 <= nums1.length, nums2.length <= 5 * 10^4",
            "-10^5 <= nums1[i], nums2[j] <= 10^5",
            "nums1 and nums2 are sorted in non-decreasing order.",
            "1 <= k <= nums1.length * nums2.length",
        ],
        "hints": [
            "Binary search the product value `mid` across the interval bounded by the minimum and maximum of the four corner products `nums1[0|-1] * nums2[0|-1]`.",
            "Partition `nums1` into negative, zero, and positive slices. For each sign group (and depending on whether `mid >= 0` or `mid < 0`), the threshold in `nums2` moves monotonically, allowing an exact, division-free `O(m + n)` two-pointer count per iteration.",
        ],
        "explanations": [
            "All 4 products sorted are [6, 8, 15, 20], so the 2nd smallest product is 8.",
            "All 8 products sorted are [-16, -8, -8, -4, 0, 0, 6, 12], so the 6th smallest product is 0.",
            "The smallest 3 products are (-2)*5 = -10, (-2)*4 = -8, and 2*(-3) = -6, so the 3rd smallest is -6.",
        ],
        "time": "O((m + n) log(maxProd - minProd))",
        "space": "O(1)",
        "method": "kthSmallestProduct",
        "params": [("nums1", "int[]"), ("nums2", "int[]"), ("k", "long")],
        "ret": "long",
        "py": """        m, n = len(nums1), len(nums2)
        neg_end = bisect.bisect_left(nums1, 0)
        pos_start = bisect.bisect_right(nums1, 0)
        zero_cnt = pos_start - neg_end

        corners = [
            nums1[0] * nums2[0],
            nums1[0] * nums2[-1],
            nums1[-1] * nums2[0],
            nums1[-1] * nums2[-1],
        ]
        lo, hi = min(corners), max(corners)

        def count_le(mid: int) -> int:
            cnt = zero_cnt * n if mid >= 0 else 0
            if mid >= 0:
                j = n - 1
                for i in range(pos_start, m):
                    a = nums1[i]
                    while j >= 0 and a * nums2[j] > mid:
                        j -= 1
                    cnt += j + 1
                j = n
                for i in range(neg_end):
                    a = nums1[i]
                    while j > 0 and a * nums2[j - 1] <= mid:
                        j -= 1
                    cnt += n - j
            else:
                j = 0
                for i in range(pos_start, m):
                    a = nums1[i]
                    while j < n and a * nums2[j] <= mid:
                        j += 1
                    cnt += j
                j = 0
                for i in range(neg_end):
                    a = nums1[i]
                    while j < n and a * nums2[j] > mid:
                        j += 1
                    cnt += n - j
            return cnt

        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = nums1.length, n = nums2.length;
        int negEnd = 0;
        while (negEnd < m && nums1[negEnd] < 0) {
            negEnd++;
        }
        int posStart = negEnd;
        while (posStart < m && nums1[posStart] == 0) {
            posStart++;
        }
        long zeroCnt = posStart - negEnd;

        long c1 = (long) nums1[0] * nums2[0];
        long c2 = (long) nums1[0] * nums2[n - 1];
        long c3 = (long) nums1[m - 1] * nums2[0];
        long c4 = (long) nums1[m - 1] * nums2[n - 1];
        long lo = Math.min(Math.min(c1, c2), Math.min(c3, c4));
        long hi = Math.max(Math.max(c1, c2), Math.max(c3, c4));

        while (lo < hi) {
            long mid = lo + (hi - lo) / 2;
            long cnt = mid >= 0 ? zeroCnt * n : 0L;
            if (mid >= 0) {
                int j = n - 1;
                for (int i = posStart; i < m; i++) {
                    long a = nums1[i];
                    while (j >= 0 && a * nums2[j] > mid) {
                        j--;
                    }
                    cnt += j + 1;
                }
                j = n;
                for (int i = 0; i < negEnd; i++) {
                    long a = nums1[i];
                    while (j > 0 && a * nums2[j - 1] <= mid) {
                        j--;
                    }
                    cnt += n - j;
                }
            } else {
                int j = 0;
                for (int i = posStart; i < m; i++) {
                    long a = nums1[i];
                    while (j < n && a * nums2[j] <= mid) {
                        j++;
                    }
                    cnt += j;
                }
                j = 0;
                for (int i = 0; i < negEnd; i++) {
                    long a = nums1[i];
                    while (j < n && a * nums2[j] > mid) {
                        j++;
                    }
                    cnt += n - j;
                }
            }
            if (cnt >= k) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        vals = [a * b for a in nums1 for b in nums2]
        vals.sort()
        return vals[k - 1]""",
        "visible": [
            {"nums1": [2, 5], "nums2": [3, 4], "k": 2},
            {"nums1": [-4, -2, 0, 3], "nums2": [2, 4], "k": 6},
            {"nums1": [-2, -1, 0, 1, 2], "nums2": [-3, -1, 2, 4, 5], "k": 3},
        ],
        "hidden": [
            {"nums1": [0], "nums2": [0], "k": 1},
            {"nums1": [-100000, 100000], "nums2": [-100000, 100000], "k": 1},
            {"nums1": [-100000, 100000], "nums2": [-100000, 100000], "k": 4},
            {"nums1": [-5, -3, -1], "nums2": [-6, -4, -2], "k": 5},
            {"nums1": [-5, -3, -1], "nums2": [2, 4, 6], "k": 4},
            {"nums1": [0, 0, 0], "nums2": [-5, 0, 5], "k": 5},
            {"nums1": [-3, -2, -1, 0, 0, 1, 2], "nums2": [-4, -2, 0, 1, 3], "k": 18},
            {"nums1": [-10, -5, -1, 1, 5, 10], "nums2": [-9, -3, -1, 2, 7], "k": 15},
            {
                "nums1": _rand_sorted_ints(260, -100000, 100000, 9508),
                "nums2": _rand_sorted_ints(260, -100000, 100000, 9509),
                "k": 31415,
            },
        ],
    },
    # -----------------------------------------------------------------------
    # 96. Minimum Threshold Path in Elevation Grid
    # -----------------------------------------------------------------------
    {
        "slug": "96-minimum-threshold-path-in-elevation-grid",
        "title": "Minimum Threshold Path in Elevation Grid",
        "difficulty": "Hard",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` of non-negative elevations. "
            "Starting at the top-left cell `(0, 0)`, you want to reach the bottom-right cell `(m - 1, n - 1)` by moving "
            "4-directionally (up, down, left, right). "
            "Find the minimum threshold `T` such that there exists a valid path from `(0, 0)` to `(m - 1, n - 1)` "
            "visiting only cells `(r, c)` with `grid[r][c] <= T`."
        ),
        "cons": [
            "1 <= grid.length <= 200",
            "1 <= grid[i].length <= 200",
            "0 <= grid[r][c] <= 10^9",
        ],
        "hints": [
            "If a path exists with threshold `T`, it also exists for any `T' > T`, so the minimum threshold can be found via binary search.",
            "Search `T` in `[max(grid[0][0], grid[m-1][n-1]), max(grid)]` and check reachability from `(0, 0)` to `(m - 1, n - 1)` using BFS over cells with value `<= T`.",
        ],
        "explanations": [
            "Any path must end at (1, 1) with elevation 3, and (0, 0) -> (1, 0) -> (1, 1) only visits values <= 3.",
            "The winding path 0->1->2->3->4->5->16->15->14->13->12->11->10->9->8->7->6 reaches (4, 4) with maximum cell value 16.",
            "Starting at (0, 0) already requires T >= 5, and moving (0,0)->(0,1)->(0,2)->(1,2)->(2,2) stays <= 5.",
        ],
        "time": "O(m * n * log(maxVal))",
        "space": "O(m * n)",
        "method": "minThresholdPath",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        lo = max(grid[0][0], grid[m - 1][n - 1])
        hi = max(max(row) for row in grid)

        def can_reach(thresh: int) -> bool:
            if m == 1 and n == 1:
                return True
            vis = [[False] * n for _ in range(m)]
            vis[0][0] = True
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc] and grid[nr][nc] <= thresh:
                        if nr == m - 1 and nc == n - 1:
                            return True
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        while lo < hi:
            mid = (lo + hi) // 2
            if can_reach(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = grid.length, n = grid[0].length;
        int lo = Math.max(grid[0][0], grid[m - 1][n - 1]);
        int hi = lo;
        for (int[] row : grid) {
            for (int v : row) {
                if (v > hi) hi = v;
            }
        }
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[m * n];
        int[] qc = new int[m * n];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            boolean reached = (m == 1 && n == 1);
            if (!reached) {
                boolean[][] vis = new boolean[m][n];
                vis[0][0] = true;
                int head = 0, tail = 0;
                qr[tail] = 0;
                qc[tail++] = 0;
                while (head < tail && !reached) {
                    int r = qr[head];
                    int c = qc[head++];
                    for (int d = 0; d < 4; d++) {
                        int nr = r + dr[d];
                        int nc = c + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && !vis[nr][nc] && grid[nr][nc] <= mid) {
                            if (nr == m - 1 && nc == n - 1) {
                                reached = true;
                                break;
                            }
                            vis[nr][nc] = true;
                            qr[tail] = nr;
                            qc[tail++] = nc;
                        }
                    }
                }
            }
            if (reached) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        m, n = len(grid), len(grid[0])
        dist = [[10**18] * n for _ in range(m)]
        dist[0][0] = grid[0][0]
        pq = [(grid[0][0], 0, 0)]
        while pq:
            d, r, c = heapq.heappop(pq)
            if r == m - 1 and c == n - 1:
                return d
            if d > dist[r][c]:
                continue
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    nd = d if d >= grid[nr][nc] else grid[nr][nc]
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        heapq.heappush(pq, (nd, nr, nc))
        return dist[m - 1][n - 1]""",
        "visible": [
            {"grid": [[0, 2], [1, 3]]},
            {
                "grid": [
                    [0, 1, 2, 3, 4],
                    [24, 23, 22, 21, 5],
                    [12, 13, 14, 15, 16],
                    [11, 17, 18, 19, 20],
                    [10, 9, 8, 7, 6],
                ]
            },
            {"grid": [[5, 1, 1], [5, 5, 1], [5, 5, 2]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1000000000]]},
            {"grid": [[3, 10, 4, 8, 2]]},
            {"grid": [[4], [9], [1], [7]]},
            {"grid": [[0, 1000000000], [1000000000, 0]]},
            {"grid": [[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]]},
            {"grid": [[5, 5, 5], [5, 5, 5], [5, 5, 5]]},
            {"grid": [[10, 1, 1, 1], [10, 10, 10, 1], [1, 1, 1, 1], [1, 10, 10, 10], [1, 1, 1, 2]]},
            {"grid": _rand_grid(45, 45, 0, 1000000000, 9609)},
        ],
    },
    # -----------------------------------------------------------------------
    # 97. Path With Maximum Minimum Value
    # -----------------------------------------------------------------------
    {
        "slug": "97-maximum-minimum-value-path-in-grid",
        "title": "Path With Maximum Minimum Value",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` of non-negative integers. "
            "The score of a 4-directional path from `(0, 0)` to `(m - 1, n - 1)` is the minimum value of all cells visited along the path "
            "(including both endpoints). Return the maximum score of any valid path from `(0, 0)` to `(m - 1, n - 1)`."
        ),
        "cons": [
            "1 <= grid.length <= 200",
            "1 <= grid[i].length <= 200",
            "0 <= grid[r][c] <= 10^9",
        ],
        "hints": [
            "The maximum path score cannot exceed `min(grid[0][0], grid[m-1][n-1])`, and feasibility of achieving score `>= T` is monotonic in `T`.",
            "Binary search `T` in `[0, min(grid[0][0], grid[m-1][n-1])]` (using upper mid) and check via BFS whether `(m - 1, n - 1)` is reachable using only cells `>= T`.",
        ],
        "explanations": [
            "The path 5 -> 4 -> 5 -> 6 -> 6 has minimum cell value 4, which is the maximum possible.",
            "There is a path using only cells with value 2 from (0, 0) to (1, 5), giving score 2.",
            "The path 3->4->6->3->4->7->7->8->9->4->3->8->8->3->4->4->6->5->4->3 stays >= 3 at every step.",
        ],
        "time": "O(m * n * log(minStartEnd))",
        "space": "O(m * n)",
        "method": "maximumMinimumPath",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        lo = 0
        hi = min(grid[0][0], grid[m - 1][n - 1])

        def can_reach(thresh: int) -> bool:
            if m == 1 and n == 1:
                return True
            vis = [[False] * n for _ in range(m)]
            vis[0][0] = True
            q = deque([(0, 0)])
            while q:
                r, c = q.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc] and grid[nr][nc] >= thresh:
                        if nr == m - 1 and nc == n - 1:
                            return True
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_reach(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int m = grid.length, n = grid[0].length;
        int lo = 0;
        int hi = Math.min(grid[0][0], grid[m - 1][n - 1]);
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[m * n];
        int[] qc = new int[m * n];
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            boolean reached = (m == 1 && n == 1);
            if (!reached) {
                boolean[][] vis = new boolean[m][n];
                vis[0][0] = true;
                int head = 0, tail = 0;
                qr[tail] = 0;
                qc[tail++] = 0;
                while (head < tail && !reached) {
                    int r = qr[head];
                    int c = qc[head++];
                    for (int d = 0; d < 4; d++) {
                        int nr = r + dr[d];
                        int nc = c + dc[d];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && !vis[nr][nc] && grid[nr][nc] >= mid) {
                            if (nr == m - 1 && nc == n - 1) {
                                reached = true;
                                break;
                            }
                            vis[nr][nc] = true;
                            qr[tail] = nr;
                            qc[tail++] = nc;
                        }
                    }
                }
            }
            if (reached) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "brute": """        m, n = len(grid), len(grid[0])
        best = [[-1] * n for _ in range(m)]
        best[0][0] = grid[0][0]
        pq = [(-grid[0][0], 0, 0)]
        while pq:
            neg_v, r, c = heapq.heappop(pq)
            v = -neg_v
            if r == m - 1 and c == n - 1:
                return v
            if v < best[r][c]:
                continue
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    nv = v if v <= grid[nr][nc] else grid[nr][nc]
                    if nv > best[nr][nc]:
                        best[nr][nc] = nv
                        heapq.heappush(pq, (-nv, nr, nc))
        return best[m - 1][n - 1]""",
        "visible": [
            {"grid": [[5, 4, 5], [1, 2, 6], [7, 4, 6]]},
            {"grid": [[2, 2, 1, 2, 2, 2], [1, 2, 2, 2, 1, 2]]},
            {
                "grid": [
                    [3, 4, 6, 3, 4],
                    [0, 2, 1, 1, 7],
                    [8, 8, 3, 2, 7],
                    [3, 2, 4, 9, 8],
                    [4, 1, 2, 0, 0],
                    [4, 6, 5, 4, 3],
                ]
            },
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1000000000]]},
            {"grid": [[8, 3, 9, 5, 7]]},
            {"grid": [[9], [2], [8], [4]]},
            {"grid": [[1000000000, 0], [0, 1000000000]]},
            {"grid": [[7, 7, 7], [7, 7, 7], [7, 7, 7]]},
            {"grid": [[9, 1, 9, 9, 9], [9, 1, 9, 1, 9], [9, 9, 9, 1, 9]]},
            {"grid": [[5, 0, 5, 5], [5, 5, 0, 5], [0, 5, 5, 5]]},
            {"grid": _rand_grid(45, 45, 0, 1000000000, 9709)},
        ],
    },
    # -----------------------------------------------------------------------
    # 98. Last Day Where You Can Still Cross
    # -----------------------------------------------------------------------
    {
        "slug": "98-last-day-where-you-can-still-cross",
        "title": "Last Day Where You Can Still Cross",
        "difficulty": "Hard",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Meta", "Amazon", "Apple"],
        "desc": (
            "There is a 1-based binary matrix of size `row x col` where `0` represents land and `1` represents water. "
            "Initially on day `0`, the entire matrix is land. On each day `d` (`1 <= d <= row * col`), the cell `cells[d - 1] = [r, c]` "
            "(1-indexed) becomes covered with water. "
            "You may start from any land cell in the top row and walk 4-directionally through land cells to any land cell in the bottom row. "
            "Return the last day on which it is still possible to walk from the top row to the bottom row."
        ),
        "cons": [
            "2 <= row, col <= 200",
            "4 <= row * col <= 2 * 10^4",
            "cells.length == row * col",
            "1 <= cells[i][0] <= row",
            "1 <= cells[i][1] <= col",
            "All values in cells are unique.",
        ],
        "hints": [
            "Once crossing becomes impossible on day `d`, it remains impossible for all days `> d`, so the last crossable day can be found via binary search on `[0, row * col]`.",
            "To test day `d`, mark `cells[0..d-1]` as flooded and run a multi-source BFS starting from all unflooded cells in row `0` to check if row `row - 1` is reachable.",
        ],
        "explanations": [
            "After day 2, cells (1, 1) and (2, 1) are flooded, leaving column 2 open as a path; day 3 floods (1, 2) and blocks crossing.",
            "After day 1, (1, 2) -> (2, 2) is open, but day 2 floods (1, 2) so the entire top row is underwater.",
            "After day 3, the path (1, 3) -> (2, 3) -> (2, 2) -> (3, 2) still crosses from top to bottom; day 4 floods (2, 2) and blocks crossing.",
        ],
        "time": "O(row * col * log(row * col))",
        "space": "O(row * col)",
        "method": "latestDayToCross",
        "params": [("row", "int"), ("col", "int"), ("cells", "int[][]")],
        "ret": "int",
        "py": """        def can_cross(day: int) -> bool:
            grid = [[0] * col for _ in range(row)]
            for i in range(day):
                r, c = cells[i]
                grid[r - 1][c - 1] = 1
            q = deque()
            for c in range(col):
                if grid[0][c] == 0:
                    grid[0][c] = 1
                    q.append((0, c))
            while q:
                r, c = q.popleft()
                if r == row - 1:
                    return True
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 0:
                        if nr == row - 1:
                            return True
                        grid[nr][nc] = 1
                        q.append((nr, nc))
            return False

        lo, hi = 0, len(cells)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_cross(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int total = cells.length;
        int lo = 0, hi = total;
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[row * col];
        int[] qc = new int[row * col];
        while (lo < hi) {
            int mid = lo + (hi - lo + 1) / 2;
            boolean[][] blocked = new boolean[row][col];
            for (int i = 0; i < mid; i++) {
                blocked[cells[i][0] - 1][cells[i][1] - 1] = true;
            }
            int head = 0, tail = 0;
            for (int c = 0; c < col; c++) {
                if (!blocked[0][c]) {
                    blocked[0][c] = true;
                    qr[tail] = 0;
                    qc[tail++] = c;
                }
            }
            boolean ok = false;
            while (head < tail && !ok) {
                int r = qr[head];
                int c = qc[head++];
                if (r == row - 1) {
                    ok = true;
                    break;
                }
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d];
                    int nc = c + dc[d];
                    if (nr >= 0 && nr < row && nc >= 0 && nc < col && !blocked[nr][nc]) {
                        if (nr == row - 1) {
                            ok = true;
                            break;
                        }
                        blocked[nr][nc] = true;
                        qr[tail] = nr;
                        qc[tail++] = nc;
                    }
                }
            }
            if (ok) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "brute": """        n = row * col
        top = n
        bot = n + 1
        parent = list(range(n + 2))
        land = [[False] * col for _ in range(row)]

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[ra] = rb

        for day in range(len(cells) - 1, -1, -1):
            r, c = cells[day][0] - 1, cells[day][1] - 1
            land[r][c] = True
            idx = r * col + c
            if r == 0:
                union(idx, top)
            if r == row - 1:
                union(idx, bot)
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < row and 0 <= nc < col and land[nr][nc]:
                    union(idx, nr * col + nc)
            if find(top) == find(bot):
                return day
        return 0""",
        "visible": [
            {"row": 2, "col": 2, "cells": [[1, 1], [2, 1], [1, 2], [2, 2]]},
            {"row": 2, "col": 2, "cells": [[1, 1], [1, 2], [2, 1], [2, 2]]},
            {
                "row": 3,
                "col": 3,
                "cells": [[1, 2], [2, 1], [3, 3], [2, 2], [1, 1], [1, 3], [2, 3], [3, 2], [3, 1]],
            },
        ],
        "hidden": [
            {"row": 2, "col": 2, "cells": [[1, 1], [2, 2], [1, 2], [2, 1]]},
            {"row": 2, "col": 3, "cells": [[1, 1], [1, 2], [1, 3], [2, 1], [2, 2], [2, 3]]},
            {"row": 3, "col": 2, "cells": [[1, 1], [2, 1], [3, 1], [1, 2], [2, 2], [3, 2]]},
            {"row": 4, "col": 3, "cells": _rand_cells_perm(4, 3, 9804)},
            {"row": 5, "col": 5, "cells": _rand_cells_perm(5, 5, 9805)},
            {"row": 6, "col": 4, "cells": _rand_cells_perm(6, 4, 9806)},
            {"row": 8, "col": 8, "cells": _rand_cells_perm(8, 8, 9807)},
            {"row": 15, "col": 12, "cells": _rand_cells_perm(15, 12, 9808)},
            {"row": 35, "col": 35, "cells": _rand_cells_perm(35, 35, 9809)},
        ],
    },
    # -----------------------------------------------------------------------
    # 99. Largest Square Submatrix With All Elements At Least K
    # -----------------------------------------------------------------------
    {
        "slug": "99-largest-square-submatrix-all-gte-k",
        "title": "Largest Square Submatrix With All Elements At Least K",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and an integer `k`. "
            "Return the maximum side length of a contiguous square submatrix of `grid` such that every element inside "
            "the square is greater than or equal to `k`. If no cell is at least `k`, return `0`."
        ),
        "cons": [
            "1 <= grid.length <= 300",
            "1 <= grid[i].length <= 300",
            "-10^9 <= grid[i][j], k <= 10^9",
        ],
        "hints": [
            "Precompute a 2D prefix sum `pref` counting how many cells in `(0..r-1, 0..c-1)` are strictly less than `k`.",
            "Binary search the square side length `s` in `[0, min(m, n)]`: a valid `s x s` square exists iff some `s x s` window has `0` elements `< k`.",
        ],
        "explanations": [
            "The 2x2 submatrix [[5, 6], [7, 8]] has all elements >= 4, while the 3x3 grid contains 3 and 2 (< 4), so the answer is 2.",
            "No element in the grid is >= 5, so return 0.",
            "All 9 elements equal 5 >= 5, forming a valid 3x3 square.",
        ],
        "time": "O(m * n * log(min(m, n)))",
        "space": "O(m * n)",
        "method": "largestSquareAtLeastK",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for r in range(m):
            row_g = grid[r]
            row_p = pref[r + 1]
            prev_p = pref[r]
            run = 0
            for c in range(n):
                if row_g[c] < k:
                    run += 1
                row_p[c + 1] = prev_p[c + 1] + run

        def exists(side: int) -> bool:
            if side == 0:
                return True
            for r in range(side, m + 1):
                for c in range(side, n + 1):
                    if pref[r][c] - pref[r - side][c] - pref[r][c - side] + pref[r - side][c - side] == 0:
                        return True
            return False

        lo, hi = 0, min(m, n)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if exists(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] pref = new int[m + 1][n + 1];
        for (int r = 0; r < m; r++) {
            int run = 0;
            for (int c = 0; c < n; c++) {
                if (grid[r][c] < k) {
                    run++;
                }
                pref[r + 1][c + 1] = pref[r][c + 1] + run;
            }
        }
        int lo = 0, hi = Math.min(m, n);
        while (lo < hi) {
            int mid = (lo + hi + 1) >>> 1;
            boolean ok = false;
            for (int r = mid; r <= m && !ok; r++) {
                for (int c = mid; c <= n; c++) {
                    int bad = pref[r][c] - pref[r - mid][c] - pref[r][c - mid] + pref[r - mid][c - mid];
                    if (bad == 0) {
                        ok = true;
                        break;
                    }
                }
            }
            if (ok) {
                lo = mid;
            } else {
                hi = mid - 1;
            }
        }
        return lo;""",
        "brute": """        m, n = len(grid), len(grid[0])
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        best = 0
        for r in range(1, m + 1):
            for c in range(1, n + 1):
                if grid[r - 1][c - 1] >= k:
                    val = 1 + min(dp[r - 1][c], dp[r][c - 1], dp[r - 1][c - 1])
                    dp[r][c] = val
                    if val > best:
                        best = val
        return best""",
        "visible": [
            {"grid": [[3, 5, 6], [4, 7, 8], [2, 9, 5]], "k": 4},
            {"grid": [[1, 2], [3, 4]], "k": 5},
            {"grid": [[5, 5, 5], [5, 5, 5], [5, 5, 5]], "k": 5},
        ],
        "hidden": [
            {"grid": [[0]], "k": 0},
            {"grid": [[0]], "k": 1},
            {"grid": [[-5, -2, -1, -3]], "k": -2},
            {"grid": [[-1], [-4], [-2], [-1]], "k": -2},
            {"grid": [[10, 10, 10, 10], [10, 0, 10, 10], [10, 10, 10, 10], [10, 10, 10, 10]], "k": 10},
            {"grid": [[-1000000000, -1000000000], [-1000000000, -1000000000]], "k": -1000000000},
            {"grid": [[1, 2, 3, 4], [2, 5, 6, 7], [3, 6, 8, 9], [4, 7, 9, 10]], "k": 5},
            {"grid": [[9, 9, 9, 1, 9], [9, 9, 9, 9, 9], [9, 9, 9, 9, 9], [1, 9, 9, 9, 9]], "k": 9},
            {"grid": _rand_grid(50, 50, 0, 10, 9909), "k": 2},
        ],
    },
    # -----------------------------------------------------------------------
    # 100. Minimum Largest Cell on Left-to-Right Grid Path
    # -----------------------------------------------------------------------
    {
        "slug": "100-minimum-largest-cell-left-to-right-path",
        "title": "Minimum Largest Cell on Left-to-Right Grid Path",
        "difficulty": "Medium",
        "subtopic": "Matrix Binary Search",
        "companies": ["Google", "Amazon", "Uber", "Meta"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` of non-negative integers. "
            "You want to travel from ANY cell in the leftmost column (column `0`) to ANY cell in the rightmost column (column `n - 1`) "
            "by moving 4-directionally (up, down, left, right). "
            "Find the minimum threshold `T` such that there exists a valid path from column `0` to column `n - 1` "
            "visiting only cells `(r, c)` with `grid[r][c] <= T`."
        ),
        "cons": [
            "1 <= grid.length <= 200",
            "1 <= grid[i].length <= 200",
            "0 <= grid[r][c] <= 10^9",
        ],
        "hints": [
            "Whether a left-to-right path exists using only cells `<= T` is monotonic in `T`, so binary search `T` in `[max(min(col 0), min(col n-1)), max(grid)]`.",
            "To check a candidate `T`, run a multi-source BFS initialized with every cell `(r, 0)` having `grid[r][0] <= T`, and return `true` as soon as any cell in column `n - 1` is reached.",
        ],
        "explanations": [
            "The path (1, 0)=1 -> (1, 1)=3 -> (1, 2)=2 crosses from column 0 to column 2 with maximum cell value 3.",
            "Walking straight across row 2 (2 -> 2 -> 2) crosses with maximum value 2.",
            "With only 1 column, starting at (1, 0)=3 already reaches the rightmost column with threshold 3.",
        ],
        "time": "O(m * n * log(maxVal))",
        "space": "O(m * n)",
        "method": "minLargestCellLeftToRight",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        min_left = min(grid[r][0] for r in range(m))
        min_right = min(grid[r][n - 1] for r in range(m))
        lo = max(min_left, min_right)
        hi = max(max(row) for row in grid)

        def can_cross(thresh: int) -> bool:
            if n == 1:
                return min_left <= thresh
            vis = [[False] * n for _ in range(m)]
            q = deque()
            for r in range(m):
                if grid[r][0] <= thresh:
                    vis[r][0] = True
                    q.append((r, 0))
            while q:
                r, c = q.popleft()
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if 0 <= nr < m and 0 <= nc < n and not vis[nr][nc] and grid[nr][nc] <= thresh:
                        if nc == n - 1:
                            return True
                        vis[nr][nc] = True
                        q.append((nr, nc))
            return False

        while lo < hi:
            mid = (lo + hi) // 2
            if can_cross(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int m = grid.length, n = grid[0].length;
        int minLeft = grid[0][0], minRight = grid[0][n - 1];
        int hi = grid[0][0];
        for (int r = 0; r < m; r++) {
            if (grid[r][0] < minLeft) minLeft = grid[r][0];
            if (grid[r][n - 1] < minRight) minRight = grid[r][n - 1];
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > hi) hi = grid[r][c];
            }
        }
        int lo = Math.max(minLeft, minRight);
        if (n == 1) {
            return lo;
        }
        int[] dr = {-1, 1, 0, 0};
        int[] dc = {0, 0, -1, 1};
        int[] qr = new int[m * n];
        int[] qc = new int[m * n];
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            boolean[][] vis = new boolean[m][n];
            int head = 0, tail = 0;
            for (int r = 0; r < m; r++) {
                if (grid[r][0] <= mid) {
                    vis[r][0] = true;
                    qr[tail] = r;
                    qc[tail++] = 0;
                }
            }
            boolean ok = false;
            while (head < tail && !ok) {
                int r = qr[head];
                int c = qc[head++];
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d];
                    int nc = c + dc[d];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && !vis[nr][nc] && grid[nr][nc] <= mid) {
                        if (nc == n - 1) {
                            ok = true;
                            break;
                        }
                        vis[nr][nc] = true;
                        qr[tail] = nr;
                        qc[tail++] = nc;
                    }
                }
            }
            if (ok) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "brute": """        m, n = len(grid), len(grid[0])
        dist = [[10**18] * n for _ in range(m)]
        pq = []
        for r in range(m):
            dist[r][0] = grid[r][0]
            heapq.heappush(pq, (grid[r][0], r, 0))
        while pq:
            d, r, c = heapq.heappop(pq)
            if c == n - 1:
                return d
            if d > dist[r][c]:
                continue
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < m and 0 <= nc < n:
                    nd = d if d >= grid[nr][nc] else grid[nr][nc]
                    if nd < dist[nr][nc]:
                        dist[nr][nc] = nd
                        heapq.heappush(pq, (nd, nr, nc))
        return min(dist[r][n - 1] for r in range(m))""",
        "visible": [
            {"grid": [[5, 2, 4], [1, 3, 2], [6, 7, 1]]},
            {"grid": [[9, 1, 1], [9, 9, 1], [2, 2, 2]]},
            {"grid": [[8], [3], [5]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[4, 9, 2, 7, 1]]},
            {"grid": [[1000000000, 0], [0, 1000000000]]},
            {"grid": [[1, 9, 1, 1, 1], [1, 9, 1, 9, 1], [1, 1, 1, 9, 1]]},
            {"grid": [[5, 5, 5], [5, 5, 5], [5, 5, 5]]},
            {"grid": [[9, 9, 1, 1], [1, 1, 9, 1], [9, 1, 1, 9], [9, 9, 1, 1]]},
            {"grid": [[10, 1, 10, 1], [10, 1, 1, 1], [1, 1, 10, 10], [10, 10, 10, 10]]},
            {"grid": [[0, 10, 0, 10, 0], [0, 0, 0, 10, 0], [10, 10, 0, 0, 0]]},
            {"grid": _rand_grid(45, 45, 0, 1000000000, 10009)},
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
        helpers = ("\n\n" + p["java_helpers"]) if "java_helpers" in p else ""
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }"
            + helpers
            + "\n}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} binary-search problems (73-100) cleanly.")


if __name__ == "__main__":
    main()
