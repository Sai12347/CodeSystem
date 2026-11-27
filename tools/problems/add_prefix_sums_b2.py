#!/usr/bin/env python3
"""Generate prefix-sums problems 44-72 (Batch 2) for AlgoPlay."""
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
        "double": "float",
        "boolean": "bool",
        "char": "str",
        "String": "str",
    }[t]


def _rand_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_grid(seed: int, m: int, n: int, lo: int, hi: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(lo, hi) for _ in range(n)] for _ in range(m)]


def _rand_2d_queries(seed: int, m: int, n: int, q: int) -> list[list[int]]:
    rng = random.Random(seed)
    out: list[list[int]] = []
    for _ in range(q):
        r1 = rng.randint(0, m - 1)
        r2 = rng.randint(r1, m - 1)
        c1 = rng.randint(0, n - 1)
        c2 = rng.randint(c1, n - 1)
        out.append([r1, c1, r2, c2])
    return out


def _rand_2d_updates(seed: int, m: int, n: int, q: int, lo: int, hi: int) -> list[list[int]]:
    rng = random.Random(seed)
    out: list[list[int]] = []
    for _ in range(q):
        r1 = rng.randint(0, m - 1)
        r2 = rng.randint(r1, m - 1)
        c1 = rng.randint(0, n - 1)
        c2 = rng.randint(c1, n - 1)
        d = rng.randint(lo, hi)
        out.append([r1, c1, r2, c2, d])
    return out


def _rand_mines(seed: int, n: int, count: int) -> list[list[int]]:
    rng = random.Random(seed)
    seen: set[tuple[int, int]] = set()
    res: list[list[int]] = []
    while len(res) < count:
        r = rng.randint(0, n - 1)
        c = rng.randint(0, n - 1)
        if (r, c) not in seen:
            seen.add((r, c))
            res.append([r, c])
    return res


def _rand_range_updates(seed: int, length: int, q: int, lo: int, hi: int) -> list[list[int]]:
    rng = random.Random(seed)
    out: list[list[int]] = []
    for _ in range(q):
        l = rng.randint(0, length - 1)
        r = rng.randint(l, length - 1)
        v = rng.randint(lo, hi)
        out.append([l, r, v])
    return out


def _rand_intervals(seed: int, q: int, lo: int, hi: int, half_open: bool = False) -> list[list[int]]:
    rng = random.Random(seed)
    out: list[list[int]] = []
    for _ in range(q):
        a = rng.randint(lo, hi - (1 if half_open else 0))
        b = rng.randint(a + (1 if half_open else 0), hi)
        out.append([a, b])
    return out


def _rand_shifts(seed: int, n: int, q: int) -> list[list[int]]:
    rng = random.Random(seed)
    out: list[list[int]] = []
    for _ in range(q):
        l = rng.randint(0, n - 1)
        r = rng.randint(l, n - 1)
        d = rng.randint(0, 1)
        out.append([l, r, d])
    return out


def _rand_str(seed: int, n: int) -> str:
    rng = random.Random(seed)
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return "".join(rng.choice(alphabet) for _ in range(n))


def _rand_lights(seed: int, q: int, pos_lo: int, pos_hi: int, rng_max: int) -> list[list[int]]:
    rng = random.Random(seed)
    return [[rng.randint(pos_lo, pos_hi), rng.randint(0, rng_max)] for _ in range(q)]


def _rand_bin(seed: int, n: int, p1: float = 0.5) -> list[int]:
    rng = random.Random(seed)
    return [1 if rng.random() < p1 else 0 for _ in range(n)]


def _make_flippable_bin(seed: int, n: int, k: int, flips: int) -> list[int]:
    rng = random.Random(seed)
    arr = [1] * n
    for _ in range(flips):
        i = rng.randint(0, n - k)
        for j in range(i, i + k):
            arr[j] ^= 1
    return arr


TASKS = [
    # ==================================================================
    # 44-58: 2D Submatrix Sum
    # ==================================================================
    {
        "slug": "44-maximum-k-by-k-submatrix-sum",
        "title": "Maximum Sum of a K by K Submatrix",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and a positive integer `k` (`1 <= k <= min(m, n)`).\n\n"
            "Return the **maximum** possible sum of elements inside any contiguous `k x k` square submatrix of `grid`."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "1 <= k <= min(m, n)",
            "-10^5 <= grid[i][j] <= 10^5",
        ],
        "hints": [
            "Precompute a 2D prefix sum matrix `pref` of size `(m + 1) x (n + 1)` where `pref[i][j]` is the sum of `grid[0..i-1][0..j-1]`.",
            "Using inclusion-exclusion, the sum of the `k x k` submatrix ending at `(i - 1, j - 1)` is `pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]` in `O(1)` time.",
        ],
        "explanations": [
            "The bottom-right 2x2 submatrix [[5, 6], [8, 9]] has sum 5 + 6 + 8 + 9 = 28, which is the maximum.",
            "The two 2x2 submatrices have sums -12 and -16, so the maximum is -12.",
            "With k = 1, the answer is simply the largest single cell in the grid, which is 8.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxKByKSubmatrixSum",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "long",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        best = None
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                cur = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]
                if best is None or cur > best:
                    best = cur
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long best = Long.MIN_VALUE;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long cur = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (cur > best) {
                    best = cur;
                }
            }
        }
        return best;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[-1, -2, -3], [-4, -5, -6]], "k": 2},
            {"grid": [[5, -1, 4], [2, 3, -2], [-6, 8, 1]], "k": 1},
        ],
        "hidden": [
            {"grid": [[42]], "k": 1},
            {"grid": [[-100000]], "k": 1},
            {"grid": [[100000, 100000], [100000, 100000]], "k": 2},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]], "k": 2},
            {"grid": [[1, -1, 1, -1], [-1, 1, -1, 1], [1, -1, 1, -1]], "k": 3},
            {"grid": [[-10, 5, -10, 5], [5, -10, 5, -10], [-10, 5, -10, 5]], "k": 2},
            {"grid": [[100000] * 10 for _ in range(10)], "k": 10},
            {"grid": _rand_grid(4401, 40, 40, -1000, 1000), "k": 7},
            {"grid": _rand_grid(4402, 55, 60, -100000, 100000), "k": 15},
        ],
    },
    {
        "slug": "45-minimum-k-by-k-submatrix-sum",
        "title": "Minimum Sum of a K by K Submatrix",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Amazon", "Adobe", "Bloomberg"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and a positive integer `k` (`1 <= k <= min(m, n)`).\n\n"
            "Return the **minimum** possible sum of elements inside any contiguous `k x k` square submatrix of `grid`."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "1 <= k <= min(m, n)",
            "-10^5 <= grid[i][j] <= 10^5",
        ],
        "hints": [
            "Build a 2D prefix sum table `pref` of dimensions `(m + 1) x (n + 1)`.",
            "Evaluate every `k x k` window in `O(1)` time via `pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]` and track the global minimum.",
        ],
        "explanations": [
            "The top-left 2x2 submatrix [[1, 2], [4, 5]] has sum 12, which is the smallest among all 2x2 submatrices.",
            "The top-right [[-4, 2], [5, -6]] and bottom-right [[5, -6], [-3, 1]] submatrices both have the minimum sum of -3.",
            "With k = 2 on a 2x2 grid, the only 2x2 submatrix is the entire grid with sum 4 - 2 + 1 + 3 = 6.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "minKByKSubmatrixSum",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "long",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        best = None
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                cur = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k]
                if best is None or cur < best:
                    best = cur
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long best = Long.MAX_VALUE;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long cur = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (cur < best) {
                    best = cur;
                }
            }
        }
        return best;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[3, -4, 2], [-1, 5, -6], [2, -3, 1]], "k": 2},
            {"grid": [[4, -2], [1, 3]], "k": 2},
        ],
        "hidden": [
            {"grid": [[7]], "k": 1},
            {"grid": [[10, -5, 3], [2, -9, 1]], "k": 1},
            {"grid": [[-100000] * 10 for _ in range(10)], "k": 10},
            {"grid": [[0, 0, 0], [0, 0, 0]], "k": 2},
            {"grid": [[9, 8, 7], [6, 5, 4], [3, 2, 1]], "k": 2},
            {"grid": [[1, 100, 1], [100, -50, 100], [1, 100, 1]], "k": 2},
            {"grid": [[-5, -5, -5, -5]], "k": 1},
            {"grid": _rand_grid(4501, 40, 45, -1000, 1000), "k": 6},
            {"grid": _rand_grid(4502, 55, 55, -100000, 100000), "k": 12},
        ],
    },
    {
        "slug": "46-batch-2d-submatrix-sum-queries",
        "title": "Batch 2D Submatrix Sum Queries",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and a 2D array `queries` where each query is `[r1, c1, r2, c2]` "
            "(0-indexed, inclusive) specifying the top-left corner `(r1, c1)` and bottom-right corner `(r2, c2)` of a submatrix.\n\n"
            "Return an array `ans` of 64-bit integers (`long[]`) where `ans[i]` is the sum of all elements in `grid` within the `i`-th query submatrix."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "-10^6 <= grid[i][j] <= 10^6",
            "1 <= queries.length <= 10^5",
            "0 <= r1 <= r2 < m and 0 <= c1 <= c2 < n",
        ],
        "hints": [
            "Precompute a 2D prefix sum array `pref` of size `(m + 1) x (n + 1)` using 64-bit integers.",
            "Answer each query `[r1, c1, r2, c2]` in `O(1)` time as `pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]`.",
        ],
        "explanations": [
            "Query [0,0,1,1] sums 1+2+4+5 = 12; [1,1,2,2] sums 5+6+8+9 = 28; [0,0,2,2] sums all nine cells to 45.",
            "Row 0 sums to -5+2-1 = -4, row 1 sums to 3-4+6 = 5, and column 1 sums to 2+(-4) = -2.",
            "The single cell [0,0,0,0] has sum 10.",
        ],
        "time": "O(m * n + q)",
        "space": "O(m * n)",
        "method": "submatrixSumQueries",
        "params": [("grid", "int[][]"), ("queries", "int[][]")],
        "ret": "long[]",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        res = []
        for r1, c1, r2, c2 in queries:
            res.append(pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1])
        return res""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long[] res = new long[queries.length];
        for (int i = 0; i < queries.length; i++) {
            int r1 = queries[i][0], c1 = queries[i][1];
            int r2 = queries[i][2], c2 = queries[i][3];
            res[i] = pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
        }
        return res;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "queries": [[0, 0, 1, 1], [1, 1, 2, 2], [0, 0, 2, 2]]},
            {"grid": [[-5, 2, -1], [3, -4, 6]], "queries": [[0, 0, 0, 2], [1, 0, 1, 2], [0, 1, 1, 1]]},
            {"grid": [[10]], "queries": [[0, 0, 0, 0]]},
        ],
        "hidden": [
            {"grid": [[1000000] * 50 for _ in range(50)], "queries": [[0, 0, 49, 49], [10, 10, 39, 39], [0, 0, 0, 0]]},
            {"grid": [[-1000000] * 10 for _ in range(10)], "queries": [[0, 0, 9, 9], [2, 3, 7, 8]]},
            {"grid": [[1, 2, 3, 4, 5]], "queries": [[0, 0, 0, 4], [0, 1, 0, 3], [0, 2, 0, 2]]},
            {"grid": [[1], [2], [3], [4], [5]], "queries": [[0, 0, 4, 0], [1, 0, 3, 0], [4, 0, 4, 0]]},
            {"grid": [[0, 0], [0, 0]], "queries": [[0, 0, 1, 1], [0, 1, 1, 1], [1, 0, 1, 0]]},
            {"grid": [[1, -1, 1], [-1, 1, -1], [1, -1, 1]], "queries": [[0, 0, 2, 2], [0, 0, 1, 1], [0, 1, 2, 2]]},
            {"grid": [[5, -3, 8, -2], [1, 4, -7, 6]], "queries": [[0, 0, 1, 3], [0, 2, 1, 2], [1, 1, 1, 3]]},
            {"grid": _rand_grid(4601, 40, 40, -1000, 1000), "queries": _rand_2d_queries(4602, 40, 40, 800)},
            {"grid": _rand_grid(4603, 50, 50, -1000000, 1000000), "queries": _rand_2d_queries(4604, 50, 50, 1200)},
        ],
    },
    {
        "slug": "47-maximum-submatrix-sum-fixed-dimensions",
        "title": "Maximum Sum Submatrix of Fixed Dimensions R by C",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Microsoft", "Amazon", "Salesforce"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and two positive integers `r` and `c` satisfying `1 <= r <= m` and `1 <= c <= n`.\n\n"
            "Return the **maximum** possible sum of any contiguous rectangular submatrix of `grid` having exactly `r` rows and `c` columns."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "1 <= r <= m",
            "1 <= c <= n",
            "-10^5 <= grid[i][j] <= 10^5",
        ],
        "hints": [
            "Precompute the 2D prefix sum table `pref` of size `(m + 1) x (n + 1)`.",
            "For every valid bottom-right corner `(i, j)` with `r <= i <= m` and `c <= j <= n`, compute the `r x c` sum in `O(1)` time.",
        ],
        "explanations": [
            "The 2x3 submatrix at rows 0..1, cols 1..3 ([[2, -1, 4], [3, 5, -1]]) and rows 1..2, cols 1..3 both have the maximum sum of 12.",
            "Among all 1x2 submatrices, [-1, -2] achieves the highest sum of -3.",
            "The 2x1 vertical submatrix [[4], [8]] in column 1 has the maximum sum of 12.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxFixedSubmatrixSum",
        "params": [("grid", "int[][]"), ("r", "int"), ("c", "int")],
        "ret": "long",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        best = None
        for i in range(r, m + 1):
            for j in range(c, n + 1):
                cur = pref[i][j] - pref[i - r][j] - pref[i][j - c] + pref[i - r][j - c]
                if best is None or cur > best:
                    best = cur
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long best = Long.MIN_VALUE;
        for (int i = r; i <= m; i++) {
            for (int j = c; j <= n; j++) {
                long cur = pref[i][j] - pref[i - r][j] - pref[i][j - c] + pref[i - r][j - c];
                if (cur > best) {
                    best = cur;
                }
            }
        }
        return best;""",
        "visible": [
            {"grid": [[1, 2, -1, 4], [-2, 3, 5, -1], [0, -3, 2, 6]], "r": 2, "c": 3},
            {"grid": [[-3, -1, -2], [-4, -5, -6]], "r": 1, "c": 2},
            {"grid": [[2, 4], [6, 8], [1, 3]], "r": 2, "c": 1},
        ],
        "hidden": [
            {"grid": [[-99]], "r": 1, "c": 1},
            {"grid": [[1, 2, 3, 4], [5, 6, 7, 8]], "r": 2, "c": 4},
            {"grid": [[1, -2, 3, -4, 5]], "r": 1, "c": 3},
            {"grid": [[5], [-10], [8], [7], [-2]], "r": 2, "c": 1},
            {"grid": [[100000] * 12 for _ in range(8)], "r": 5, "c": 9},
            {"grid": [[-100000] * 5 for _ in range(5)], "r": 3, "c": 4},
            {"grid": [[0, 0, 0], [0, 0, 0]], "r": 2, "c": 2},
            {"grid": _rand_grid(4701, 40, 50, -500, 500), "r": 5, "c": 11},
            {"grid": _rand_grid(4702, 50, 60, -100000, 100000), "r": 12, "c": 7},
        ],
    },
    {
        "slug": "48-count-submatrices-with-sum-at-most-k",
        "title": "Count All Submatrices With Sum At Most K",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "You are given an `m x n` matrix `grid` of **non-negative** integers and a non-negative integer `k`.\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose element sum is **at most** `k`."
        ),
        "cons": [
            "1 <= m, n <= 35",
            "0 <= grid[i][j] <= 10^4",
            "0 <= k <= 10^7",
        ],
        "hints": [
            "Fix a pair of top and bottom rows `(r1, r2)` and compress the rows between them into a 1D array of column sums `col[c]`.",
            "Because every entry is non-negative, the 1D column sums are non-negative, so a sliding window counts all valid column ranges `[left..right]` with sum `<= k` in `O(n)` time per row pair.",
        ],
        "explanations": [
            "The 6 submatrices with sum <= 5 are the four 1x1 cells (sums 1, 2, 3, 4), the 1x2 submatrix [1, 2] (sum 3), and the 2x1 submatrix [[1], [3]] (sum 4).",
            "Every non-empty submatrix of an all-zero 2x2 grid has sum 0 <= 0, giving 3 * 3 = 9 submatrices.",
            "The smallest cell in the grid is 5 > 4, so no submatrix has sum at most 4.",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "countSubmatricesAtMostK",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                left = 0
                cur = 0
                for right in range(n):
                    cur += col[right]
                    while cur > k:
                        cur -= col[left]
                        left += 1
                    total += right - left + 1
        return total""",
        "java": """        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            long[] col = new long[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                int left = 0;
                long cur = 0;
                for (int right = 0; right < n; right++) {
                    cur += col[right];
                    while (cur > k) {
                        cur -= col[left++];
                    }
                    total += right - left + 1;
                }
            }
        }
        return total;""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        if pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1] <= k:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, 2], [3, 4]], "k": 5},
            {"grid": [[0, 0], [0, 0]], "k": 0},
            {"grid": [[5, 6], [7, 8]], "k": 4},
        ],
        "hidden": [
            {"grid": [[0]], "k": 0},
            {"grid": [[3]], "k": 3},
            {"grid": [[3]], "k": 2},
            {"grid": [[1, 0, 2, 0, 1]], "k": 2},
            {"grid": [[1], [0], [2], [0], [1]], "k": 2},
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 1]], "k": 4},
            {"grid": [[0, 5, 0], [5, 0, 5], [0, 5, 0]], "k": 5},
            {"grid": _rand_grid(4801, 20, 25, 0, 50), "k": 200},
            {"grid": _rand_grid(4802, 35, 35, 0, 100), "k": 1500},
        ],
    },
    {
        "slug": "49-count-zero-sum-submatrices",
        "title": "Count Submatrices With Zero Sum",
        "difficulty": "Hard",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Amazon", "Goldman Sachs"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` (entries may be positive, negative, or zero).\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose elements sum to `0`."
        ),
        "cons": [
            "1 <= m, n <= 40",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Fix every pair of top and bottom rows `(r1, r2)` and maintain the compressed 1D column sums `col[c]` for `c = 0..n-1`.",
            "For each fixed row pair, count 1D subarrays of `col` with sum `0` in `O(n)` time using a prefix-sum frequency hash map initialized with `{0: 1}`.",
        ],
        "explanations": [
            "The 5 zero-sum submatrices are both 1x2 rows ([1, -1] and [-1, 1]), both 2x1 columns, and the full 2x2 grid.",
            "All 9 non-empty submatrices of the 2x2 zero matrix have sum 0.",
            "All entries are positive, so no submatrix can sum to 0.",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "countZeroSumSubmatrices",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                freq = {0: 1}
                pref = 0
                for v in col:
                    pref += v
                    cnt = freq.get(pref, 0)
                    total += cnt
                    freq[pref] = cnt + 1
        return total""",
        "java": """        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            int[] col = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                Map<Integer, Integer> freq = new HashMap<>();
                freq.put(0, 1);
                int pref = 0;
                for (int v : col) {
                    pref += v;
                    int cnt = freq.getOrDefault(pref, 0);
                    total += cnt;
                    freq.put(pref, cnt + 1);
                }
            }
        }
        return total;""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        if pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1] == 0:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, -1], [-1, 1]]},
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[1, 2], [3, 4]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[-5]]},
            {"grid": [[1, -1, 1, -1, 0]]},
            {"grid": [[2], [-2], [2], [-2]]},
            {"grid": [[1, 0, -1], [0, 0, 0], [-1, 0, 1]]},
            {"grid": [[3, -3, 2, -2], [-3, 3, -2, 2], [1, -1, -1, 1]]},
            {"grid": [[0] * 10 for _ in range(10)]},
            {"grid": _rand_grid(4901, 25, 25, -3, 3)},
            {"grid": _rand_grid(4902, 40, 40, -5, 5)},
        ],
    },
    {
        "slug": "50-maximum-sum-submatrix-in-grid",
        "title": "Maximum Sum Rectangle in 2D Grid",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` whose elements may be positive, negative, or zero.\n\n"
            "Return the **maximum** possible sum of any non-empty contiguous rectangular submatrix of `grid`."
        ),
        "cons": [
            "1 <= m, n <= 40",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Fix top and bottom row indices `(r1, r2)` and accumulate column sums `col[c]` across rows `r1..r2`.",
            "Run Kadane's 1D maximum subarray sum algorithm on `col` for each row pair to get an `O(m^2 * n)` solution.",
        ],
        "explanations": [
            "The 3x3 submatrix spanning rows 1..3 and columns 1..3 ([[-3, 4, 2], [8, 10, 1], [-1, 1, 7]]) achieves the maximum sum of 29.",
            "All values are negative, so the best non-empty rectangle is the single cell [-2].",
            "Taking the entire 2x3 grid yields 4 - 1 + 2 - 2 + 3 + 1 = 7, which is maximal.",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "maxSumRectangle",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        best = grid[0][0]
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                cur = 0
                for c in range(n):
                    col[c] += row[c]
                    v = col[c]
                    if c == 0 or cur < 0:
                        cur = v
                    else:
                        cur += v
                    if cur > best:
                        best = cur
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        int best = grid[0][0];
        for (int r1 = 0; r1 < m; r1++) {
            int[] col = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                int cur = 0;
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                    int v = col[c];
                    cur = (c == 0 || cur < 0) ? v : cur + v;
                    if (cur > best) {
                        best = cur;
                    }
                }
            }
        }
        return best;""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        best = grid[0][0]
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        s = pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]
                        if s > best:
                            best = s
        return best""",
        "visible": [
            {"grid": [[1, 2, -1, -4, -20], [-8, -3, 4, 2, 1], [3, 8, 10, 1, 3], [-4, -1, 1, 7, -6]]},
            {"grid": [[-5, -2], [-3, -4]]},
            {"grid": [[4, -1, 2], [-2, 3, 1]]},
        ],
        "hidden": [
            {"grid": [[-10000]]},
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[-2, 1, -3, 4, -1, 2, 1, -5, 4]]},
            {"grid": [[-1], [5], [-2], [4], [-10]]},
            {"grid": [[10, -20, 10], [-20, 50, -20], [10, -20, 10]]},
            {"grid": [[-1, -1, -1], [-1, 0, -1], [-1, -1, -1]]},
            {"grid": [[10000] * 10 for _ in range(10)]},
            {"grid": _rand_grid(5001, 25, 30, -200, 180)},
            {"grid": _rand_grid(5002, 40, 40, -1000, 950)},
        ],
    },
    {
        "slug": "51-count-submatrices-with-sum-divisible-by-k",
        "title": "Count Submatrices With Sum Divisible by K",
        "difficulty": "Hard",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` (which may contain negative integers) and a positive integer `k`.\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose element sum is divisible by `k` "
            "(that is, `sum % k == 0`)."
        ),
        "cons": [
            "1 <= m, n <= 35",
            "-10^4 <= grid[i][j] <= 10^4",
            "1 <= k <= 10^4",
        ],
        "hints": [
            "Compress every row range `[r1..r2]` into a 1D array of column sums `col`.",
            "Two prefix sums produce a subarray divisible by `k` iff they have the same non-negative remainder modulo `k` (`((pref % k) + k) % k` in languages where `%` can be negative).",
        ],
        "explanations": [
            "The 3 submatrices divisible by 3 are [3] (sum 3), [1, 2] (sum 3), and [[2], [4]] (sum 6).",
            "Every cell is even, so all 9 non-empty submatrices have sums divisible by 2.",
            "The 2 submatrices divisible by 3 are [-3] (sum -3) and [-1, -2] (sum -3).",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "countSubmatricesDivisibleByK",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                for c in range(n):
                    col[c] += row[c]
                freq = {0: 1}
                rem = 0
                for v in col:
                    rem = (rem + v) % k
                    cnt = freq.get(rem, 0)
                    total += cnt
                    freq[rem] = cnt + 1
        return total""",
        "java": """        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            int[] col = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                Map<Integer, Integer> freq = new HashMap<>();
                freq.put(0, 1);
                int rem = 0;
                for (int v : col) {
                    rem = ((rem + v) % k + k) % k;
                    int cnt = freq.getOrDefault(rem, 0);
                    total += cnt;
                    freq.put(rem, cnt + 1);
                }
            }
        }
        return total;""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        if (pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]) % k == 0:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, 2], [3, 4]], "k": 3},
            {"grid": [[-2, 2], [4, -4]], "k": 2},
            {"grid": [[-1, -2], [-3, 1]], "k": 3},
        ],
        "hidden": [
            {"grid": [[0]], "k": 5},
            {"grid": [[-7]], "k": 7},
            {"grid": [[5, -3, 2], [-1, 4, -6]], "k": 1},
            {"grid": [[-5, -5, -5], [-5, -5, -5]], "k": 10},
            {"grid": [[1, 1, 1], [1, 1, 1]], "k": 7},
            {"grid": [[-10000, 10000], [9999, -9999]], "k": 10000},
            {"grid": [[2, -3, 1, 4, -2]], "k": 4},
            {"grid": _rand_grid(5101, 20, 25, -500, 500), "k": 7},
            {"grid": _rand_grid(5102, 35, 35, -10000, 10000), "k": 97},
        ],
    },
    {
        "slug": "52-count-submatrices-with-sum-in-range",
        "title": "Count Submatrices With Sum in Given Range",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given an `m x n` matrix `grid` of **non-negative** integers and two integers `low` and `high` "
            "satisfying `0 <= low <= high`.\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose sum lies in the inclusive range `[low, high]`."
        ),
        "cons": [
            "1 <= m, n <= 35",
            "0 <= grid[i][j] <= 10^4",
            "0 <= low <= high <= 10^7",
        ],
        "hints": [
            "Decompose the range count as `count(low <= sum <= high) = atMost(high) - atMost(low - 1)`.",
            "Implement `atMost(limit)` by compressing each row pair `(r1, r2)` into non-negative column sums and applying a two-pointer sliding window in `O(n)`.",
        ],
        "explanations": [
            "The 5 submatrices with sum in [3, 6] are [3] (3), [4] (4), [1, 2] (3), [[1], [3]] (4), and [[2], [4]] (6).",
            "Every non-empty submatrix of the 2x2 zero grid has sum 0, which lies in [0, 0], giving 9 submatrices.",
            "The maximum possible submatrix sum is 4, which is below low = 5, so return 0.",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "countSubmatricesInRange",
        "params": [("grid", "int[][]"), ("low", "int"), ("high", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])

        def at_most(limit: int) -> int:
            if limit < 0:
                return 0
            total = 0
            for r1 in range(m):
                col = [0] * n
                for r2 in range(r1, m):
                    row = grid[r2]
                    for c in range(n):
                        col[c] += row[c]
                    left = 0
                    cur = 0
                    for right in range(n):
                        cur += col[right]
                        while cur > limit:
                            cur -= col[left]
                            left += 1
                        total += right - left + 1
            return total

        return at_most(high) - at_most(low - 1)""",
        "java": """        return atMost(grid, high) - atMost(grid, low - 1);""",
        "java_helpers": """
    private int atMost(int[][] grid, int limit) {
        if (limit < 0) {
            return 0;
        }
        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            long[] col = new long[n];
            for (int r2 = r1; r2 < m; r2++) {
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                }
                int left = 0;
                long cur = 0;
                for (int right = 0; right < n; right++) {
                    cur += col[right];
                    while (cur > limit) {
                        cur -= col[left++];
                    }
                    total += right - left + 1;
                }
            }
        }
        return total;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        s = pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]
                        if low <= s <= high:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, 2], [3, 4]], "low": 3, "high": 6},
            {"grid": [[0, 0], [0, 0]], "low": 0, "high": 0},
            {"grid": [[1, 1], [1, 1]], "low": 5, "high": 10},
        ],
        "hidden": [
            {"grid": [[7]], "low": 7, "high": 7},
            {"grid": [[7]], "low": 0, "high": 6},
            {"grid": [[0, 2, 0], [2, 0, 2]], "low": 2, "high": 4},
            {"grid": [[0, 1, 0, 1, 0]], "low": 1, "high": 1},
            {"grid": [[3, 0], [0, 3], [3, 0]], "low": 0, "high": 3},
            {"grid": [[10000, 10000], [10000, 10000]], "low": 20000, "high": 40000},
            {"grid": [[2, 1, 3], [0, 4, 1], [5, 0, 2]], "low": 4, "high": 8},
            {"grid": _rand_grid(5201, 20, 25, 0, 50), "low": 100, "high": 350},
            {"grid": _rand_grid(5202, 35, 35, 0, 100), "low": 500, "high": 2500},
        ],
    },
    {
        "slug": "53-largest-plus-sign-grid",
        "title": "Largest Plus Sign",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "You are given an integer `n` representing an `n x n` binary grid initially filled with `1`s, and a 2D array "
            "`mines` where `mines[i] = [x_i, y_i]` marks cell `(x_i, y_i)` as `0`.\n\n"
            "An axis-aligned **plus sign of order `k`** centered at `(r, c)` consists of cell `(r, c)` equal to `1` along "
            "with four arms of length `k - 1` extending up, down, left, and right that are also all `1`s. "
            "Return the order of the **largest** plus sign of `1`s in the grid. If there is no `1` in the grid, return `0`."
        ),
        "cons": [
            "1 <= n <= 500",
            "0 <= mines.length <= 5000",
            "0 <= x_i, y_i < n",
            "All pairs (x_i, y_i) are unique.",
        ],
        "hints": [
            "For each cell `(r, c)`, the maximum order of a plus sign centered there is the minimum of consecutive `1`s extending left, right, up, and down (including `(r, c)` itself).",
            "Compute consecutive-one prefix/suffix counts in four linear sweeps across rows and columns in `O(n^2)` total time.",
        ],
        "explanations": [
            "With only cell (4, 2) zeroed in a 5x5 grid, a plus sign of order 2 fits cleanly (for example centered at (1, 1)), whereas no center has all four arms of length 2.",
            "The single cell (0, 0) is a mine (0), so no plus sign exists and the answer is 0.",
            "In an all-ones 3x3 grid, the center (1, 1) supports arms of length 1 in all four directions, forming a plus sign of order 2.",
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "method": "orderOfLargestPlusSign",
        "params": [("n", "int"), ("mines", "int[][]")],
        "ret": "int",
        "py": """        banned = {(r, c) for r, c in mines}
        dp = [[n] * n for _ in range(n)]
        for r in range(n):
            cnt = 0
            for c in range(n):
                cnt = 0 if (r, c) in banned else cnt + 1
                dp[r][c] = cnt
            cnt = 0
            for c in range(n - 1, -1, -1):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
        ans = 0
        for c in range(n):
            cnt = 0
            for r in range(n):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
            cnt = 0
            for r in range(n - 1, -1, -1):
                cnt = 0 if (r, c) in banned else cnt + 1
                if cnt < dp[r][c]:
                    dp[r][c] = cnt
                if dp[r][c] > ans:
                    ans = dp[r][c]
        return ans""",
        "java": """        boolean[][] zero = new boolean[n][n];
        for (int[] m : mines) {
            zero[m[0]][m[1]] = true;
        }
        int[][] dp = new int[n][n];
        for (int r = 0; r < n; r++) {
            int cnt = 0;
            for (int c = 0; c < n; c++) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                dp[r][c] = cnt;
            }
            cnt = 0;
            for (int c = n - 1; c >= 0; c--) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
            }
        }
        int ans = 0;
        for (int c = 0; c < n; c++) {
            int cnt = 0;
            for (int r = 0; r < n; r++) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
            }
            cnt = 0;
            for (int r = n - 1; r >= 0; r--) {
                cnt = zero[r][c] ? 0 : cnt + 1;
                if (cnt < dp[r][c]) {
                    dp[r][c] = cnt;
                }
                if (dp[r][c] > ans) {
                    ans = dp[r][c];
                }
            }
        }
        return ans;""",
        "brute": """        grid = [[1] * n for _ in range(n)]
        for r, c in mines:
            grid[r][c] = 0
        ans = 0
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    continue
                k = 1
                while (
                    r - k >= 0 and r + k < n and c - k >= 0 and c + k < n
                    and grid[r - k][c] and grid[r + k][c] and grid[r][c - k] and grid[r][c + k]
                ):
                    k += 1
                if k > ans:
                    ans = k
        return ans""",
        "visible": [
            {"n": 5, "mines": [[4, 2]]},
            {"n": 1, "mines": [[0, 0]]},
            {"n": 3, "mines": []},
        ],
        "hidden": [
            {"n": 1, "mines": []},
            {"n": 2, "mines": [[0, 0], [0, 1], [1, 0], [1, 1]]},
            {"n": 2, "mines": [[0, 0], [1, 1]]},
            {"n": 5, "mines": []},
            {"n": 5, "mines": [[2, 2]]},
            {"n": 6, "mines": [[0, 2], [2, 0], [5, 2], [2, 5]]},
            {"n": 7, "mines": [[3, 0], [3, 6], [0, 3], [6, 3], [1, 1], [5, 5]]},
            {"n": 60, "mines": _rand_mines(5301, 60, 250)},
            {"n": 120, "mines": _rand_mines(5302, 120, 600)},
        ],
    },
    {
        "slug": "54-count-submatrices-with-strictly-positive-sum",
        "title": "Count Submatrices With Strictly Positive Sum",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Amazon", "Goldman Sachs"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` whose entries may be positive, negative, or zero.\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose element sum is **strictly greater than `0`**."
        ),
        "cons": [
            "1 <= m, n <= 30",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Fix top and bottom rows `(r1, r2)` and compress the subgrid into a 1D array of column sums `col`.",
            "A 1D subarray `col[i..j-1]` has strictly positive sum iff `pref[i] < pref[j]`; count such pairs in `O(n log n)` using merge sort on `pref`.",
        ],
        "explanations": [
            "The 5 submatrices with sum > 0 are [1] (1), [3] (3), [3, -1] (2), [[1], [3]] (4), and the full 2x2 grid (1).",
            "Every cell is <= 0, so no submatrix can have a strictly positive sum.",
            "Every cell is positive, so all 9 non-empty submatrices have sum > 0.",
        ],
        "time": "O(m^2 * n log n)",
        "space": "O(n)",
        "method": "countPositiveSumSubmatrices",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])

        def count_pairs(arr: list[int], tmp: list[int], lo: int, hi: int) -> int:
            if lo >= hi:
                return 0
            mid = (lo + hi) // 2
            cnt = count_pairs(arr, tmp, lo, mid) + count_pairs(arr, tmp, mid + 1, hi)
            i, j, k = lo, mid + 1, lo
            while i <= mid and j <= hi:
                if arr[i] < arr[j]:
                    cnt += hi - j + 1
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
            while j <= hi:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[lo : hi + 1] = tmp[lo : hi + 1]
            return cnt

        total = 0
        tmp = [0] * (n + 1)
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                pref = [0] * (n + 1)
                for c in range(n):
                    col[c] += row[c]
                    pref[c + 1] = pref[c] + col[c]
                total += count_pairs(pref, tmp, 0, n)
        return total""",
        "java": """        int m = grid.length, n = grid[0].length;
        int total = 0;
        long[] pref = new long[n + 1];
        long[] tmp = new long[n + 1];
        for (int r1 = 0; r1 < m; r1++) {
            long[] col = new long[n];
            for (int r2 = r1; r2 < m; r2++) {
                pref[0] = 0;
                for (int c = 0; c < n; c++) {
                    col[c] += grid[r2][c];
                    pref[c + 1] = pref[c] + col[c];
                }
                total += countPairs(pref, tmp, 0, n);
            }
        }
        return total;""",
        "java_helpers": """
    private int countPairs(long[] arr, long[] tmp, int lo, int hi) {
        if (lo >= hi) {
            return 0;
        }
        int mid = (lo + hi) >>> 1;
        int cnt = countPairs(arr, tmp, lo, mid) + countPairs(arr, tmp, mid + 1, hi);
        int i = lo, j = mid + 1, k = lo;
        while (i <= mid && j <= hi) {
            if (arr[i] < arr[j]) {
                cnt += hi - j + 1;
                tmp[k++] = arr[i++];
            } else {
                tmp[k++] = arr[j++];
            }
        }
        while (i <= mid) {
            tmp[k++] = arr[i++];
        }
        while (j <= hi) {
            tmp[k++] = arr[j++];
        }
        System.arraycopy(tmp, lo, arr, lo, hi - lo + 1);
        return cnt;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        if pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1] > 0:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, -2], [3, -1]]},
            {"grid": [[0, -1], [-2, 0]]},
            {"grid": [[1, 1], [1, 1]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[-1]]},
            {"grid": [[1, -1, 1, -1, 1]]},
            {"grid": [[-1], [2], [-1], [2]]},
            {"grid": [[0, 0, 1], [0, 0, 0], [-1, 0, 0]]},
            {"grid": [[-10, 5, 5], [5, -10, 5], [5, 5, -10]]},
            {"grid": _rand_grid(5401, 20, 20, -100, 100)},
            {"grid": _rand_grid(5402, 30, 30, -1000, 1000)},
        ],
    },
    {
        "slug": "55-maximum-difference-score-in-a-grid",
        "title": "Maximum Difference Score in a Grid",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Meta", "Uber"],
        "desc": (
            "You are given an `m x n` matrix `grid` of **positive** integers. You may start at any cell `(r1, c1)` and move "
            "to any cell strictly to the right `(r1, c2)` (`c2 > c1`) or strictly below `(r2, c1)` (`r2 > r1`), gaining a score "
            "equal to `grid[next] - grid[cur]` per move. You must make **at least one** move.\n\n"
            "Return the **maximum** total score you can achieve across any sequence of one or more valid moves."
        ),
        "cons": [
            "2 <= m, n <= 300",
            "1 <= grid[i][j] <= 10^5",
        ],
        "hints": [
            "The scores along any multi-step path telescope: `(b - a) + (c - b) + ... + (end - prev) = end - start`.",
            "Therefore, for each ending cell `(i, j)`, you only need the minimum value in the prefix rectangle `[0..i][0..j]` excluding `(i, j)` itself, which can be maintained in `O(mn)` time.",
        ],
        "explanations": [
            "Starting at (0, 1) with value 5 and moving to (2, 2) with value 14 gives total score 14 - 5 = 9.",
            "Every rightward or downward move decreases the value by at least 1, so the maximum achievable score is -1.",
            "Moving from (0, 0) = 1 to (0, 1) = 10 gives the maximum score of 10 - 1 = 9.",
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "method": "maxScore",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        INF = 10**9
        col_min = [INF] * n
        ans = -INF
        for i in range(m):
            row_pref = INF
            for j in range(n):
                prev_min = row_pref if row_pref < col_min[j] else col_min[j]
                val = grid[i][j]
                if prev_min < INF:
                    diff = val - prev_min
                    if diff > ans:
                        ans = diff
                cur_min = val if val < prev_min else prev_min
                col_min[j] = cur_min
                row_pref = cur_min
        return ans""",
        "java": """        int m = grid.length, n = grid[0].length;
        int INF = 1_000_000_000;
        int[] colMin = new int[n];
        Arrays.fill(colMin, INF);
        int ans = -INF;
        for (int i = 0; i < m; i++) {
            int rowPref = INF;
            for (int j = 0; j < n; j++) {
                int prevMin = Math.min(rowPref, colMin[j]);
                int val = grid[i][j];
                if (prevMin < INF) {
                    ans = Math.max(ans, val - prevMin);
                }
                int curMin = Math.min(val, prevMin);
                colMin[j] = curMin;
                rowPref = curMin;
            }
        }
        return ans;""",
        "brute": """        m, n = len(grid), len(grid[0])
        INF = 10**9
        dp = [[-INF] * n for _ in range(m)]
        ans = -INF
        for i in range(m):
            for j in range(n):
                best = -INF
                for r in range(i):
                    cand = grid[i][j] - grid[r][j]
                    if dp[r][j] > 0:
                        cand += dp[r][j]
                    if cand > best:
                        best = cand
                for c in range(j):
                    cand = grid[i][j] - grid[i][c]
                    if dp[i][c] > 0:
                        cand += dp[i][c]
                    if cand > best:
                        best = cand
                dp[i][j] = best
                if best > ans:
                    ans = best
        return ans""",
        "visible": [
            {"grid": [[9, 5, 7, 3], [8, 9, 6, 1], [6, 7, 14, 3], [2, 5, 3, 1]]},
            {"grid": [[4, 3, 2], [3, 2, 1]]},
            {"grid": [[1, 10], [2, 3]]},
        ],
        "hidden": [
            {"grid": [[5, 5], [5, 5]]},
            {"grid": [[100000, 1], [1, 100000]]},
            {"grid": [[10, 9, 8], [7, 6, 5], [4, 3, 2]]},
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]]},
            {"grid": [[50, 40, 30], [45, 35, 25], [40, 30, 100]]},
            {"grid": [[100, 100, 1], [100, 100, 100], [1, 100, 2]]},
            {"grid": [[10, 1], [1, 10], [10, 1]]},
            {"grid": _rand_grid(5501, 40, 40, 1, 10000)},
            {"grid": _rand_grid(5502, 60, 60, 1, 100000)},
        ],
    },
    {
        "slug": "56-submatrix-average-threshold-count",
        "title": "Count K-by-K Submatrices With Average At Least Threshold",
        "difficulty": "Easy",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Amazon", "Microsoft", "Atlassian"],
        "desc": (
            "You are given an `m x n` integer matrix `grid`, a positive integer `k` (`1 <= k <= min(m, n)`), and an integer `threshold`.\n\n"
            "Return the number of contiguous `k x k` submatrices of `grid` whose arithmetic average is **greater than or equal to** `threshold`."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "1 <= k <= min(m, n)",
            "-10^4 <= grid[i][j], threshold <= 10^4",
        ],
        "hints": [
            "Avoid floating-point precision issues by checking `submatrix_sum >= k * k * threshold` using 64-bit integer arithmetic.",
            "Precompute a 2D prefix sum table so each `k x k` submatrix sum is evaluated in `O(1)` time.",
        ],
        "explanations": [
            "The four 2x2 submatrices have sums 12 (avg 3), 16 (avg 4), 24 (avg 6), and 28 (avg 7); 2 of them have average >= 5.",
            "The single 2x2 submatrix has average -2, which is >= -2, so the count is 1.",
            "For k = 1, the 3 cells with value >= 4 are 5, 4, and 6.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "countSubmatricesWithAverage",
        "params": [("grid", "int[][]"), ("k", "int"), ("threshold", "int")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum
        target = k * k * threshold
        ans = 0
        for i in range(k, m + 1):
            for j in range(k, n + 1):
                if pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k] >= target:
                    ans += 1
        return ans""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long target = (long) k * k * threshold;
        int ans = 0;
        for (int i = k; i <= m; i++) {
            for (int j = k; j <= n; j++) {
                long s = pref[i][j] - pref[i - k][j] - pref[i][j - k] + pref[i - k][j - k];
                if (s >= target) {
                    ans++;
                }
            }
        }
        return ans;""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2, "threshold": 5},
            {"grid": [[-2, -2], [-2, -2]], "k": 2, "threshold": -2},
            {"grid": [[1, 5, 2], [4, 0, 6]], "k": 1, "threshold": 4},
        ],
        "hidden": [
            {"grid": [[0]], "k": 1, "threshold": 0},
            {"grid": [[0]], "k": 1, "threshold": 1},
            {"grid": [[10000] * 5 for _ in range(5)], "k": 5, "threshold": 10000},
            {"grid": [[-10000] * 4 for _ in range(4)], "k": 2, "threshold": -9999},
            {"grid": [[3, 4, 3], [4, 3, 4], [3, 4, 3]], "k": 2, "threshold": 4},
            {"grid": [[2, 2, 2], [2, 3, 2], [2, 2, 2]], "k": 3, "threshold": 2},
            {"grid": [[-5, 10, -5], [10, -5, 10], [-5, 10, -5]], "k": 2, "threshold": 2},
            {"grid": _rand_grid(5601, 40, 40, -100, 100), "k": 5, "threshold": 0},
            {"grid": _rand_grid(5602, 55, 55, -10000, 10000), "k": 10, "threshold": 250},
        ],
    },
    {
        "slug": "57-border-sum-of-k-by-k-submatrix-max",
        "title": "Maximum Perimeter Sum of a K by K Submatrix",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Google", "Adobe", "Oracle"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` and an integer `k` (`2 <= k <= min(m, n)`).\n\n"
            "The **border** (outer ring) of a `k x k` submatrix consists of all cells on its top row, bottom row, left column, "
            "or right column (each corner counted once; when `k == 2`, all 4 cells belong to the border, and when `k >= 3`, "
            "the strict `(k - 2) x (k - 2)` interior is excluded).\n\n"
            "Return the **maximum** border sum over all `k x k` submatrices of `grid`."
        ),
        "cons": [
            "2 <= m, n <= 300",
            "2 <= k <= min(m, n)",
            "-10^5 <= grid[i][j] <= 10^5",
        ],
        "hints": [
            "Precompute a 2D prefix sum table `pref` so any rectangular submatrix sum can be queried in `O(1)` time.",
            "For any `k x k` submatrix, its border sum equals `outerSum - innerSum`, where `innerSum` is the sum of the centered `(k - 2) x (k - 2)` submatrix (or `0` when `k == 2`).",
        ],
        "explanations": [
            "The only 3x3 submatrix excludes the interior cell 100, leaving outer cells summing to 1+2+3+4+6+7+8+9 = 40.",
            "For k = 2 there is no strict interior, so the bottom-right 2x2 submatrix [[5, 6], [8, 9]] achieves the maximum border sum of 28.",
            "The top-left 3x3 submatrix excludes the interior value -100, giving border sum -73 - (-100) = 27, which beats all other 3x3 borders.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxBorderSumKByK",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "long",
        "py": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += grid[i][j]
                pref[i + 1][j + 1] = pref[i][j + 1] + row_sum

        def rect(r1: int, c1: int, r2: int, c2: int) -> int:
            return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]

        best = None
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                s = rect(r, c, r + k - 1, c + k - 1)
                if k >= 3:
                    s -= rect(r + 1, c + 1, r + k - 2, c + k - 2)
                if best is None or s > best:
                    best = s
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        long[][] pref = new long[m + 1][n + 1];
        for (int i = 0; i < m; i++) {
            long rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += grid[i][j];
                pref[i + 1][j + 1] = pref[i][j + 1] + rowSum;
            }
        }
        long best = Long.MIN_VALUE;
        for (int r = 0; r <= m - k; r++) {
            for (int c = 0; c <= n - k; c++) {
                long s = rect(pref, r, c, r + k - 1, c + k - 1);
                if (k >= 3) {
                    s -= rect(pref, r + 1, c + 1, r + k - 2, c + k - 2);
                }
                if (s > best) {
                    best = s;
                }
            }
        }
        return best;""",
        "java_helpers": """
    private long rect(long[][] pref, int r1, int c1, int r2, int c2) {
        return pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1];
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        best = None
        for r in range(m - k + 1):
            for c in range(n - k + 1):
                s = 0
                for j in range(c, c + k):
                    s += grid[r][j] + grid[r + k - 1][j]
                for i in range(r + 1, r + k - 1):
                    s += grid[i][c] + grid[i][c + k - 1]
                if best is None or s > best:
                    best = s
        return best""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 100, 6], [7, 8, 9]], "k": 3},
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[5, -1, 5, 2], [3, -100, 4, 1], [2, 6, 3, -50], [1, 2, 4, 5]], "k": 3},
        ],
        "hidden": [
            {"grid": [[-5, -2], [-3, -4]], "k": 2},
            {"grid": [[-1, -1, -1], [-1, 100000, -1], [-1, -1, -1]], "k": 3},
            {"grid": [[100000] * 4 for _ in range(4)], "k": 4},
            {"grid": [[0, 0, 0, 0], [0, 99, 99, 0], [0, 99, 99, 0], [0, 0, 0, 0]], "k": 4},
            {"grid": [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], "k": 3},
            {"grid": [[-10, 10, -10, 10], [10, -10, 10, -10], [-10, 10, -10, 10]], "k": 2},
            {"grid": [[1, 1, 1, 1, 1], [1, -50, -50, -50, 1], [1, -50, 999, -50, 1], [1, -50, -50, -50, 1], [1, 1, 1, 1, 1]], "k": 5},
            {"grid": _rand_grid(5701, 35, 35, -1000, 1000), "k": 6},
            {"grid": _rand_grid(5702, 50, 50, -100000, 100000), "k": 11},
        ],
    },
    {
        "slug": "58-count-submatrices-with-even-sum",
        "title": "Count Submatrices With Even Sum",
        "difficulty": "Medium",
        "subtopic": "2D Submatrix Sum",
        "companies": ["Amazon", "Google", "LinkedIn"],
        "desc": (
            "You are given an `m x n` integer matrix `grid` (entries may be positive, negative, or zero).\n\n"
            "Return the total number of non-empty rectangular submatrices of `grid` whose element sum is **even**."
        ),
        "cons": [
            "1 <= m, n <= 40",
            "-10^4 <= grid[i][j] <= 10^4",
        ],
        "hints": [
            "Fix top and bottom rows `(r1, r2)` and track the parity (`0` for even, `1` for odd) of each compressed column sum.",
            "In 1D, a subarray has an even sum iff its endpoint prefix sums share the same parity, so count matching parities in `O(n)` using just two counters (`evenCount`, `oddCount`).",
        ],
        "explanations": [
            "The 5 even-sum submatrices are [2] (2), [4] (4), [[1], [3]] (4), [[2], [4]] (6), and the entire 2x2 grid (10).",
            "All 4 single cells are odd, while both 1x2 rows, both 2x1 columns, and the full 2x2 grid contain an even number of odds, giving 5 even-sum submatrices.",
            "Every cell is even, so all 9 non-empty submatrices have an even sum.",
        ],
        "time": "O(m^2 * n)",
        "space": "O(n)",
        "method": "countEvenSumSubmatrices",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        total = 0
        for r1 in range(m):
            col_par = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                even_cnt = 1
                odd_cnt = 0
                pref = 0
                for c in range(n):
                    col_par[c] ^= row[c] & 1
                    pref ^= col_par[c]
                    if pref == 0:
                        total += even_cnt
                        even_cnt += 1
                    else:
                        total += odd_cnt
                        odd_cnt += 1
        return total""",
        "java": """        int m = grid.length, n = grid[0].length;
        int total = 0;
        for (int r1 = 0; r1 < m; r1++) {
            int[] colPar = new int[n];
            for (int r2 = r1; r2 < m; r2++) {
                int evenCnt = 1, oddCnt = 0, pref = 0;
                for (int c = 0; c < n; c++) {
                    colPar[c] ^= (grid[r2][c] & 1);
                    pref ^= colPar[c];
                    if (pref == 0) {
                        total += evenCnt++;
                    } else {
                        total += oddCnt++;
                    }
                }
            }
        }
        return total;""",
        "brute": """        m, n = len(grid), len(grid[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m):
            for j in range(n):
                pref[i + 1][j + 1] = grid[i][j] + pref[i][j + 1] + pref[i + 1][j] - pref[i][j]
        ans = 0
        for r1 in range(m):
            for r2 in range(r1, m):
                for c1 in range(n):
                    for c2 in range(c1, n):
                        if (pref[r2 + 1][c2 + 1] - pref[r1][c2 + 1] - pref[r2 + 1][c1] + pref[r1][c1]) % 2 == 0:
                            ans += 1
        return ans""",
        "visible": [
            {"grid": [[1, 2], [3, 4]]},
            {"grid": [[1, 3], [5, 7]]},
            {"grid": [[2, 4], [6, 8]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[-1]]},
            {"grid": [[-2]]},
            {"grid": [[-1, -2, -3, -4, -5]]},
            {"grid": [[1], [1], [1], [1]]},
            {"grid": [[0, 1, 0], [1, 0, 1], [0, 1, 0]]},
            {"grid": [[-9999, 9999], [10000, -10000]]},
            {"grid": _rand_grid(5801, 25, 25, -50, 50)},
            {"grid": _rand_grid(5802, 40, 40, -10000, 10000)},
        ],
    },
    # ==================================================================
    # 59-72: Difference Array
    # ==================================================================
    {
        "slug": "59-range-addition-updates",
        "title": "Range Addition",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given an integer `length` and a 2D array `updates`, where `updates[i] = [startIdx, endIdx, inc]`.\n\n"
            "Initially, you have an array `arr` of size `length` filled with zeros. For each update, add `inc` to every "
            "element `arr[j]` with `startIdx <= j <= endIdx`. Return the final array after applying all updates."
        ),
        "cons": [
            "1 <= length <= 10^5",
            "0 <= updates.length <= 10^5",
            "0 <= startIdx <= endIdx < length",
            "-1000 <= inc <= 1000",
        ],
        "hints": [
            "Updating every element in `[startIdx, endIdx]` directly takes `O(length * updates.length)` time.",
            "Record only the boundary changes in a difference array `diff` (`diff[startIdx] += inc` and `diff[endIdx + 1] -= inc`), then take a single prefix sum pass in `O(length + updates.length)`.",
        ],
        "explanations": [
            "Applying [1, 3, +2] gives [0, 2, 2, 2, 0], [2, 4, +3] gives [0, 2, 5, 5, 3], and [0, 2, -2] yields [-2, 0, 3, 5, 3].",
            "With no updates, all 4 elements remain 0.",
            "Adding 5 to [0, 2] gives [5, 5, 5], and subtracting 5 at index 1 yields [5, 0, 5].",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "getModifiedArray",
        "params": [("length", "int"), ("updates", "int[][]")],
        "ret": "int[]",
        "py": """        diff = [0] * (length + 1)
        for l, r, inc in updates:
            diff[l] += inc
            diff[r + 1] -= inc
        res = [0] * length
        cur = 0
        for i in range(length):
            cur += diff[i]
            res[i] = cur
        return res""",
        "java": """        int[] diff = new int[length + 1];
        for (int[] u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        int[] res = new int[length];
        int cur = 0;
        for (int i = 0; i < length; i++) {
            cur += diff[i];
            res[i] = cur;
        }
        return res;""",
        "visible": [
            {"length": 5, "updates": [[1, 3, 2], [2, 4, 3], [0, 2, -2]]},
            {"length": 4, "updates": []},
            {"length": 3, "updates": [[0, 2, 5], [1, 1, -5]]},
        ],
        "hidden": [
            {"length": 1, "updates": [[0, 0, 1000], [0, 0, -400]]},
            {"length": 1, "updates": []},
            {"length": 6, "updates": [[0, 5, 1], [0, 5, -1]]},
            {"length": 5, "updates": [[0, 0, -10], [4, 4, 10], [1, 3, 7]]},
            {"length": 8, "updates": [[0, 3, 4], [2, 5, -2], [4, 7, 3], [1, 6, 1]]},
            {"length": 10, "updates": [[0, 9, 1000], [0, 9, 1000], [3, 6, -500]]},
            {"length": 7, "updates": [[2, 2, 3], [2, 2, 4], [2, 2, -10]]},
            {"length": 1000, "updates": _rand_range_updates(5901, 1000, 1000, -100, 100)},
            {"length": 2500, "updates": _rand_range_updates(5902, 2500, 1500, -1000, 1000)},
        ],
    },
    {
        "slug": "60-maximum-population-year",
        "title": "Maximum Population Year",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Amazon", "Apple", "Bloomberg"],
        "desc": (
            "You are given a 2D integer array `logs` where `logs[i] = [birth_i, death_i]` denotes the birth and death years "
            "of the `i`-th person.\n\n"
            "The population of a year `x` is the number of people alive during year `x`. A person is counted in year `x` "
            "if and only if `birth_i <= x < death_i` (they are **not** counted in the year they die).\n\n"
            "Return the **earliest** year with the **maximum** population."
        ),
        "cons": [
            "1 <= logs.length <= 1000",
            "1950 <= birth_i < death_i <= 2050",
        ],
        "hints": [
            "Since all years lie within `[1950, 2050]`, use a difference array of length `101` indexed by `year - 1950`.",
            "Increment `diff[birth - 1950]` by `1` and decrement `diff[death - 1950]` by `1`, then scan from 1950 to 2050 updating the answer only on a strict increase (`cur > maxPop`) to preserve the earliest year.",
        ],
        "explanations": [
            "The maximum population is 1, first achieved in 1993.",
            "Both 1960 and 1970 have population 2; the earliest such year is 1960.",
            "All three people are alive starting in 1985, giving the maximum population of 3 in 1985.",
        ],
        "time": "O(n + Y)",
        "space": "O(Y)",
        "method": "maximumPopulation",
        "params": [("logs", "int[][]")],
        "ret": "int",
        "py": """        diff = [0] * 101
        for birth, death in logs:
            diff[birth - 1950] += 1
            diff[death - 1950] -= 1
        best_year = 1950
        best_pop = 0
        cur = 0
        for i in range(101):
            cur += diff[i]
            if cur > best_pop:
                best_pop = cur
                best_year = 1950 + i
        return best_year""",
        "java": """        int[] diff = new int[101];
        for (int[] log : logs) {
            diff[log[0] - 1950]++;
            diff[log[1] - 1950]--;
        }
        int bestYear = 1950, bestPop = 0, cur = 0;
        for (int i = 0; i <= 100; i++) {
            cur += diff[i];
            if (cur > bestPop) {
                bestPop = cur;
                bestYear = 1950 + i;
            }
        }
        return bestYear;""",
        "visible": [
            {"logs": [[1993, 1999], [2000, 2010]]},
            {"logs": [[1950, 1961], [1960, 1971], [1970, 1981]]},
            {"logs": [[1980, 1990], [1985, 1995], [1985, 2000]]},
        ],
        "hidden": [
            {"logs": [[1950, 2050]]},
            {"logs": [[2049, 2050]]},
            {"logs": [[1950, 1960], [1960, 1970], [1970, 1980]]},
            {"logs": [[2000, 2005], [2000, 2005], [1995, 2000], [1995, 2000]]},
            {"logs": [[1960, 2040], [1970, 2030], [1980, 2020], [1990, 2010]]},
            {"logs": [[1955, 1965], [1964, 1975], [1974, 1985], [1964, 1965]]},
            {"logs": [[2020, 2050], [2020, 2050], [2025, 2050]]},
            {"logs": _rand_intervals(6001, 400, 1950, 2050, half_open=True)},
            {"logs": _rand_intervals(6002, 1000, 1950, 2050, half_open=True)},
        ],
    },
    {
        "slug": "61-points-that-intersect-with-cars",
        "title": "Points That Intersect With Cars",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Amazon", "Uber", "Microsoft"],
        "desc": (
            "You are given a 2D integer array `nums` representing the coordinates of cars parked on a number line. "
            "Each car `nums[i] = [start_i, end_i]` covers all integer points `p` such that `start_i <= p <= end_i`.\n\n"
            "Return the number of distinct integer points on the number line that are covered by **at least one** car."
        ),
        "cons": [
            "1 <= nums.length <= 1000",
            "1 <= start_i <= end_i <= 1000",
        ],
        "hints": [
            "Use a difference array `diff` of size `1002` to mark `diff[start] += 1` and `diff[end + 1] -= 1` for each car.",
            "Take the prefix sum over `1..1000` and count how many integer points have a strictly positive coverage count.",
        ],
        "explanations": [
            "The intervals [3, 6], [1, 5], and [4, 7] together cover every integer from 1 through 7, giving 7 points.",
            "The cars cover {1, 2, 3} and {5, 6, 7, 8}, for a total of 7 covered integer points.",
            "Points 2 and 10 are covered, giving 2 distinct integer points.",
        ],
        "time": "O(n + M)",
        "space": "O(M)",
        "method": "numberOfPoints",
        "params": [("nums", "int[][]")],
        "ret": "int",
        "py": """        diff = [0] * 1002
        for s, e in nums:
            diff[s] += 1
            diff[e + 1] -= 1
        cur = 0
        ans = 0
        for i in range(1, 1001):
            cur += diff[i]
            if cur > 0:
                ans += 1
        return ans""",
        "java": """        int[] diff = new int[1002];
        for (int[] car : nums) {
            diff[car[0]]++;
            diff[car[1] + 1]--;
        }
        int cur = 0, ans = 0;
        for (int i = 1; i <= 1000; i++) {
            cur += diff[i];
            if (cur > 0) {
                ans++;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [[3, 6], [1, 5], [4, 7]]},
            {"nums": [[1, 3], [5, 8]]},
            {"nums": [[2, 2], [2, 2], [10, 10]]},
        ],
        "hidden": [
            {"nums": [[1, 1]]},
            {"nums": [[1, 1000]]},
            {"nums": [[1000, 1000], [1, 1]]},
            {"nums": [[5, 10], [5, 10], [5, 10]]},
            {"nums": [[1, 2], [3, 4], [5, 6], [7, 8]]},
            {"nums": [[10, 20], [15, 25], [20, 30], [1, 5]]},
            {"nums": [[100, 200], [150, 160], [120, 180]]},
            {"nums": _rand_intervals(6101, 200, 1, 1000, half_open=False)},
            {"nums": _rand_intervals(6102, 1000, 1, 1000, half_open=False)},
        ],
    },
    {
        "slug": "62-check-if-all-integers-in-a-range-are-covered",
        "title": "Check if All the Integers in a Range Are Covered",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Salesforce"],
        "desc": (
            "You are given a 2D integer array `ranges` where `ranges[i] = [start_i, end_i]` represents an inclusive interval "
            "`[start_i, end_i]`, along with two integers `left` and `right`.\n\n"
            "Return `true` if **every** integer `x` in the inclusive range `[left, right]` is covered by at least one "
            "interval in `ranges`, and `false` otherwise."
        ),
        "cons": [
            "1 <= ranges.length <= 100",
            "1 <= start_i <= end_i <= 1000",
            "1 <= left <= right <= 1000",
        ],
        "hints": [
            "Maintain a difference array `diff` over coordinates `1..1001` with `diff[start] += 1` and `diff[end + 1] -= 1`.",
            "Compute the running prefix sum from `1` to `right`; if at any integer `x >= left` the coverage drops to `0`, immediately return `false`.",
        ],
        "explanations": [
            "Every integer in [2, 5] is covered: 2 by [1, 2], 3 and 4 by [3, 4], and 5 by [5, 6].",
            "21 is not covered by either [1, 10] or [10, 20], so return false.",
            "Integer 4 lies in [2, 6] but is missing between [1, 3] and [5, 7], so return false.",
        ],
        "time": "O(n + M)",
        "space": "O(M)",
        "method": "isCovered",
        "params": [("ranges", "int[][]"), ("left", "int"), ("right", "int")],
        "ret": "boolean",
        "py": """        diff = [0] * 1002
        for s, e in ranges:
            diff[s] += 1
            diff[e + 1] -= 1
        cur = 0
        for x in range(1, right + 1):
            cur += diff[x]
            if x >= left and cur <= 0:
                return False
        return True""",
        "java": """        int[] diff = new int[1002];
        for (int[] r : ranges) {
            diff[r[0]]++;
            diff[r[1] + 1]--;
        }
        int cur = 0;
        for (int x = 1; x <= right; x++) {
            cur += diff[x];
            if (x >= left && cur <= 0) {
                return false;
            }
        }
        return true;""",
        "visible": [
            {"ranges": [[1, 2], [3, 4], [5, 6]], "left": 2, "right": 5},
            {"ranges": [[1, 10], [10, 20]], "left": 21, "right": 21},
            {"ranges": [[1, 3], [5, 7]], "left": 2, "right": 6},
        ],
        "hidden": [
            {"ranges": [[1, 1]], "left": 1, "right": 1},
            {"ranges": [[1, 1000]], "left": 1, "right": 1000},
            {"ranges": [[2, 1000]], "left": 1, "right": 1000},
            {"ranges": [[1, 999]], "left": 1, "right": 1000},
            {"ranges": [[10, 20], [1, 9], [21, 30]], "left": 1, "right": 30},
            {"ranges": [[5, 10], [10, 15], [15, 20]], "left": 5, "right": 20},
            {"ranges": [[50, 100], [1, 48], [49, 49]], "left": 1, "right": 100},
            {"ranges": _rand_intervals(6201, 100, 1, 1000, half_open=False), "left": 100, "right": 900},
            {"ranges": [[i * 10 + 1, i * 10 + 10] for i in range(100)], "left": 1, "right": 1000},
        ],
    },
    {
        "slug": "63-shifting-letters-ii",
        "title": "Shifting Letters II",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Amazon", "Adobe"],
        "desc": (
            "You are given a string `s` of lowercase English letters and a 2D integer array `shifts` where "
            "`shifts[i] = [start_i, end_i, direction_i]`.\n\n"
            "For each shift, shift every character in `s[start_i..end_i]` (inclusive) forward by 1 letter in the alphabet "
            "if `direction_i == 1` (`'z'` wraps to `'a'`), or backward by 1 letter if `direction_i == 0` (`'a'` wraps to `'z'`).\n\n"
            "Return the final string after applying all shifts."
        ),
        "cons": [
            "1 <= s.length <= 5 * 10^4",
            "0 <= shifts.length <= 5 * 10^4",
            "0 <= start_i <= end_i < s.length",
            "direction_i is either 0 or 1",
            "s consists only of lowercase English letters.",
        ],
        "hints": [
            "Convert each shift into a `+1` (forward) or `-1` (backward) range addition on a difference array of length `n + 1`.",
            "Compute the net shift at each index via prefix sum, then reduce modulo `26` safely (handling negative net shifts with `((val % 26) + 26) % 26`).",
        ],
        "explanations": [
            "Net shifts per index are [0, +1, +2], transforming 'a'->'a', 'b'->'c', and 'c'->'e' to produce \"ace\".",
            "Index 0 shifts backward ('d'->'c') and index 1 shifts forward ('z'->'a'), leaving \"catz\".",
            "Index 0 wraps backward from 'a' to 'z' and index 1 wraps forward from 'z' to 'a', producing \"za\".",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "shiftingLetters",
        "params": [("s", "String"), ("shifts", "int[][]")],
        "ret": "String",
        "py": """        n = len(s)
        diff = [0] * (n + 1)
        for l, r, d in shifts:
            delta = 1 if d == 1 else -1
            diff[l] += delta
            diff[r + 1] -= delta
        out = []
        cur = 0
        base = ord("a")
        for i, ch in enumerate(s):
            cur += diff[i]
            out.append(chr(base + (ord(ch) - base + cur) % 26))
        return "".join(out)""",
        "java": """        int n = s.length();
        int[] diff = new int[n + 1];
        for (int[] sh : shifts) {
            int delta = sh[2] == 1 ? 1 : -1;
            diff[sh[0]] += delta;
            diff[sh[1] + 1] -= delta;
        }
        char[] out = new char[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            int shifted = ((s.charAt(i) - 'a' + cur) % 26 + 26) % 26;
            out[i] = (char) ('a' + shifted);
        }
        return new String(out);""",
        "visible": [
            {"s": "abc", "shifts": [[0, 1, 0], [1, 2, 1], [0, 2, 1]]},
            {"s": "dztz", "shifts": [[0, 0, 0], [1, 1, 1]]},
            {"s": "az", "shifts": [[0, 0, 0], [1, 1, 1]]},
        ],
        "hidden": [
            {"s": "a", "shifts": []},
            {"s": "z", "shifts": [[0, 0, 1]] * 26},
            {"s": "a", "shifts": [[0, 0, 0]] * 27},
            {"s": "xyz", "shifts": [[0, 2, 1], [0, 2, 1], [0, 2, 1]]},
            {"s": "hello", "shifts": [[0, 4, 0], [1, 3, 1], [2, 2, 0]]},
            {"s": "zzzzz", "shifts": [[0, 4, 1], [0, 4, 0]]},
            {"s": "mnopq", "shifts": [[0, 2, 0], [2, 4, 0], [1, 3, 0], [0, 4, 0]]},
            {"s": _rand_str(6301, 1000), "shifts": _rand_shifts(6302, 1000, 1000)},
            {"s": _rand_str(6303, 2500), "shifts": _rand_shifts(6304, 2500, 1800)},
        ],
    },
    {
        "slug": "64-maximum-sum-obtained-of-any-permutation",
        "title": "Maximum Sum Obtained of Any Permutation",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": (
            "You are given an array of integers `nums` and a 2D array `requests` where `requests[i] = [start_i, end_i]`. "
            "Each request queries the sum `nums[start_i] + nums[start_i + 1] + ... + nums[end_i]`.\n\n"
            "You may **permute** `nums` into any order before answering all requests. Return the **maximum** total sum "
            "across all requests over all possible permutations of `nums`, modulo `10^9 + 7`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^5",
            "1 <= requests.length <= 10^5",
            "0 <= start_i <= end_i < nums.length",
        ],
        "hints": [
            "Use a difference array to compute `freq[i]`, the exact number of requests covering index `i`, in `O(n + q)` time.",
            "By the rearrangement inequality, sorting both `nums` and `freq` and pairing largest values with highest frequencies maximizes the total sum.",
        ],
        "explanations": [
            "Request frequencies are [1, 2, 1, 1, 0]. Placing 5 at index 1 and 4, 3, 2 at indices 0, 2, 3 gives 2*5 + 1*4 + 1*3 + 1*2 = 19.",
            "Only indices 0 and 1 are queried once each, so placing 5 and 6 there gives the maximum sum 11.",
            "Sorted frequencies [0, 0, 1, 1, 2, 3] paired with sorted nums [1, 2, 3, 4, 5, 10] yield 1*3 + 1*4 + 2*5 + 3*10 = 47.",
        ],
        "time": "O(n log n + q)",
        "space": "O(n)",
        "method": "maxSumRangeQuery",
        "params": [("nums", "int[]"), ("requests", "int[][]")],
        "ret": "int",
        "py": """        MOD = 10**9 + 7
        n = len(nums)
        diff = [0] * (n + 1)
        for l, r in requests:
            diff[l] += 1
            diff[r + 1] -= 1
        freq = [0] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            freq[i] = cur
        freq.sort()
        vals = sorted(nums)
        ans = 0
        for f, v in zip(freq, vals):
            ans = (ans + f * v) % MOD
        return ans""",
        "java": """        long MOD = 1_000_000_007L;
        int n = nums.length;
        int[] diff = new int[n + 1];
        for (int[] req : requests) {
            diff[req[0]]++;
            diff[req[1] + 1]--;
        }
        int[] freq = new int[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            freq[i] = cur;
        }
        Arrays.sort(freq);
        int[] vals = Arrays.copyOf(nums, n);
        Arrays.sort(vals);
        long ans = 0;
        for (int i = 0; i < n; i++) {
            ans = (ans + (long) freq[i] * vals[i]) % MOD;
        }
        return (int) ans;""",
        "visible": [
            {"nums": [1, 2, 3, 4, 5], "requests": [[1, 3], [0, 1]]},
            {"nums": [1, 2, 3, 4, 5, 6], "requests": [[0, 1]]},
            {"nums": [1, 2, 3, 4, 5, 10], "requests": [[0, 2], [1, 3], [1, 1]]},
        ],
        "hidden": [
            {"nums": [7], "requests": [[0, 0]]},
            {"nums": [0, 0, 0], "requests": [[0, 2], [1, 2]]},
            {"nums": [100000, 100000, 100000], "requests": [[0, 2]] * 500},
            {"nums": [5, 1, 9, 3], "requests": [[0, 0], [1, 1], [2, 2], [3, 3]]},
            {"nums": [10, 20, 30, 40], "requests": [[0, 3], [1, 2], [0, 3], [2, 3]]},
            {"nums": [100000] * 100, "requests": [[0, 99]] * 200},
            {"nums": [4, 4, 4, 4, 4], "requests": [[0, 4], [1, 3], [2, 2]]},
            {"nums": _rand_ints(6401, 1000, 0, 10000), "requests": _rand_intervals(6402, 1000, 0, 999)},
            {"nums": _rand_ints(6403, 2000, 0, 100000), "requests": _rand_intervals(6404, 2000, 0, 1999)},
        ],
    },
    {
        "slug": "65-brightest-position-on-street",
        "title": "Brightest Position on Street",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Uber", "Netflix"],
        "desc": (
            "A straight street is represented as an infinite number line. You are given a 2D integer array `lights` where "
            "`lights[i] = [position_i, range_i]` indicates a street lamp at `position_i` that illuminates every integer "
            "position in the inclusive interval `[position_i - range_i, position_i + range_i]`.\n\n"
            "The **brightness** of an integer position `p` is the number of street lamps illuminating `p`. "
            "Return the **brightest** integer position on the street. If multiple positions share the maximum brightness, "
            "return the **smallest** one."
        ),
        "cons": [
            "1 <= lights.length <= 10^5",
            "-10^8 <= position_i <= 10^8",
            "0 <= range_i <= 10^8",
        ],
        "hints": [
            "Coordinates are too large for a dense difference array, so store only the boundary events in a map: `+1` at `position - range` and `-1` at `position + range + 1`.",
            "Sort the event positions and sweep from left to right; update the answer only when `curBrightness > maxBrightness` so ties automatically favor the smallest position.",
        ],
        "explanations": [
            "The lamps cover [-5, -1], [-1, 3], and [0, 6]. Maximum brightness is 2 at -1, 0, 1, 2, 3; the smallest is -1.",
            "Lamp [1, 0] covers [1, 1] and lamp [0, 1] covers [-1, 1], giving maximum brightness 2 at position 1.",
            "The single lamp illuminates [-1, 3] with brightness 1 everywhere; the smallest brightest position is -1.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "brightestPosition",
        "params": [("lights", "int[][]")],
        "ret": "int",
        "py": """        events = defaultdict(int)
        for pos, rng in lights:
            events[pos - rng] += 1
            events[pos + rng + 1] -= 1
        cur = 0
        best = 0
        best_pos = 0
        for x in sorted(events):
            cur += events[x]
            if cur > best:
                best = cur
                best_pos = x
        return best_pos""",
        "java": """        TreeMap<Integer, Integer> events = new TreeMap<>();
        for (int[] light : lights) {
            int l = light[0] - light[1];
            int r = light[0] + light[1] + 1;
            events.merge(l, 1, Integer::sum);
            events.merge(r, -1, Integer::sum);
        }
        int cur = 0, best = 0, bestPos = 0;
        for (Map.Entry<Integer, Integer> e : events.entrySet()) {
            cur += e.getValue();
            if (cur > best) {
                best = cur;
                bestPos = e.getKey();
            }
        }
        return bestPos;""",
        "brute": """        cands = sorted({pos - rng for pos, rng in lights})
        best = -1
        best_pos = cands[0]
        for x in cands:
            b = sum(1 for pos, rng in lights if pos - rng <= x <= pos + rng)
            if b > best:
                best = b
                best_pos = x
        return best_pos""",
        "visible": [
            {"lights": [[-3, 2], [1, 2], [3, 3]]},
            {"lights": [[1, 0], [0, 1]]},
            {"lights": [[1, 2]]},
        ],
        "hidden": [
            {"lights": [[0, 0]]},
            {"lights": [[-100000000, 100000000], [100000000, 100000000]]},
            {"lights": [[5, 0], [2, 0], [9, 0]]},
            {"lights": [[0, 2], [5, 2], [10, 2]]},
            {"lights": [[0, 2], [4, 2], [2, 0]]},
            {"lights": [[-10, 5], [-5, 5], [0, 5], [-5, 0]]},
            {"lights": [[100, 50], [100, 50], [100, 50]]},
            {"lights": _rand_lights(6501, 400, -1000, 1000, 300)},
            {"lights": _rand_lights(6502, 800, -100000000, 100000000, 50000000)},
        ],
    },
    {
        "slug": "66-zero-array-transformation-i",
        "title": "Zero Array Transformation I",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given an integer array `nums` of non-negative integers and a 2D array `queries` where "
            "`queries[i] = [l_i, r_i]`.\n\n"
            "For each query, you may choose any subset of indices in `[l_i, r_i]` (inclusive) and decrement the value at "
            "each chosen index by `1`. Return `true` if it is possible to transform `nums` into an array of all zeros after "
            "processing all queries sequentially, or `false` otherwise."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^5",
            "0 <= queries.length <= 10^5",
            "0 <= l_i <= r_i < nums.length",
        ],
        "hints": [
            "Since each query independently lets you choose whether to decrement any index inside `[l, r]`, index `i` can be reduced to `0` iff at least `nums[i]` queries cover index `i`.",
            "Compute the query coverage at every index in `O(n + q)` using a difference array and verify `coverage[i] >= nums[i]` for all `i`.",
        ],
        "explanations": [
            "Query [0, 2] covers all indices once, allowing us to decrement indices 0 and 2 to reach [0, 0, 0].",
            "The two queries cover index 0 only once, which cannot reduce nums[0] = 4 to 0, so return false.",
            "The array is already all zeros, so no queries are needed and we return true.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "isZeroArray",
        "params": [("nums", "int[]"), ("queries", "int[][]")],
        "ret": "boolean",
        "py": """        n = len(nums)
        diff = [0] * (n + 1)
        for l, r in queries:
            diff[l] += 1
            diff[r + 1] -= 1
        cov = 0
        for i, v in enumerate(nums):
            cov += diff[i]
            if cov < v:
                return False
        return True""",
        "java": """        int n = nums.length;
        int[] diff = new int[n + 1];
        for (int[] q : queries) {
            diff[q[0]]++;
            diff[q[1] + 1]--;
        }
        int cov = 0;
        for (int i = 0; i < n; i++) {
            cov += diff[i];
            if (cov < nums[i]) {
                return false;
            }
        }
        return true;""",
        "visible": [
            {"nums": [1, 0, 1], "queries": [[0, 2]]},
            {"nums": [4, 3, 2, 1], "queries": [[1, 3], [0, 2]]},
            {"nums": [0, 0, 0], "queries": []},
        ],
        "hidden": [
            {"nums": [1], "queries": []},
            {"nums": [1], "queries": [[0, 0]]},
            {"nums": [2, 2, 2], "queries": [[0, 2], [0, 2]]},
            {"nums": [2, 3, 2], "queries": [[0, 2], [0, 2], [1, 1]]},
            {"nums": [2, 3, 2], "queries": [[0, 2], [0, 2], [0, 0]]},
            {"nums": [0, 5, 0], "queries": [[1, 1]] * 5},
            {"nums": [1, 2, 3, 2, 1], "queries": [[0, 4], [1, 3], [2, 2]]},
            {"nums": [10] * 1500, "queries": [[0, 1499]] * 10},
            {"nums": _rand_ints(6601, 1500, 0, 50), "queries": _rand_intervals(6602, 1500, 0, 1499)},
        ],
    },
    {
        "slug": "67-zero-array-transformation-ii",
        "title": "Zero Array Transformation II",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Amazon", "Microsoft"],
        "desc": (
            "You are given an integer array `nums` of non-negative integers and a 2D array `queries` where "
            "`queries[i] = [l_i, r_i, val_i]`.\n\n"
            "Each query lets you decrement each element at index `j` in `[l_i, r_i]` (inclusive) independently by **at most** "
            "`val_i` (i.e., by any integer in `[0, val_i]`).\n\n"
            "Return the **minimum** non-negative integer `k` such that after processing the first `k` queries in order, "
            "`nums` can be transformed into an array of all zeros. If no such `k` exists, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 5 * 10^5",
            "0 <= queries.length <= 10^5",
            "0 <= l_i <= r_i < nums.length",
            "1 <= val_i <= 5 * 10^5",
        ],
        "hints": [
            "You can binary search on `k` (`0..queries.length`) and verify feasibility in `O(n + k)` with a difference array, or achieve linear `O(n + q)` time with a single-pass line sweep.",
            "In the linear sweep, scan `i` from `0` to `n - 1` and lazily apply the next query `k` whenever `cur + diff[i] < nums[i]`, clamping its left endpoint to `max(l, i)` when `r >= i`.",
        ],
        "explanations": [
            "The first 2 queries provide total decrement capacity [2, 2, 2], which is enough to zero out [2, 0, 2], so k = 2.",
            "Even after both queries, index 0 can be decremented by at most 1 < 4, so return -1.",
            "The array is already all zeros before any queries are applied, so the minimum k is 0.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "minZeroArray",
        "params": [("nums", "int[]"), ("queries", "int[][]")],
        "ret": "int",
        "py": """        n = len(nums)
        q = len(queries)
        diff = [0] * (n + 1)
        cur = 0
        k = 0
        for i, need in enumerate(nums):
            while cur + diff[i] < need:
                if k == q:
                    return -1
                l, r, val = queries[k]
                k += 1
                if r >= i:
                    diff[l if l > i else i] += val
                    diff[r + 1] -= val
            cur += diff[i]
        return k""",
        "java": """        int n = nums.length;
        int q = queries.length;
        long[] diff = new long[n + 1];
        long cur = 0;
        int k = 0;
        for (int i = 0; i < n; i++) {
            while (cur + diff[i] < nums[i]) {
                if (k == q) {
                    return -1;
                }
                int l = queries[k][0], r = queries[k][1], val = queries[k][2];
                k++;
                if (r >= i) {
                    diff[Math.max(l, i)] += val;
                    diff[r + 1] -= val;
                }
            }
            cur += diff[i];
        }
        return k;""",
        "brute": """        n = len(nums)
        def ok(k: int) -> bool:
            diff = [0] * (n + 1)
            for l, r, val in queries[:k]:
                diff[l] += val
                diff[r + 1] -= val
            cur = 0
            for i, need in enumerate(nums):
                cur += diff[i]
                if cur < need:
                    return False
            return True
        lo, hi = 0, len(queries)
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
            {"nums": [2, 0, 2], "queries": [[0, 2, 1], [0, 2, 1], [1, 1, 3]]},
            {"nums": [4, 3, 2, 1], "queries": [[1, 3, 2], [0, 2, 1]]},
            {"nums": [0, 0, 0], "queries": [[0, 2, 5]]},
        ],
        "hidden": [
            {"nums": [0], "queries": []},
            {"nums": [5], "queries": []},
            {"nums": [5], "queries": [[0, 0, 2], [0, 0, 3]]},
            {"nums": [1, 2, 3, 4], "queries": [[2, 3, 1], [0, 1, 2], [1, 3, 2], [2, 3, 2]]},
            {"nums": [500000, 500000], "queries": [[0, 1, 250000], [0, 1, 250000]]},
            {"nums": [3, 1, 4, 1, 5], "queries": [[0, 0, 3], [2, 2, 4], [4, 4, 5], [1, 3, 1]]},
            {"nums": [10, 10, 10], "queries": [[0, 0, 10], [2, 2, 10], [1, 1, 9], [0, 2, 1]]},
            {"nums": _rand_ints(6701, 800, 0, 200), "queries": _rand_range_updates(6702, 800, 1200, 1, 50)},
            {"nums": _rand_ints(6703, 1500, 0, 1000), "queries": _rand_range_updates(6704, 1500, 1500, 1, 100)},
        ],
    },
    {
        "slug": "68-maximum-concurrent-intervals",
        "title": "Maximum Concurrent Intervals",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Uber", "Atlassian"],
        "desc": (
            "You are given a 2D integer array `intervals` where `intervals[i] = [start_i, end_i]` represents a half-open "
            "interval `[start_i, end_i)` (active at `start_i`, inactive at `end_i`).\n\n"
            "Return the **maximum** number of intervals that are active simultaneously at any single point in time. "
            "If `intervals` is empty, return `0`."
        ),
        "cons": [
            "0 <= intervals.length <= 10^5",
            "-10^9 <= start_i < end_i <= 10^9",
        ],
        "hints": [
            "Use a coordinate-compressed difference map: add `+1` at `start` and `-1` at `end` for every interval.",
            "Because intervals are half-open `[start, end)`, merging all deltas at the same timestamp before updating the maximum automatically handles touching intervals like `[1, 3)` and `[3, 5)` without double-counting.",
        ],
        "explanations": [
            "[0, 30) overlaps with [5, 10) and separately with [15, 20), so at most 2 intervals are active simultaneously.",
            "The half-open intervals [1, 3), [3, 5), and [5, 7) touch at endpoints without overlapping, giving maximum concurrency 1.",
            "All 4 intervals overlap on [4, 5), so the maximum concurrency is 4.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "maxConcurrentIntervals",
        "params": [("intervals", "int[][]")],
        "ret": "int",
        "py": """        events = defaultdict(int)
        for s, e in intervals:
            events[s] += 1
            events[e] -= 1
        cur = 0
        best = 0
        for t in sorted(events):
            cur += events[t]
            if cur > best:
                best = cur
        return best""",
        "java": """        TreeMap<Integer, Integer> events = new TreeMap<>();
        for (int[] iv : intervals) {
            events.merge(iv[0], 1, Integer::sum);
            events.merge(iv[1], -1, Integer::sum);
        }
        int cur = 0, best = 0;
        for (int delta : events.values()) {
            cur += delta;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"intervals": [[0, 30], [5, 10], [15, 20]]},
            {"intervals": [[1, 3], [3, 5], [5, 7]]},
            {"intervals": [[1, 5], [2, 6], [3, 7], [4, 8]]},
        ],
        "hidden": [
            {"intervals": []},
            {"intervals": [[-1000000000, 1000000000]]},
            {"intervals": [[-10, 0], [-5, 5], [0, 10]]},
            {"intervals": [[2, 5], [2, 5], [2, 5]]},
            {"intervals": [[1, 10], [2, 3], [4, 5], [6, 7], [8, 9]]},
            {"intervals": [[5, 10], [0, 5], [10, 15], [5, 10]]},
            {"intervals": [[-100, -50], [-60, -40], [-45, -10], [-55, -44]]},
            {"intervals": _rand_intervals(6801, 1000, -1000, 1000, half_open=True)},
            {"intervals": _rand_intervals(6802, 2000, -1000000000, 1000000000, half_open=True)},
        ],
    },
    {
        "slug": "69-apply-2d-range-additions-to-grid",
        "title": "Apply 2D Range Additions to Grid",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Oracle"],
        "desc": (
            "You are given positive integers `m` and `n` defining an initially all-zero `m x n` matrix, and a 2D array "
            "`updates` where each entry is `[r1, c1, r2, c2, delta]` (0-indexed, inclusive).\n\n"
            "For each update, add `delta` to every cell `(r, c)` satisfying `r1 <= r <= r2` and `c1 <= c <= c2`. "
            "Return the final `m x n` matrix after applying all updates."
        ),
        "cons": [
            "1 <= m, n <= 300",
            "0 <= updates.length <= 10^5",
            "0 <= r1 <= r2 < m and 0 <= c1 <= c2 < n",
            "-1000 <= delta <= 1000",
        ],
        "hints": [
            "Use a 2D difference array `diff` of size `(m + 1) x (n + 1)`. Each submatrix update touches only four corners: `+delta` at `(r1, c1)` and `(r2 + 1, c2 + 1)`, and `-delta` at `(r1, c2 + 1)` and `(r2 + 1, c1)`.",
            "Reconstruct the final `m x n` grid in `O(m * n)` time by computing the 2D prefix sum of `diff`.",
        ],
        "explanations": [
            "Adding 1 to [1..2][1..2] and 2 to [0..1][0..1] overlaps at cell (1, 1) with value 3, producing [[2, 2, 0], [2, 3, 1], [0, 1, 1]].",
            "Adding 5 to the full 2x2 grid and then -3 to row 0 yields [[2, 2], [5, 5]].",
            "With no updates, the 2x3 grid stays all zeros.",
        ],
        "time": "O(m * n + q)",
        "space": "O(m * n)",
        "method": "apply2DRangeAdditions",
        "params": [("m", "int"), ("n", "int"), ("updates", "int[][]")],
        "ret": "int[][]",
        "py": """        diff = [[0] * (n + 1) for _ in range(m + 1)]
        for r1, c1, r2, c2, delta in updates:
            diff[r1][c1] += delta
            diff[r1][c2 + 1] -= delta
            diff[r2 + 1][c1] -= delta
            diff[r2 + 1][c2 + 1] += delta
        res = [[0] * n for _ in range(m)]
        for i in range(m):
            row_sum = 0
            for j in range(n):
                row_sum += diff[i][j]
                above = res[i - 1][j] if i > 0 else 0
                res[i][j] = above + row_sum
        return res""",
        "java": """        int[][] diff = new int[m + 1][n + 1];
        for (int[] u : updates) {
            int r1 = u[0], c1 = u[1], r2 = u[2], c2 = u[3], d = u[4];
            diff[r1][c1] += d;
            diff[r1][c2 + 1] -= d;
            diff[r2 + 1][c1] -= d;
            diff[r2 + 1][c2 + 1] += d;
        }
        int[][] res = new int[m][n];
        for (int i = 0; i < m; i++) {
            int rowSum = 0;
            for (int j = 0; j < n; j++) {
                rowSum += diff[i][j];
                int above = (i > 0) ? res[i - 1][j] : 0;
                res[i][j] = above + rowSum;
            }
        }
        return res;""",
        "visible": [
            {"m": 3, "n": 3, "updates": [[1, 1, 2, 2, 1], [0, 0, 1, 1, 2]]},
            {"m": 2, "n": 2, "updates": [[0, 0, 1, 1, 5], [0, 0, 0, 1, -3]]},
            {"m": 2, "n": 3, "updates": []},
        ],
        "hidden": [
            {"m": 1, "n": 1, "updates": [[0, 0, 0, 0, -100], [0, 0, 0, 0, 42]]},
            {"m": 1, "n": 5, "updates": [[0, 1, 0, 3, 4], [0, 2, 0, 4, -2]]},
            {"m": 4, "n": 1, "updates": [[0, 0, 2, 0, 3], [1, 0, 3, 0, 7]]},
            {"m": 3, "n": 4, "updates": [[0, 0, 2, 3, 10], [0, 0, 2, 3, -10]]},
            {"m": 4, "n": 4, "updates": [[0, 0, 3, 3, 1], [1, 1, 2, 2, -1]]},
            {"m": 3, "n": 3, "updates": [[0, 0, 0, 0, 1], [2, 2, 2, 2, 2], [0, 2, 0, 2, 3], [2, 0, 2, 0, 4]]},
            {"m": 5, "n": 5, "updates": [[1, 0, 3, 4, 5], [0, 1, 4, 3, -2], [2, 2, 2, 2, 10]]},
            {"m": 30, "n": 30, "updates": _rand_2d_updates(6901, 30, 30, 800, -50, 50)},
            {"m": 45, "n": 45, "updates": _rand_2d_updates(6902, 45, 45, 1200, -1000, 1000)},
        ],
    },
    {
        "slug": "70-minimum-number-of-k-consecutive-bit-flips",
        "title": "Minimum Number of K Consecutive Bit Flips",
        "difficulty": "Hard",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": (
            "You are given a binary array `nums` (containing only `0` and `1`) and an integer `k`.\n\n"
            "A **k-bit flip** chooses a contiguous subarray of length `k` from `nums` and simultaneously changes every `0` "
            "in that subarray to `1` and every `1` to `0`.\n\n"
            "Return the **minimum** number of k-bit flips required so that there are no `0`s in `nums`. If it is impossible, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is either 0 or 1",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Process indices greedily from left to right: the first remaining `0` at index `i` can only be fixed by starting a length-`k` flip at index `i`.",
            "Use a parity difference array `diff[n + 1]` and a running flip parity `curFlips`: starting a flip at `i` toggles `curFlips ^= 1` and schedules its end with `diff[i + k] ^= 1`.",
        ],
        "explanations": [
            "With k = 1, flip index 0 and index 2 individually for 2 flips.",
            "Flipping [0, 1] or [1, 2] cannot eliminate the single 0 at index 2 without creating another 0, so return -1.",
            "Flip subarrays starting at indices 0, 4, and 5 (3 flips total) to turn the entire array into 1s.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minKBitFlips",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        diff = [0] * (n + 1)
        cur_flip = 0
        ans = 0
        for i, v in enumerate(nums):
            cur_flip ^= diff[i]
            if (v ^ cur_flip) == 0:
                if i + k > n:
                    return -1
                ans += 1
                cur_flip ^= 1
                diff[i + k] ^= 1
        return ans""",
        "java": """        int n = nums.length;
        int[] diff = new int[n + 1];
        int curFlip = 0, ans = 0;
        for (int i = 0; i < n; i++) {
            curFlip ^= diff[i];
            if ((nums[i] ^ curFlip) == 0) {
                if (i + k > n) {
                    return -1;
                }
                ans++;
                curFlip ^= 1;
                diff[i + k] ^= 1;
            }
        }
        return ans;""",
        "brute": """        arr = list(nums)
        n = len(arr)
        ans = 0
        for i in range(n):
            if arr[i] == 0:
                if i + k > n:
                    return -1
                ans += 1
                for j in range(i, i + k):
                    arr[j] ^= 1
        return ans""",
        "visible": [
            {"nums": [0, 1, 0], "k": 1},
            {"nums": [1, 1, 0], "k": 2},
            {"nums": [0, 0, 0, 1, 0, 1, 1, 0], "k": 3},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [0], "k": 1},
            {"nums": [1, 1, 1, 1], "k": 2},
            {"nums": [0, 0, 0, 0], "k": 4},
            {"nums": [0, 1, 0, 1], "k": 4},
            {"nums": [0, 0, 0, 0, 0], "k": 2},
            {"nums": [0, 1, 0, 1, 0, 1], "k": 2},
            {"nums": _make_flippable_bin(7001, 1200, 17, 300), "k": 17},
            {"nums": _rand_bin(7002, 1500, 0.5), "k": 7},
        ],
    },
    {
        "slug": "71-number-of-flowers-in-full-bloom",
        "title": "Number of Flowers in Full Bloom",
        "difficulty": "Hard",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Amazon", "Apple"],
        "desc": (
            "You are given a 0-indexed 2D integer array `flowers` where `flowers[i] = [start_i, end_i]` means the `i`-th "
            "flower is in full bloom during the inclusive time interval `[start_i, end_i]`. You are also given a 0-indexed "
            "integer array `people` where `people[j]` is the time that the `j`-th person arrives to view the flowers.\n\n"
            "Return an integer array `answer` of the same length as `people`, where `answer[j]` is the number of flowers "
            "that are in full bloom at time `people[j]`."
        ),
        "cons": [
            "1 <= flowers.length <= 5 * 10^4",
            "1 <= people.length <= 5 * 10^4",
            "1 <= start_i <= end_i <= 10^9",
            "1 <= people[j] <= 10^9",
        ],
        "hints": [
            "A flower `[start, end]` is blooming at time `t` iff it started at or before `t` (`start <= t`) and has not finished before `t` (`end >= t`).",
            "Equivalently, the count at time `t` is `(# flowers with start <= t) - (# flowers with end < t)`, which you can answer in `O(log n)` per person after sorting `starts` and `ends` (or via a difference-array event sweep).",
        ],
        "explanations": [
            "At t=2 only [1,6] blooms (1); at t=3 [1,6] and [3,7] bloom (2); at t=7 [3,7] and [4,13] bloom (2); at t=11 [9,12] and [4,13] bloom (2).",
            "At t=3 both [1,10] and [3,3] bloom (2); at t=2 only [1,10] blooms (1).",
            "Only t=5 (covered by [5,8]) and t=12 (covered by [10,12]) have 1 blooming flower; all other arrival times see 0.",
        ],
        "time": "O((n + m) log n)",
        "space": "O(n)",
        "method": "fullBloomFlowers",
        "params": [("flowers", "int[][]"), ("people", "int[]")],
        "ret": "int[]",
        "py": """        starts = sorted(f[0] for f in flowers)
        ends = sorted(f[1] for f in flowers)
        return [bisect.bisect_right(starts, t) - bisect.bisect_left(ends, t) for t in people]""",
        "java": """        int n = flowers.length;
        int[] starts = new int[n];
        int[] ends = new int[n];
        for (int i = 0; i < n; i++) {
            starts[i] = flowers[i][0];
            ends[i] = flowers[i][1];
        }
        Arrays.sort(starts);
        Arrays.sort(ends);
        int[] ans = new int[people.length];
        for (int i = 0; i < people.length; i++) {
            int t = people[i];
            ans[i] = upperBound(starts, t) - lowerBound(ends, t);
        }
        return ans;""",
        "java_helpers": """
    private int upperBound(int[] arr, int target) {
        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] <= target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }

    private int lowerBound(int[] arr, int target) {
        int lo = 0, hi = arr.length;
        while (lo < hi) {
            int mid = (lo + hi) >>> 1;
            if (arr[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }""",
        "brute": """        return [sum(1 for s, e in flowers if s <= t <= e) for t in people]""",
        "visible": [
            {"flowers": [[1, 6], [3, 7], [9, 12], [4, 13]], "people": [2, 3, 7, 11]},
            {"flowers": [[1, 10], [3, 3]], "people": [3, 3, 2]},
            {"flowers": [[5, 8], [10, 12]], "people": [1, 5, 9, 12, 15]},
        ],
        "hidden": [
            {"flowers": [[1, 1]], "people": [1]},
            {"flowers": [[1, 1000000000]], "people": [1, 500000000, 1000000000]},
            {"flowers": [[2, 4], [4, 6], [6, 8]], "people": [1, 2, 4, 6, 8, 9]},
            {"flowers": [[5, 5], [5, 5], [5, 5]], "people": [4, 5, 6]},
            {"flowers": [[1, 5], [2, 6], [3, 7], [4, 8]], "people": [8, 4, 1, 5, 9]},
            {"flowers": [[10, 20], [10, 20], [15, 25]], "people": [9, 10, 15, 20, 21, 25, 26]},
            {"flowers": [[1, 2], [100, 200]], "people": [50, 50, 50]},
            {"flowers": _rand_intervals(7101, 600, 1, 1000), "people": _rand_ints(7102, 600, 1, 1000)},
            {"flowers": _rand_intervals(7103, 1200, 1, 1000000000), "people": _rand_ints(7104, 1000, 1, 1000000000)},
        ],
    },
    {
        "slug": "72-count-positions-on-street-with-required-brightness",
        "title": "Count Positions on Street With Required Brightness",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Amazon", "Google", "LinkedIn"],
        "desc": (
            "You are given an integer `n` representing positions `0, 1, ..., n - 1` along a street, a 2D array `lights` "
            "where `lights[i] = [position_i, range_i]` illuminates every valid street position in "
            "`[max(0, position_i - range_i), min(n - 1, position_i + range_i)]`, and an integer array `requirement` of length `n`.\n\n"
            "The brightness at position `p` is the number of lamps illuminating `p`. Return the number of positions "
            "`0 <= p < n` whose brightness is **at least** `requirement[p]`."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "0 <= lights.length <= 10^5",
            "0 <= position_i < n",
            "0 <= range_i <= n",
            "requirement.length == n",
            "0 <= requirement[i] <= 10^5",
        ],
        "hints": [
            "Clamp each lamp's interval to `[max(0, pos - range), min(n - 1, pos + range)]` and record `+1` at `left` and `-1` at `right + 1` in a difference array of length `n + 1`.",
            "Take a single prefix-sum pass from `0` to `n - 1` to obtain the exact brightness at each position and count how many satisfy `brightness >= requirement[i]`.",
        ],
        "explanations": [
            "The street brightness profile is [1, 3, 3, 2, 1]; positions 0, 1, 2, and 4 meet their requirements [0, 2, 1, 4, 1], giving 4.",
            "Position 0 has brightness 1, which is less than requirement[0] = 2, so 0 positions meet the requirement.",
            "The lamp at index 1 with range 4 clamps to [0, 3], illuminating all 4 positions to brightness 1 >= 1.",
        ],
        "time": "O(n + m)",
        "space": "O(n)",
        "method": "meetRequirement",
        "params": [("n", "int"), ("lights", "int[][]"), ("requirement", "int[]")],
        "ret": "int",
        "py": """        diff = [0] * (n + 1)
        for pos, rng in lights:
            l = pos - rng if pos - rng > 0 else 0
            r = pos + rng if pos + rng < n - 1 else n - 1
            diff[l] += 1
            diff[r + 1] -= 1
        bright = 0
        ans = 0
        for i in range(n):
            bright += diff[i]
            if bright >= requirement[i]:
                ans += 1
        return ans""",
        "java": """        int[] diff = new int[n + 1];
        for (int[] light : lights) {
            int l = Math.max(0, light[0] - light[1]);
            int r = Math.min(n - 1, light[0] + light[1]);
            diff[l]++;
            diff[r + 1]--;
        }
        int bright = 0, ans = 0;
        for (int i = 0; i < n; i++) {
            bright += diff[i];
            if (bright >= requirement[i]) {
                ans++;
            }
        }
        return ans;""",
        "brute": """        bright = [0] * n
        for pos, rng in lights:
            for i in range(max(0, pos - rng), min(n - 1, pos + rng) + 1):
                bright[i] += 1
        return sum(1 for i in range(n) if bright[i] >= requirement[i])""",
        "visible": [
            {"n": 5, "lights": [[0, 1], [2, 1], [3, 2]], "requirement": [0, 2, 1, 4, 1]},
            {"n": 1, "lights": [[0, 1]], "requirement": [2]},
            {"n": 4, "lights": [[1, 4]], "requirement": [1, 1, 1, 1]},
        ],
        "hidden": [
            {"n": 3, "lights": [], "requirement": [0, 1, 0]},
            {"n": 1, "lights": [[0, 0]], "requirement": [1]},
            {"n": 5, "lights": [[0, 0], [4, 0]], "requirement": [1, 1, 0, 1, 1]},
            {"n": 6, "lights": [[2, 2], [2, 2], [2, 2]], "requirement": [3, 3, 3, 3, 3, 0]},
            {"n": 4, "lights": [[0, 4], [3, 4]], "requirement": [2, 2, 2, 2]},
            {"n": 5, "lights": [[2, 0], [2, 1], [2, 2]], "requirement": [1, 2, 3, 2, 1]},
            {"n": 6, "lights": [[0, 2], [5, 2]], "requirement": [1, 1, 2, 2, 1, 1]},
            {"n": 800, "lights": _rand_lights(7201, 600, 0, 799, 100), "requirement": _rand_ints(7202, 800, 0, 150)},
            {"n": 1500, "lights": _rand_lights(7203, 1000, 0, 1499, 250), "requirement": _rand_ints(7204, 1500, 0, 300)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(44, 73))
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

    print(f"Generated {len(TASKS)} prefix-sums problems (44-72) cleanly.")


if __name__ == "__main__":
    main()
