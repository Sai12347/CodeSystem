#!/usr/bin/env python3
"""Generate monotonic-stack problems 72-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "monotonic-stack"

ALLOWED_SUBTOPICS = {
    "Next Greater Element",
    "Histogram Area",
    "Sliding Window Max",
    "Stock Span",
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


def _rng_distinct_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return r.sample(range(lo, hi + 1), n)


def _rng_grid(seed: int, m: int, n: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(lo, hi) for _ in range(n)] for _ in range(m)]


def _rng_cars(seed: int, n: int, max_step: int = 20, max_speed: int = 50) -> list[list[int]]:
    r = random.Random(seed)
    pos = 0
    cars = []
    for _ in range(n):
        pos += r.randint(1, max_step)
        spd = r.randint(1, max_speed)
        cars.append([pos, spd])
    return cars


def _rng_books(seed: int, n: int, max_val: int, zero_prob: float = 0.08) -> list[int]:
    r = random.Random(seed)
    out = []
    for _ in range(n):
        if r.random() < zero_prob:
            out.append(0)
        else:
            out.append(r.randint(1, max_val))
    return out


TASKS = [
    # 72
    {
        "slug": "72-max-pair-sum-within-distance-k",
        "title": "Maximum Pair Sum Within Distance K",
        "difficulty": "Easy",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "You are given an integer array `nums` of length `n >= 2` and a positive integer `k`. Return the maximum possible sum `nums[i] + nums[j]` over all pairs of indices `(i, j)` satisfying `0 <= i < j < n` and `1 <= j - i <= k` as a 64-bit integer.",
        "cons": [
            "2 <= nums.length <= 10^5",
            "-2 * 10^9 <= nums[i] <= 2 * 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "For a fixed right endpoint `j`, maximizing `nums[i] + nums[j]` over `max(0, j - k) <= i <= j - 1` reduces to knowing the maximum value of `nums[i]` in the preceding window of length `k`.",
            "Maintain a decreasing monotonic deque of candidate left indices `i`: evict indices `< j - k` from the front, query the front for the best `nums[i]`, then pop smaller-or-equal values from the back before appending `j`.",
        ],
        "explanations": [
            "With k = 2, the best valid pair is (0, 2) with nums[0] + nums[2] = 4 + 5 = 9 (distance 2 <= 2).",
            "With k = 1, only adjacent pairs are allowed; nums[2] + nums[3] = 8 + 7 = 15 is maximum.",
            "All values are negative; with k = 2, choosing indices (1, 3) gives (-2) + (-1) = -3.",
        ],
        "time": "O(n)",
        "space": "O(min(n, k))",
        "method": "maxPairSumWithinK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        dq = deque([0])
        ans = -10**30
        for j in range(1, len(nums)):
            while dq and dq[0] < j - k:
                dq.popleft()
            cand = nums[dq[0]] + nums[j]
            if cand > ans:
                ans = cand
            while dq and nums[dq[-1]] <= nums[j]:
                dq.pop()
            dq.append(j)
        return ans""",
        "java": """        int n = nums.length;
        int[] dq = new int[n];
        int head = 0, tail = 0;
        dq[tail++] = 0;
        long ans = Long.MIN_VALUE;
        for (int j = 1; j < n; j++) {
            while (head < tail && dq[head] < j - k) {
                head++;
            }
            long cand = (long) nums[dq[head]] + (long) nums[j];
            if (cand > ans) {
                ans = cand;
            }
            while (head < tail && nums[dq[tail - 1]] <= nums[j]) {
                tail--;
            }
            dq[tail++] = j;
        }
        return ans;""",
        "brute": """        n = len(nums)
        if n <= 600:
            ans = -10**30
            for j in range(1, n):
                lo = max(0, j - k)
                for i in range(lo, j):
                    s = nums[i] + nums[j]
                    if s > ans:
                        ans = s
            return ans
        heap = [(-nums[0], 0)]
        ans = -10**30
        for j in range(1, n):
            while heap[0][1] < j - k:
                heapq.heappop(heap)
            cand = -heap[0][0] + nums[j]
            if cand > ans:
                ans = cand
            heapq.heappush(heap, (-nums[j], j))
        return ans""",
        "visible": [
            {"nums": [4, -1, 5, 2, 1], "k": 2},
            {"nums": [1, 3, 8, 7, 2], "k": 1},
            {"nums": [-5, -2, -8, -1, -4], "k": 2},
        ],
        "hidden": [
            {"nums": [10, 20], "k": 1},
            {"nums": [5, 5, 5, 5, 5], "k": 3},
            {"nums": [1500000000, -100, 1500000000], "k": 2},
            {"nums": [-2000000000, -2000000000], "k": 1},
            {"nums": [10, 1, 2, 3, 4, 10], "k": 100},
            {"nums": [1, 2, 3, 4, 5, 6, 7], "k": 3},
            {"nums": [7, 6, 5, 4, 3, 2, 1], "k": 2},
            {"nums": _rng_ints(7201, 1500, -1000000, 1000000), "k": 50},
            {"nums": _rng_ints(7202, 2500, -2000000000, 2000000000), "k": 250},
        ],
    },
    # 73
    {
        "slug": "73-minimum-coins-for-fruits",
        "title": "Minimum Number of Coins for Fruits",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "leetcode": 2944,
        "desc": "You are given a 0-indexed integer array `prices` of length `n`, where `prices[i]` is the number of coins needed to purchase the `(i + 1)`-th fruit (1-indexed). Purchasing the `k`-th fruit (`1 <= k <= n`) allows you to take the next `k` fruits — fruits `k + 1` through `min(n, 2 * k)` — for free. Even if a fruit is available for free, you may still choose to purchase it to receive its own free-fruit offer. Return the minimum total number of coins required to acquire all `n` fruits.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^4",
        ],
        "hints": [
            "Define `dp[i]` (1-indexed, for `1 <= i <= n + 1`) as the minimum coins needed to acquire fruits `i..n` assuming fruit `i` is purchased, with base case `dp[n + 1] = 0`. Purchasing fruit `i` covers up to fruit `2 * i`, so `dp[i] = prices[i - 1] + min(dp[j] for i + 1 <= j <= min(n + 1, 2 * i + 1))`.",
            "Compute `dp[i]` from `i = n` down to `1`: as `i` decreases, the window `[i + 1, min(n + 1, 2 * i + 1)]` slides monotonically to the left, so an increasing monotonic deque maintains the window minimum in `O(1)` amortized time per step.",
        ],
        "explanations": [
            "Purchase fruit 1 (cost 3, gets fruit 2 free) and purchase fruit 2 (cost 1, gets fruit 3 free) for a total of 4 coins.",
            "Purchase fruit 1 (cost 1, gets fruit 2 free), skip fruit 2, and purchase fruit 3 (cost 1, gets fruit 4 free) for a total of 2 coins.",
            "Purchase fruit 1 (cost 5, gets fruit 2 free), skip fruit 2, and purchase fruit 3 (cost 1, gets fruits 4 and 5 free) for a minimum total of 6 coins.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minimumCoins",
        "params": [("prices", "int[]")],
        "ret": "int",
        "py": """        n = len(prices)
        dp = [0] * (n + 2)
        dq = deque([n + 1])
        for i in range(n, 0, -1):
            limit = 2 * i + 1
            while dq and dq[0] > limit:
                dq.popleft()
            dp[i] = prices[i - 1] + dp[dq[0]]
            while dq and dp[dq[-1]] >= dp[i]:
                dq.pop()
            dq.append(i)
        return dp[1]""",
        "java": """        int n = prices.length;
        int[] dp = new int[n + 2];
        int[] dq = new int[n + 2];
        int head = 0, tail = 0;
        dq[tail++] = n + 1;
        for (int i = n; i >= 1; i--) {
            int limit = 2 * i + 1;
            while (head < tail && dq[head] > limit) {
                head++;
            }
            dp[i] = prices[i - 1] + dp[dq[head]];
            while (head < tail && dp[dq[tail - 1]] >= dp[i]) {
                tail--;
            }
            dq[tail++] = i;
        }
        return dp[1];""",
        "brute": """        n = len(prices)
        dp = [0] * (n + 2)
        if n <= 600:
            for i in range(n, 0, -1):
                hi = min(n + 1, 2 * i + 1)
                dp[i] = prices[i - 1] + min(dp[j] for j in range(i + 1, hi + 1))
            return dp[1]
        heap = [(0, n + 1)]
        for i in range(n, 0, -1):
            limit = 2 * i + 1
            while heap[0][1] > limit:
                heapq.heappop(heap)
            dp[i] = prices[i - 1] + heap[0][0]
            heapq.heappush(heap, (dp[i], i))
        return dp[1]""",
        "visible": [
            {"prices": [3, 1, 2]},
            {"prices": [1, 10, 1, 1]},
            {"prices": [5, 2, 1, 10, 10]},
        ],
        "hidden": [
            {"prices": [7]},
            {"prices": [4, 9]},
            {"prices": [10, 10, 10, 10, 10, 10]},
            {"prices": [1, 2, 3, 4, 5, 6, 7, 8]},
            {"prices": [8, 7, 6, 5, 4, 3, 2, 1]},
            {"prices": [26, 18, 6, 12, 49, 7, 45, 45]},
            {"prices": [10000, 1, 10000, 10000, 1, 10000, 10000, 10000, 10000]},
            {"prices": _rng_ints(7301, 500, 1, 10000)},
            {"prices": _rng_ints(7302, 2500, 1, 10000)},
        ],
    },
    # 74
    {
        "slug": "74-circular-sliding-window-maximum",
        "title": "Circular Sliding Window Maximum",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Meta", "Uber", "Microsoft"],
        "desc": "You are given a circular integer array `nums` of length `n` and an integer `k` (`1 <= k <= n`). Return an integer array `res` of length `n` where `res[i]` is the maximum element among the `k` consecutive elements starting at index `i` and wrapping around to the beginning of `nums`: `nums[i], nums[(i + 1) % n], ..., nums[(i + k - 1) % n]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "Unroll the circular array conceptually to length `n + k - 1` by reading `nums[idx % n]` for `0 <= idx < n + k - 1`.",
            "Run the standard decreasing monotonic deque over these `n + k - 1` virtual indices: once `idx >= k - 1`, the deque front gives `res[idx - k + 1]` in `O(1)` amortized time.",
        ],
        "explanations": [
            "Windows of size 3 are [1,3,-1]->3, [3,-1,5]->5, [-1,5,1]->5, [5,1,3]->5.",
            "With k = 1, every window is a single element, so the result equals nums itself.",
            "With k = n = 4, every circular window contains the entire array, so every entry equals the global maximum 9.",
        ],
        "time": "O(n)",
        "space": "O(k)",
        "method": "circularMaxSlidingWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [0] * n
        dq = deque()
        for idx in range(n + k - 1):
            val = nums[idx % n]
            while dq and nums[dq[-1] % n] <= val:
                dq.pop()
            dq.append(idx)
            if dq[0] <= idx - k:
                dq.popleft()
            if idx >= k - 1:
                res[idx - k + 1] = nums[dq[0] % n]
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        int total = n + k - 1;
        int[] dq = new int[total];
        int head = 0, tail = 0;
        for (int idx = 0; idx < total; idx++) {
            int val = nums[idx % n];
            while (head < tail && nums[dq[tail - 1] % n] <= val) {
                tail--;
            }
            dq[tail++] = idx;
            if (dq[head] <= idx - k) {
                head++;
            }
            if (idx >= k - 1) {
                res[idx - k + 1] = nums[dq[head] % n];
            }
        }
        return res;""",
        "brute": """        n = len(nums)
        if n <= 500:
            return [max(nums[(i + j) % n] for j in range(k)) for i in range(n)]
        res = [0] * n
        heap = []
        for idx in range(n + k - 1):
            heapq.heappush(heap, (-nums[idx % n], idx))
            while heap[0][1] <= idx - k:
                heapq.heappop(heap)
            if idx >= k - 1:
                res[idx - k + 1] = -heap[0][0]
        return res""",
        "visible": [
            {"nums": [1, 3, -1, 5], "k": 3},
            {"nums": [4, -2, 7], "k": 1},
            {"nums": [2, 9, 4, 1], "k": 4},
        ],
        "hidden": [
            {"nums": [-42], "k": 1},
            {"nums": [5, 5, 5, 5, 5], "k": 3},
            {"nums": [-1000000000, -500000000, -999999999, -1], "k": 2},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 3},
            {"nums": [6, 5, 4, 3, 2, 1], "k": 3},
            {"nums": [10, 1, 1, 1, 1, 1, 10], "k": 2},
            {"nums": [1000000000, -1000000000, 0, 1000000000, -1000000000], "k": 2},
            {"nums": _rng_ints(7401, 1500, -100000, 100000), "k": 75},
            {"nums": _rng_ints(7402, 2500, -1000000000, 1000000000), "k": 400},
        ],
    },
    # 75
    {
        "slug": "75-submatrix-sliding-window-maximum",
        "title": "2D Sliding Window Maximum",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": "You are given an `m x n` integer matrix `grid` and an integer `k` (`1 <= k <= min(m, n)`). Return an `(m - k + 1) x (n - k + 1)` integer matrix `res` where `res[r][c]` is the maximum value inside the `k x k` submatrix whose top-left corner is at `(r, c)` (covering rows `r..r + k - 1` and columns `c..c + k - 1`).",
        "cons": [
            "1 <= grid.length, grid[0].length <= 500",
            "1 <= k <= min(grid.length, grid[0].length)",
            "-10^9 <= grid[r][c] <= 10^9",
        ],
        "hints": [
            "The maximum over a 2D `k x k` rectangle decomposes into two 1D passes: first take the horizontal sliding-window maximum of width `k` in every row, producing an `m x (n - k + 1)` intermediate matrix.",
            "Next, take the vertical sliding-window maximum of height `k` down every column of that intermediate matrix using a decreasing monotonic deque; total time is `O(m * n)`.",
        ],
        "explanations": [
            "The four 2x2 submatrices have maximums 5, 6 (top row) and 8, 9 (bottom row).",
            "With k = 1, each 1x1 submatrix is the cell itself.",
            "With k = 2 on a 2x3 grid, the two 2x2 windows yield max(-1,-5,-2,-3)=-1 and max(-5,-4,-3,-6)=-3.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "maxSubmatrixWindow",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int[][]",
        "py": """        m = len(grid)
        n = len(grid[0])
        cols = n - k + 1
        rows = m - k + 1
        row_max = [[0] * cols for _ in range(m)]
        for r in range(m):
            row = grid[r]
            dq = deque()
            for c in range(n):
                val = row[c]
                while dq and row[dq[-1]] <= val:
                    dq.pop()
                dq.append(c)
                if dq[0] <= c - k:
                    dq.popleft()
                if c >= k - 1:
                    row_max[r][c - k + 1] = row[dq[0]]
        res = [[0] * cols for _ in range(rows)]
        for c in range(cols):
            dq = deque()
            for r in range(m):
                val = row_max[r][c]
                while dq and row_max[dq[-1]][c] <= val:
                    dq.pop()
                dq.append(r)
                if dq[0] <= r - k:
                    dq.popleft()
                if r >= k - 1:
                    res[r - k + 1][c] = row_max[dq[0]][c]
        return res""",
        "java": """        int m = grid.length;
        int n = grid[0].length;
        int cols = n - k + 1;
        int rows = m - k + 1;
        int[][] rowMax = new int[m][cols];
        int[] dq = new int[Math.max(m, n)];
        for (int r = 0; r < m; r++) {
            int[] row = grid[r];
            int head = 0, tail = 0;
            for (int c = 0; c < n; c++) {
                int val = row[c];
                while (head < tail && row[dq[tail - 1]] <= val) {
                    tail--;
                }
                dq[tail++] = c;
                if (dq[head] <= c - k) {
                    head++;
                }
                if (c >= k - 1) {
                    rowMax[r][c - k + 1] = row[dq[head]];
                }
            }
        }
        int[][] res = new int[rows][cols];
        for (int c = 0; c < cols; c++) {
            int head = 0, tail = 0;
            for (int r = 0; r < m; r++) {
                int val = rowMax[r][c];
                while (head < tail && rowMax[dq[tail - 1]][c] <= val) {
                    tail--;
                }
                dq[tail++] = r;
                if (dq[head] <= r - k) {
                    head++;
                }
                if (r >= k - 1) {
                    res[r - k + 1][c] = rowMax[dq[head]][c];
                }
            }
        }
        return res;""",
        "brute": """        m = len(grid)
        n = len(grid[0])
        rows = m - k + 1
        cols = n - k + 1
        res = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                best = -10**18
                for dr in range(k):
                    row = grid[r + dr]
                    for dc in range(k):
                        v = row[c + dc]
                        if v > best:
                            best = v
                res[r][c] = best
        return res""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[3, -1], [2, 4]], "k": 1},
            {"grid": [[-1, -5, -4], [-2, -3, -6]], "k": 2},
        ],
        "hidden": [
            {"grid": [[99]], "k": 1},
            {"grid": [[5, 5, 5], [5, 5, 5], [5, 5, 5]], "k": 2},
            {"grid": [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], "k": 4},
            {"grid": [[1000000000, -1000000000], [-1000000000, 0], [500000000, -500000000]], "k": 2},
            {"grid": [[9, 8, 7, 6, 5]], "k": 1},
            {"grid": [[1], [5], [2], [8], [3]], "k": 1},
            {"grid": [[1, 9, 1, 2], [2, 1, 8, 1], [7, 2, 1, 3], [1, 6, 2, 1]], "k": 3},
            {"grid": _rng_grid(7501, 30, 35, -10000, 10000), "k": 7},
            {"grid": _rng_grid(7502, 50, 50, -1000000000, 1000000000), "k": 12},
        ],
    },
    # 76
    {
        "slug": "76-submatrix-sliding-window-minimum",
        "title": "2D Sliding Window Minimum",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Adobe"],
        "desc": "You are given an `m x n` integer matrix `grid` and an integer `k` (`1 <= k <= min(m, n)`). Return an `(m - k + 1) x (n - k + 1)` integer matrix `res` where `res[r][c]` is the minimum value inside the `k x k` submatrix whose top-left corner is at `(r, c)` (covering rows `r..r + k - 1` and columns `c..c + k - 1`).",
        "cons": [
            "1 <= grid.length, grid[0].length <= 500",
            "1 <= k <= min(grid.length, grid[0].length)",
            "-10^9 <= grid[r][c] <= 10^9",
        ],
        "hints": [
            "Factor the 2D `k x k` minimum into two independent 1D passes: first compute the horizontal sliding-window minimum of width `k` for each row.",
            "Then run a vertical sliding-window minimum of height `k` down each column of the intermediate table using an increasing monotonic deque in `O(m * n)` total time.",
        ],
        "explanations": [
            "The four 2x2 submatrices have minimums 1, 2 (top row) and 4, 5 (bottom row).",
            "With k = 1, every 1x1 submatrix equals the original cell.",
            "With k = 2 on a 2x3 grid, the two 2x2 windows have minimums -5 and -6.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "minSubmatrixWindow",
        "params": [("grid", "int[][]"), ("k", "int")],
        "ret": "int[][]",
        "py": """        m = len(grid)
        n = len(grid[0])
        cols = n - k + 1
        rows = m - k + 1
        row_min = [[0] * cols for _ in range(m)]
        for r in range(m):
            row = grid[r]
            dq = deque()
            for c in range(n):
                val = row[c]
                while dq and row[dq[-1]] >= val:
                    dq.pop()
                dq.append(c)
                if dq[0] <= c - k:
                    dq.popleft()
                if c >= k - 1:
                    row_min[r][c - k + 1] = row[dq[0]]
        res = [[0] * cols for _ in range(rows)]
        for c in range(cols):
            dq = deque()
            for r in range(m):
                val = row_min[r][c]
                while dq and row_min[dq[-1]][c] >= val:
                    dq.pop()
                dq.append(r)
                if dq[0] <= r - k:
                    dq.popleft()
                if r >= k - 1:
                    res[r - k + 1][c] = row_min[dq[0]][c]
        return res""",
        "java": """        int m = grid.length;
        int n = grid[0].length;
        int cols = n - k + 1;
        int rows = m - k + 1;
        int[][] rowMin = new int[m][cols];
        int[] dq = new int[Math.max(m, n)];
        for (int r = 0; r < m; r++) {
            int[] row = grid[r];
            int head = 0, tail = 0;
            for (int c = 0; c < n; c++) {
                int val = row[c];
                while (head < tail && row[dq[tail - 1]] >= val) {
                    tail--;
                }
                dq[tail++] = c;
                if (dq[head] <= c - k) {
                    head++;
                }
                if (c >= k - 1) {
                    rowMin[r][c - k + 1] = row[dq[head]];
                }
            }
        }
        int[][] res = new int[rows][cols];
        for (int c = 0; c < cols; c++) {
            int head = 0, tail = 0;
            for (int r = 0; r < m; r++) {
                int val = rowMin[r][c];
                while (head < tail && rowMin[dq[tail - 1]][c] >= val) {
                    tail--;
                }
                dq[tail++] = r;
                if (dq[head] <= r - k) {
                    head++;
                }
                if (r >= k - 1) {
                    res[r - k + 1][c] = rowMin[dq[head]][c];
                }
            }
        }
        return res;""",
        "brute": """        m = len(grid)
        n = len(grid[0])
        rows = m - k + 1
        cols = n - k + 1
        res = [[0] * cols for _ in range(rows)]
        for r in range(rows):
            for c in range(cols):
                best = 10**18
                for dr in range(k):
                    row = grid[r + dr]
                    for dc in range(k):
                        v = row[c + dc]
                        if v < best:
                            best = v
                res[r][c] = best
        return res""",
        "visible": [
            {"grid": [[1, 2, 3], [4, 5, 6], [7, 8, 9]], "k": 2},
            {"grid": [[3, -1], [2, 4]], "k": 1},
            {"grid": [[-1, -5, -4], [-2, -3, -6]], "k": 2},
        ],
        "hidden": [
            {"grid": [[-77]], "k": 1},
            {"grid": [[4, 4, 4], [4, 4, 4], [4, 4, 4]], "k": 2},
            {"grid": [[16, 15, 14, 13], [12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]], "k": 4},
            {"grid": [[1000000000, -1000000000], [500000000, 0], [-500000000, 1000000000]], "k": 2},
            {"grid": [[2, 7, 1, 8, 3]], "k": 1},
            {"grid": [[9], [2], [6], [1], [5]], "k": 1},
            {"grid": [[9, 1, 9, 8], [8, 9, 2, 9], [3, 8, 9, 7], [9, 4, 8, 9]], "k": 3},
            {"grid": _rng_grid(7601, 30, 35, -10000, 10000), "k": 7},
            {"grid": _rng_grid(7602, 50, 50, -1000000000, 1000000000), "k": 12},
        ],
    },
    # 77
    {
        "slug": "77-batch-stock-span",
        "title": "Stock Span Array",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Goldman Sachs", "Bloomberg", "Microsoft", "Google"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. Return an integer array `span` of the same length where `span[i]` is the maximum number of consecutive days ending at day `i` (including day `i` and moving backward) during which the stock price was less than or equal to `prices[i]`.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "For each day `i`, its span ends just after the nearest earlier day `j < i` whose price is strictly greater than `prices[i]` (so `span[i] = i - j`, or `i + 1` if no such `j` exists).",
            "Maintain a strictly decreasing monotonic stack of indices: before pushing `i`, pop all indices whose price is `<= prices[i]`.",
        ],
        "explanations": [
            "On day 5 (75), prices [60, 70, 60, 75] are all <= 75, giving span 4; on day 6 (85), [80, 60, 70, 60, 75, 85] gives span 6.",
            "Every day's price is strictly higher than all previous days, so spans are [1, 2, 3, 4, 5].",
            "Prices are strictly decreasing, so every day only includes itself with span 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "stockSpans",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        n = len(prices)
        span = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] <= p:
                st.pop()
            span[i] = i - st[-1] if st else i + 1
            st.append(i)
        return span""",
        "java": """        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            span[i] = top > 0 ? i - st[top - 1] : i + 1;
            st[top++] = i;
        }
        return span;""",
        "brute": """        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] <= p:
                j -= 1
            span[i] = i - j
        return span""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [10, 20, 30, 40, 50]},
            {"prices": [50, 40, 30, 20, 10]},
        ],
        "hidden": [
            {"prices": [42]},
            {"prices": [5, 5, 5, 5, 5]},
            {"prices": [1, 1000000000, 1, 1000000000]},
            {"prices": [31, 41, 48, 59, 79]},
            {"prices": [90, 80, 80, 70, 80, 90, 95]},
            {"prices": [10, 4, 5, 90, 120, 80]},
            {"prices": [50, 50, 40, 60, 60, 30, 60]},
            {"prices": _rng_ints(7701, 1000, 1, 500)},
            {"prices": _rng_ints(7702, 2000, 1, 1000000000)},
        ],
    },
    # 78
    {
        "slug": "78-forward-stock-span",
        "title": "Forward Stock Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Goldman Sachs", "Bloomberg", "Amazon", "Microsoft"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. Return an integer array `span` of the same length where `span[i]` is the maximum number of consecutive days starting at day `i` (including day `i` and moving forward) during which the stock price remains less than or equal to `prices[i]`.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "For each day `i`, its forward span extends up to (but not including) the nearest future day `j > i` whose price is strictly greater than `prices[i]`.",
            "Scan from right to left (`i = n - 1` down to `0`) with a strictly decreasing monotonic stack of indices, popping indices with price `<= prices[i]`.",
        ],
        "explanations": [
            "Day 0 (100) dominates all 7 days; day 1 (80) dominates [80, 60, 70, 60, 75] before 85 stops it, giving span 5.",
            "Prices strictly increase, so every day is immediately followed by a higher price and has forward span 1.",
            "Prices strictly decrease, so day i dominates all remaining n - i days: [5, 4, 3, 2, 1].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "forwardStockSpans",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        n = len(prices)
        span = [0] * n
        st = []
        for i in range(n - 1, -1, -1):
            p = prices[i]
            while st and prices[st[-1]] <= p:
                st.pop()
            span[i] = st[-1] - i if st else n - i
            st.append(i)
        return span""",
        "java": """        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            span[i] = top > 0 ? st[top - 1] - i : n - i;
            st[top++] = i;
        }
        return span;""",
        "brute": """        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i
            while j < n and prices[j] <= p:
                j += 1
            span[i] = j - i
        return span""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [10, 20, 30, 40, 50]},
            {"prices": [50, 40, 30, 20, 10]},
        ],
        "hidden": [
            {"prices": [99]},
            {"prices": [7, 7, 7, 7, 7]},
            {"prices": [1000000000, 1, 1000000000, 1]},
            {"prices": [60, 60, 70, 50, 50, 80]},
            {"prices": [10, 5, 8, 6, 9, 3, 12]},
            {"prices": [5, 4, 5, 4, 5, 4]},
            {"prices": [100, 99, 98, 99, 100]},
            {"prices": _rng_ints(7801, 1000, 1, 500)},
            {"prices": _rng_ints(7802, 2000, 1, 1000000000)},
        ],
    },
    # 79
    {
        "slug": "79-strict-stock-span",
        "title": "Strict Stock Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Goldman Sachs", "Bloomberg", "Amazon", "Adobe"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. Return an integer array `span` of the same length where `span[i]` equals `1` plus the maximum number of consecutive days immediately preceding day `i` whose stock price was strictly less than `prices[i]`. Equal prices do not extend the span.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "Unlike the standard stock span, equal prices stop the backward scan, so you need the nearest earlier index `j < i` with `prices[j] >= prices[i]`.",
            "Maintain a non-increasing monotonic stack of indices, popping only while `prices[st[-1]] < prices[i]`.",
        ],
        "explanations": [
            "Equal prices block extension: day 1 (5) cannot include day 0 (5), so [5, 5, 10, 10] produces [1, 1, 3, 1].",
            "Day 4 (60) stops at day 2 (60), giving span 2 instead of 3; day 6 (85) spans back to day 0 (100), giving span 6.",
            "Strictly increasing prices allow every day to extend all the way to day 0: [1, 2, 3, 4].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "strictStockSpans",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        n = len(prices)
        span = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] < p:
                st.pop()
            span[i] = i - st[-1] if st else i + 1
            st.append(i)
        return span""",
        "java": """        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] < p) {
                top--;
            }
            span[i] = top > 0 ? i - st[top - 1] : i + 1;
            st[top++] = i;
        }
        return span;""",
        "brute": """        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i - 1
            while j >= 0 and prices[j] < p:
                j -= 1
            span[i] = i - j
        return span""",
        "visible": [
            {"prices": [5, 5, 10, 10]},
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"prices": [12]},
            {"prices": [8, 8, 8, 8, 8, 8]},
            {"prices": [50, 40, 30, 20, 10]},
            {"prices": [10, 5, 5, 10, 5, 11]},
            {"prices": [1, 1000000000, 1000000000, 1, 1000000000]},
            {"prices": [3, 1, 2, 3, 1, 2, 4]},
            {"prices": [20, 10, 15, 15, 16, 20]},
            {"prices": _rng_ints(7901, 1000, 1, 50)},
            {"prices": _rng_ints(7902, 2000, 1, 1000000000)},
        ],
    },
    # 80
    {
        "slug": "80-minimum-price-span",
        "title": "Minimum Price Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Goldman Sachs", "Bloomberg", "Amazon", "Uber"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. Return an integer array `span` of the same length where `span[i]` is the maximum number of consecutive days ending at day `i` (including day `i` and moving backward) during which the stock price was greater than or equal to `prices[i]`.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "A day `i` is the minimum over consecutive preceding days back to (but not including) the nearest earlier day `j < i` with `prices[j] < prices[i]`.",
            "Maintain a strictly increasing monotonic stack of indices, popping any index with `prices[st[-1]] >= prices[i]`.",
        ],
        "explanations": [
            "Day 2 (60) is <= [100, 80, 60] (span 3); day 4 (60) is <= [100, 80, 60, 70, 60] (span 5).",
            "Prices strictly decrease, so each day is a new minimum and spans all preceding days: [1, 2, 3, 4, 5].",
            "Prices strictly increase, so every preceding day is strictly smaller and every span is 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minPriceSpans",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        n = len(prices)
        span = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] >= p:
                st.pop()
            span[i] = i - st[-1] if st else i + 1
            st.append(i)
        return span""",
        "java": """        int n = prices.length;
        int[] span = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] >= p) {
                top--;
            }
            span[i] = top > 0 ? i - st[top - 1] : i + 1;
            st[top++] = i;
        }
        return span;""",
        "brute": """        n = len(prices)
        span = [0] * n
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] >= p:
                j -= 1
            span[i] = i - j
        return span""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 50]},
            {"prices": [50, 40, 30, 20, 10]},
            {"prices": [10, 20, 30, 40, 50]},
        ],
        "hidden": [
            {"prices": [1]},
            {"prices": [9, 9, 9, 9, 9]},
            {"prices": [1000000000, 1, 1000000000, 1]},
            {"prices": [5, 10, 5, 10, 4]},
            {"prices": [30, 20, 25, 20, 15, 25, 15]},
            {"prices": [10, 20, 15, 10, 5]},
            {"prices": [100, 100, 50, 60, 50, 40]},
            {"prices": _rng_ints(8001, 1000, 1, 500)},
            {"prices": _rng_ints(8002, 2000, 1, 1000000000)},
        ],
    },
    # 81
    {
        "slug": "81-buildings-with-an-ocean-view",
        "title": "Buildings With an Ocean View",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Apple"],
        "leetcode": 1762,
        "desc": "There are `n` buildings in a line represented by an integer array `heights` of length `n`. The ocean is located to the right of the buildings. A building at index `i` has an ocean view if every building to its right is strictly shorter than it (`heights[i] > heights[j]` for all `j > i`). Return an integer array containing the indices of all buildings with an ocean view, sorted in ascending order.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Maintain a strictly decreasing monotonic stack of building indices while scanning left to right: whenever `heights[i] >= heights[st[-1]]`, building `st[-1]` is blocked by building `i` and must be popped.",
            "After processing all buildings, the indices remaining in the stack are precisely those with an ocean view, already sorted in ascending order.",
        ],
        "explanations": [
            "Building 1 (height 2) is blocked by building 2 (height 3); buildings 0, 2, and 3 see the ocean.",
            "Heights are strictly decreasing, so every building [0, 1, 2, 3] has an ocean view.",
            "Equal heights block earlier buildings; only the rightmost building (index 3) has an ocean view.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "findBuildings",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] <= h:
                st.pop()
            st.append(i)
        return st""",
        "java": """        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] <= h) {
                top--;
            }
            st[top++] = i;
        }
        return Arrays.copyOf(st, top);""",
        "brute": """        n = len(heights)
        if n <= 600:
            return [i for i in range(n) if all(heights[i] > heights[j] for j in range(i + 1, n))]
        res = []
        max_r = -1
        for i in range(n - 1, -1, -1):
            if heights[i] > max_r:
                res.append(i)
                max_r = heights[i]
        res.reverse()
        return res""",
        "visible": [
            {"heights": [4, 2, 3, 1]},
            {"heights": [4, 3, 2, 1]},
            {"heights": [2, 2, 2, 2]},
        ],
        "hidden": [
            {"heights": [10]},
            {"heights": [1, 3, 2, 4]},
            {"heights": [1, 2, 3, 4, 5]},
            {"heights": [10, 5, 8, 8, 3, 2, 2, 1]},
            {"heights": [1000000000, 999999999, 1000000000, 1]},
            {"heights": [5, 1, 2, 3, 4]},
            {"heights": [6, 5, 6, 4, 5, 3, 4, 2]},
            {"heights": _rng_ints(8101, 1500, 1, 10000)},
            {"heights": _rng_ints(8102, 2500, 1, 1000000000)},
        ],
    },
    # 82
    {
        "slug": "82-buildings-with-a-sunrise-view",
        "title": "Buildings With a Sunrise View",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Meta", "Google", "Amazon", "Salesforce"],
        "desc": "There are `n` buildings in a line represented by an integer array `heights` of length `n`. The sunrise is located to the left of the buildings. A building at index `i` has a sunrise view if every building to its left is strictly shorter than it (`heights[i] > heights[j]` for all `0 <= j < i`). Return an integer array containing the indices of all buildings with a sunrise view, sorted in ascending order.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "A building at index `i` sees the sunrise if and only if `heights[i]` is strictly greater than the maximum height among all buildings `0..i - 1`.",
            "Maintain a strictly increasing monotonic stack of indices while scanning left to right: push `i` whenever the stack is empty or `heights[i] > heights[st[-1]]`.",
        ],
        "explanations": [
            "Building 0 (height 1) always sees the sunrise; building 1 (3 > 1) and building 3 (4 > 3) also have a clear view to the left.",
            "Heights are strictly decreasing, so building 0 blocks all buildings after it; only [0] is returned.",
            "Equal heights block later buildings; only building 0 sees the sunrise.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "findSunriseBuildings",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for i, h in enumerate(heights):
            if not st or h > heights[st[-1]]:
                st.append(i)
        return st""",
        "java": """        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            if (top == 0 || heights[i] > heights[st[top - 1]]) {
                st[top++] = i;
            }
        }
        return Arrays.copyOf(st, top);""",
        "brute": """        n = len(heights)
        if n <= 600:
            return [i for i in range(n) if all(heights[i] > heights[j] for j in range(i))]
        res = []
        best = -1
        for i, h in enumerate(heights):
            if h > best:
                res.append(i)
                best = h
        return res""",
        "visible": [
            {"heights": [1, 3, 2, 4]},
            {"heights": [4, 3, 2, 1]},
            {"heights": [5, 5, 5, 5]},
        ],
        "hidden": [
            {"heights": [7]},
            {"heights": [1, 2, 3, 4, 5]},
            {"heights": [3, 3, 4, 4, 5, 2, 5, 6]},
            {"heights": [1, 1000000000, 999999999, 1000000000]},
            {"heights": [10, 2, 3, 4, 11, 12]},
            {"heights": [2, 4, 3, 5, 4, 6, 5]},
            {"heights": [50, 10, 20, 30, 40, 50]},
            {"heights": _rng_ints(8201, 1500, 1, 10000)},
            {"heights": _rng_ints(8202, 2500, 1, 1000000000)},
        ],
    },
    # 83
    {
        "slug": "83-visible-people-looking-left",
        "title": "Number of Visible People Looking Left",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Uber"],
        "desc": "There are `n` people standing in a queue numbered `0` to `n - 1` from left to right. You are given an integer array `heights` of distinct positive integers where `heights[i]` is the height of person `i`. Person `i` can see person `j` to their left (`j < i`) if every person standing strictly between them is shorter than both of them (`heights[m] < min(heights[j], heights[i])` for all `j < m < i`). Return an integer array `res` of length `n` where `res[i]` is the number of people person `i` can see to their left.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
            "All values of heights are unique.",
        ],
        "hints": [
            "Scan left to right with a strictly decreasing monotonic stack of heights: every shorter person popped from the stack is visible to person `i` (and blocked from everyone to the right of `i`).",
            "After popping all shorter people, if the stack is still non-empty, person `i` can also see the single taller person at the top of the stack (who blocks everyone further left).",
        ],
        "explanations": [
            "Person 0 sees 0; person 1 (6) sees 10; person 2 (8) sees 6 and 10; person 3 (5) sees 8; person 4 (11) sees 5, 8, and 10; person 5 (9) sees 11.",
            "In [5, 1, 2, 3, 10], person 4 (height 10) sees only person 3 (height 3) and person 0 (height 5) because person 3 blocks persons 1 and 2, giving [0, 1, 2, 2, 2].",
            "In a strictly decreasing queue [9, 7, 5, 3], each person after index 0 sees only the person immediately to their left.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "canSeePersonsLeft",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        res = [0] * n
        st = []
        for i, h in enumerate(heights):
            cnt = 0
            while st and st[-1] < h:
                st.pop()
                cnt += 1
            if st:
                cnt += 1
            res[i] = cnt
            st.append(h)
        return res""",
        "java": """        int n = heights.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            int cnt = 0;
            while (top > 0 && st[top - 1] < h) {
                top--;
                cnt++;
            }
            if (top > 0) {
                cnt++;
            }
            res[i] = cnt;
            st[top++] = h;
        }
        return res;""",
        "brute": """        n = len(heights)
        res = [0] * n
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            cnt = 0
            for j in range(i - 1, -1, -1):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    cnt += 1
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
            res[i] = cnt
        return res""",
        "visible": [
            {"heights": [10, 6, 8, 5, 11, 9]},
            {"heights": [5, 1, 2, 3, 10]},
            {"heights": [9, 7, 5, 3]},
        ],
        "hidden": [
            {"heights": [50]},
            {"heights": [1, 2]},
            {"heights": [2, 1]},
            {"heights": [1, 2, 3, 4, 5, 6]},
            {"heights": [100, 10, 20, 30, 40, 50, 90]},
            {"heights": [1000000000, 1, 500000000, 2, 999999999]},
            {"heights": [8, 3, 6, 2, 5, 1, 7, 4]},
            {"heights": _rng_distinct_ints(8301, 800, 1, 100000)},
            {"heights": _rng_distinct_ints(8302, 1500, 1, 1000000000)},
        ],
    },
    # 84
    {
        "slug": "84-sum-of-stock-spans",
        "title": "Sum of Stock Spans",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Goldman Sachs", "Bloomberg", "Amazon", "Oracle"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. The stock span of day `i` is the maximum number of consecutive days ending at day `i` (including day `i` and moving backward) for which the stock price was less than or equal to `prices[i]`. Return the sum of the stock spans across all days as a 64-bit integer.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "Use a strictly decreasing monotonic stack of indices to compute each day's span `i - prevGreater` (or `i + 1` if none exists) in `O(1)` amortized time.",
            "Accumulate the sum in a 64-bit integer (`long` in Java), because a non-decreasing array of length `n` has span sum `n * (n + 1) / 2`, which exceeds 32-bit signed integers for `n = 10^5`.",
        ],
        "explanations": [
            "Individual spans are [1, 1, 1, 2, 1, 4, 6], whose sum is 16.",
            "Spans for [10, 20, 30, 40] are [1, 2, 3, 4], summing to 10.",
            "Spans for strictly decreasing [40, 30, 20, 10] are [1, 1, 1, 1], summing to 4.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sumOfStockSpans",
        "params": [("prices", "int[]")],
        "ret": "long",
        "py": """        st = []
        total = 0
        for i, p in enumerate(prices):
            while st and prices[st[-1]] <= p:
                st.pop()
            total += i - st[-1] if st else i + 1
            st.append(i)
        return total""",
        "java": """        int n = prices.length;
        int[] st = new int[n];
        int top = 0;
        long total = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            total += top > 0 ? (i - st[top - 1]) : (i + 1);
            st[top++] = i;
        }
        return total;""",
        "brute": """        n = len(prices)
        total = 0
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] <= p:
                j -= 1
            total += i - j
        return total""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [10, 20, 30, 40]},
            {"prices": [40, 30, 20, 10]},
        ],
        "hidden": [
            {"prices": [5]},
            {"prices": [7, 7, 7, 7, 7, 7]},
            {"prices": [1, 1000000000, 1, 1000000000, 1]},
            {"prices": [10, 5, 10, 5, 10]},
            {"prices": list(range(1, 501))},
            {"prices": list(range(500, 0, -1))},
            {"prices": [100, 90, 80, 85, 95, 70, 100]},
            {"prices": _rng_ints(8401, 1000, 1, 200)},
            {"prices": _rng_ints(8402, 2000, 1, 1000000000)},
        ],
    },
    # 85
    {
        "slug": "85-maximum-stock-span",
        "title": "Maximum Stock Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Goldman Sachs", "Bloomberg", "Amazon", "Microsoft"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. The stock span of day `i` is the maximum number of consecutive days ending at day `i` (including day `i` and moving backward) for which the stock price was less than or equal to `prices[i]`. Return the maximum stock span across all days.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "Compute each day's backward stock span using a strictly decreasing monotonic stack of indices.",
            "Track the running maximum of `i - st[-1]` (or `i + 1` when the stack is empty) in a single `O(n)` pass.",
        ],
        "explanations": [
            "Spans are [1, 1, 1, 2, 1, 4, 6], so the maximum span is 6 on the last day.",
            "Prices are strictly decreasing, so every day has span 1 and the maximum is 1.",
            "All prices are equal, so the final day spans the entire array of length 5.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxStockSpan",
        "params": [("prices", "int[]")],
        "ret": "int",
        "py": """        st = []
        best = 0
        for i, p in enumerate(prices):
            while st and prices[st[-1]] <= p:
                st.pop()
            span = i - st[-1] if st else i + 1
            if span > best:
                best = span
            st.append(i)
        return best""",
        "java": """        int n = prices.length;
        int[] st = new int[n];
        int top = 0;
        int best = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] <= p) {
                top--;
            }
            int span = top > 0 ? (i - st[top - 1]) : (i + 1);
            if (span > best) {
                best = span;
            }
            st[top++] = i;
        }
        return best;""",
        "brute": """        n = len(prices)
        best = 0
        for i in range(n):
            p = prices[i]
            j = i
            while j >= 0 and prices[j] <= p:
                j -= 1
            if i - j > best:
                best = i - j
        return best""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [90, 70, 50, 30, 10]},
            {"prices": [12, 12, 12, 12, 12]},
        ],
        "hidden": [
            {"prices": [1000000000]},
            {"prices": [1, 2, 3, 4, 5, 6, 7]},
            {"prices": [50, 10, 20, 30, 40, 49, 100]},
            {"prices": [100, 10, 20, 30, 40, 50, 60]},
            {"prices": [5, 3, 4, 2, 6, 1, 5, 5]},
            {"prices": [1000000000, 1, 1, 1, 999999999]},
            {"prices": [8, 6, 7, 5, 9, 4, 8, 7, 10]},
            {"prices": _rng_ints(8501, 1000, 1, 1000)},
            {"prices": _rng_ints(8502, 2000, 1, 1000000000)},
        ],
    },
    # 86
    {
        "slug": "86-days-until-price-strictly-drops",
        "title": "Days Until Price Strictly Drops",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs", "Bloomberg"],
        "desc": "You are given an integer array `prices` where `prices[i]` is the price of a stock on day `i`. Return an integer array `res` of the same length where `res[i]` is the number of days you must wait after day `i` until a strictly lower price occurs (`j - i` for the smallest `j > i` with `prices[j] < prices[i]`), or `0` if no future day has a strictly lower price.",
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^9",
        ],
        "hints": [
            "This is the Next Strictly Smaller Element distance problem — the mirror image of Daily Temperatures.",
            "Maintain a non-decreasing monotonic stack of unresolved indices: when `prices[i] < prices[st[-1]]`, pop `idx = st.pop()` and set `res[idx] = i - idx`.",
        ],
        "explanations": [
            "Day 0 (8) drops at day 1 (4, wait 1); day 1 (4) drops at day 4 (2, wait 3); days 2 (6) and 3 (6) drop at day 4 (2, waits 2 and 1); day 4 (2) never drops.",
            "Prices are non-decreasing, so no day ever sees a strictly lower future price: [0, 0, 0, 0].",
            "Prices strictly decrease every day, so every day except the last waits exactly 1 day: [1, 1, 1, 0].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "daysUntilPriceDrops",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        n = len(prices)
        res = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] > p:
                idx = st.pop()
                res[idx] = i - idx
            st.append(i)
        return res""",
        "java": """        int n = prices.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int p = prices[i];
            while (top > 0 && prices[st[top - 1]] > p) {
                int idx = st[--top];
                res[idx] = i - idx;
            }
            st[top++] = i;
        }
        return res;""",
        "brute": """        n = len(prices)
        res = [0] * n
        for i in range(n):
            p = prices[i]
            for j in range(i + 1, n):
                if prices[j] < p:
                    res[i] = j - i
                    break
        return res""",
        "visible": [
            {"prices": [8, 4, 6, 6, 2]},
            {"prices": [1, 2, 2, 5]},
            {"prices": [10, 8, 6, 4]},
        ],
        "hidden": [
            {"prices": [50]},
            {"prices": [7, 7, 7, 7, 7]},
            {"prices": [100, 100, 100, 99]},
            {"prices": [1000000000, 1000000000, 1]},
            {"prices": [5, 6, 7, 8, 9, 4]},
            {"prices": [3, 5, 4, 6, 2, 4, 1]},
            {"prices": [10, 20, 10, 20, 5]},
            {"prices": _rng_ints(8601, 1000, 1, 500)},
            {"prices": _rng_ints(8602, 2000, 1, 1000000000)},
        ],
    },
    # 87
    {
        "slug": "87-car-fleet-ii",
        "title": "Car Fleet II",
        "difficulty": "Hard",
        "subtopic": "Stock Span",
        "companies": ["Google", "Amazon", "Meta", "Uber", "Bloomberg"],
        "leetcode": 1776,
        "compare": "float",
        "desc": "There are `n` cars traveling in the same direction along a single-lane road. You are given a 2D integer array `cars` of length `n` where `cars[i] = [position_i, speed_i]` gives the starting position and constant speed of car `i`, sorted in strictly increasing order of `position_i`. When a faster car catches up to a slower car ahead of it, they collide and merge into a single fleet moving at the slower car's speed (the front car's speed never changes). Return a `double[]` array `answer` of length `n` where `answer[i]` is the time (in seconds) at which car `i` collides with the next car ahead of it, or `-1.0` if it never collides. Answers within `10^-5` of the true value are accepted.",
        "cons": [
            "1 <= cars.length <= 10^5",
            "cars[i].length == 2",
            "1 <= position_i, speed_i <= 10^6",
            "position_i < position_{i + 1} for all 0 <= i < cars.length - 1",
        ],
        "hints": [
            "When car `i` catches car `j`, car `j`'s trajectory is unaffected — so the collision time of car `j` depends only on cars strictly ahead of `j`. This lets you process cars from right to left.",
            "Maintain a monotonic stack of candidate cars ahead of `i`: pop car `j` if `speed[i] <= speed[j]` (car `i` can never catch `j`) or if car `j` already collides with a car ahead of it before (or at) the time `i` would reach `j`. The first remaining car on the stack is the one car `i` collides with.",
        ],
        "explanations": [
            "Car 0 catches car 1 at t = (2 - 1) / (2 - 1) = 1.0; car 2 catches car 3 at t = (7 - 4) / (3 - 2) = 3.0; cars 1 and 3 never catch slower cars.",
            "Car 2 catches car 3 at t = (9 - 6) / (3 - 1) = 1.5; car 1 catches car 2 at t = (6 - 5) / (4 - 3) = 1.0; car 0 cannot catch car 1 while they share speed 4, and reaches the merged fleet moving at car 3's speed at t = (9 - 3) / (4 - 1) = 2.0, yielding [2.0, 1.0, 1.5, -1.0].",
            "A single car has no car ahead of it, so it never collides: [-1.0].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "getCollisionTimes",
        "params": [("cars", "int[][]")],
        "ret": "double[]",
        "py": """        n = len(cars)
        res = [-1.0] * n
        st = []
        for i in range(n - 1, -1, -1):
            pos, spd = cars[i]
            while st:
                j = st[-1]
                pos_j, spd_j = cars[j]
                if spd <= spd_j:
                    st.pop()
                else:
                    t = (pos_j - pos) / (spd - spd_j)
                    if res[j] > 0.0 and t >= res[j]:
                        st.pop()
                    else:
                        res[i] = t
                        break
            st.append(i)
        return res""",
        "java": """        int n = cars.length;
        double[] res = new double[n];
        Arrays.fill(res, -1.0);
        int[] st = new int[n];
        int top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int pos = cars[i][0];
            int spd = cars[i][1];
            while (top > 0) {
                int j = st[top - 1];
                int posJ = cars[j][0];
                int spdJ = cars[j][1];
                if (spd <= spdJ) {
                    top--;
                } else {
                    double t = (double) (posJ - pos) / (double) (spd - spdJ);
                    if (res[j] > 0.0 && t >= res[j]) {
                        top--;
                    } else {
                        res[i] = t;
                        break;
                    }
                }
            }
            st[top++] = i;
        }
        return res;""",
        "brute": """        from fractions import Fraction
        n = len(cars)
        res = [-1.0] * n
        prev_c = [i - 1 for i in range(n)]
        next_c = [i + 1 if i + 1 < n else -1 for i in range(n)]
        alive = [True] * n
        heap = []
        for i in range(n - 1):
            if cars[i][1] > cars[i + 1][1]:
                t = Fraction(cars[i + 1][0] - cars[i][0], cars[i][1] - cars[i + 1][1])
                heapq.heappush(heap, (t, i, i + 1))
        while heap:
            t, i, j = heapq.heappop(heap)
            if not alive[i] or not alive[j] or next_c[i] != j:
                continue
            res[i] = float(t)
            alive[i] = False
            p = prev_c[i]
            prev_c[j] = p
            if p != -1:
                next_c[p] = j
                if cars[p][1] > cars[j][1]:
                    nt = Fraction(cars[j][0] - cars[p][0], cars[p][1] - cars[j][1])
                    heapq.heappush(heap, (nt, p, j))
        return res""",
        "visible": [
            {"cars": [[1, 2], [2, 1], [4, 3], [7, 2]]},
            {"cars": [[3, 4], [5, 4], [6, 3], [9, 1]]},
            {"cars": [[10, 5]]},
        ],
        "hidden": [
            {"cars": [[1, 5], [10, 5]]},
            {"cars": [[1, 1], [2, 2], [3, 3], [4, 4]]},
            {"cars": [[1, 10], [2, 8], [3, 6], [4, 4], [5, 2]]},
            {"cars": [[1, 6], [3, 5], [5, 4], [7, 3]]},
            {"cars": [[1, 10], [3, 5], [6, 2], [7, 1]]},
            {"cars": [[1, 3], [2, 2], [3, 1]]},
            {"cars": [[1, 1000000], [500000, 1], [1000000, 1]]},
            {"cars": _rng_cars(8701, 500, 30, 100)},
            {"cars": _rng_cars(8702, 1500, 100, 1000)},
        ],
    },
    # 88
    {
        "slug": "88-visible-towers-both-directions",
        "title": "Visible Towers in Both Directions",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": "There are `n` towers in a line with distinct heights given by an integer array `heights`. Tower `i` can see tower `j` (`j != i`) if every tower strictly between `i` and `j` has height strictly smaller than `min(heights[i], heights[j])`. Return an integer array `res` of length `n` where `res[i]` is the total number of other towers visible from tower `i` looking in both directions (left and right).",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
            "All values of heights are unique.",
        ],
        "hints": [
            "Visibility is symmetric: tower `i` sees tower `j` if and only if tower `j` sees tower `i`. You can either sum two directional monotonic-stack passes (looking left and looking right) or discover every mutually visible pair in a single left-to-right pass.",
            "In a single left-to-right decreasing stack pass, whenever index `j` is popped by `i`, increment both `res[i]` and `res[j]`; if the stack remains non-empty afterward, increment both `res[i]` and `res[st[-1]]`.",
        ],
        "explanations": [
            "Mutually visible pairs in [10, 6, 8, 5, 11, 9] are (0,1), (0,2), (0,4), (1,2), (2,3), (2,4), (3,4), (4,5), giving counts [3, 2, 4, 2, 4, 1].",
            "In strictly increasing [1, 2, 3, 4], only adjacent towers see each other: [1, 2, 2, 1].",
            "A single tower has no other towers to see, so [0].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "visibleTowers",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        res = [0] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                j = st.pop()
                res[i] += 1
                res[j] += 1
            if st:
                res[i] += 1
                res[st[-1]] += 1
            st.append(i)
        return res""",
        "java": """        int n = heights.length;
        int[] res = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] < h) {
                int j = st[--top];
                res[i]++;
                res[j]++;
            }
            if (top > 0) {
                res[i]++;
                res[st[top - 1]]++;
            }
            st[top++] = i;
        }
        return res;""",
        "brute": """        n = len(heights)
        res = [0] * n
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            for j in range(i + 1, n):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    res[i] += 1
                    res[j] += 1
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
        return res""",
        "visible": [
            {"heights": [10, 6, 8, 5, 11, 9]},
            {"heights": [1, 2, 3, 4]},
            {"heights": [42]},
        ],
        "hidden": [
            {"heights": [5, 10]},
            {"heights": [9, 7, 5, 3, 1]},
            {"heights": [100, 1, 2, 3, 4, 99]},
            {"heights": [10, 1, 9, 2, 8, 3, 7]},
            {"heights": [1000000000, 500000000, 1, 999999999]},
            {"heights": [4, 2, 7, 1, 6, 3, 5]},
            {"heights": [20, 15, 10, 5, 12, 18, 25]},
            {"heights": _rng_distinct_ints(8801, 800, 1, 100000)},
            {"heights": _rng_distinct_ints(8802, 1500, 1, 1000000000)},
        ],
    },
    # 89
    {
        "slug": "89-tallest-tower-dominance-span",
        "title": "Tallest Tower Dominance Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Goldman Sachs"],
        "desc": "You are given an integer array `heights` of length `n`. Return an integer array `res` of length `n` where `res[i]` is the length of the longest contiguous subarray containing index `i` in which every element is less than or equal to `heights[i]`.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Index `i` dominates all elements strictly between its previous strictly greater element `L[i]` (or `-1`) and its next strictly greater element `R[i]` (or `n`), giving length `R[i] - L[i] - 1`.",
            "Compute `L` with a left-to-right strictly decreasing stack (popping `<=`) and `R` with a right-to-left strictly decreasing stack (popping `<=`).",
        ],
        "explanations": [
            "For [3, 1, 4, 2, 4], index 0 (3) dominates [3, 1] (len 2), index 1 (1) only [1] (len 1), index 2 (4) dominates the whole array (len 5), index 3 (2) only [2] (len 1), and index 4 (4) dominates the whole array (len 5).",
            "All elements are equal to 5, so every index dominates the entire array of length 4.",
            "In strictly increasing [1, 2, 3, 4], index i dominates [0..i], giving [1, 2, 3, 4].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "tallestDominanceSpan",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        left = [-1] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] <= h:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)
        res = [0] * n
        st = []
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] <= h:
                st.pop()
            right = st[-1] if st else n
            res[i] = right - left[i] - 1
            st.append(i)
        return res""",
        "java": """        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] <= h) {
                top--;
            }
            left[i] = top > 0 ? st[top - 1] : -1;
            st[top++] = i;
        }
        int[] res = new int[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] <= h) {
                top--;
            }
            int right = top > 0 ? st[top - 1] : n;
            res[i] = right - left[i] - 1;
            st[top++] = i;
        }
        return res;""",
        "brute": """        n = len(heights)
        res = [0] * n
        for i in range(n):
            h = heights[i]
            l = i
            while l > 0 and heights[l - 1] <= h:
                l -= 1
            r = i
            while r + 1 < n and heights[r + 1] <= h:
                r += 1
            res[i] = r - l + 1
        return res""",
        "visible": [
            {"heights": [3, 1, 4, 2, 4]},
            {"heights": [5, 5, 5, 5]},
            {"heights": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"heights": [10]},
            {"heights": [4, 3, 2, 1]},
            {"heights": [10, 1, 10, 1, 10]},
            {"heights": [1000000000, 1, 1000000000]},
            {"heights": [2, 5, 3, 5, 2, 6, 1]},
            {"heights": [7, 3, 5, 5, 3, 7]},
            {"heights": [1, 3, 2, 4, 2, 3, 1]},
            {"heights": _rng_ints(8901, 1000, 1, 500)},
            {"heights": _rng_ints(8902, 2000, 1, 1000000000)},
        ],
    },
    # 90
    {
        "slug": "90-shortest-tower-dominance-span",
        "title": "Shortest Tower Dominance Span",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Microsoft", "Bloomberg"],
        "desc": "You are given an integer array `heights` of length `n`. Return an integer array `res` of length `n` where `res[i]` is the length of the longest contiguous subarray containing index `i` in which every element is greater than or equal to `heights[i]`.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Index `i` is the minimum over all indices strictly between its previous strictly smaller element `L[i]` (or `-1`) and its next strictly smaller element `R[i]` (or `n`), giving length `R[i] - L[i] - 1`.",
            "Compute `L` and `R` with left-to-right and right-to-left strictly increasing monotonic stacks (popping `>=`).",
        ],
        "explanations": [
            "For [3, 1, 4, 1, 5], both 1s dominate the full array (len 5), while 3, 4, and 5 each only dominate themselves (len 1).",
            "All elements equal 8, so every index dominates the entire array of length 4.",
            "In strictly increasing [1, 2, 3, 4], index i dominates [i..n-1], giving [4, 3, 2, 1].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "shortestDominanceSpan",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        left = [-1] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)
        res = [0] * n
        st = []
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            right = st[-1] if st else n
            res[i] = right - left[i] - 1
            st.append(i)
        return res""",
        "java": """        int n = heights.length;
        int[] left = new int[n];
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            left[i] = top > 0 ? st[top - 1] : -1;
            st[top++] = i;
        }
        int[] res = new int[n];
        top = 0;
        for (int i = n - 1; i >= 0; i--) {
            int h = heights[i];
            while (top > 0 && heights[st[top - 1]] >= h) {
                top--;
            }
            int right = top > 0 ? st[top - 1] : n;
            res[i] = right - left[i] - 1;
            st[top++] = i;
        }
        return res;""",
        "brute": """        n = len(heights)
        res = [0] * n
        for i in range(n):
            h = heights[i]
            l = i
            while l > 0 and heights[l - 1] >= h:
                l -= 1
            r = i
            while r + 1 < n and heights[r + 1] >= h:
                r += 1
            res[i] = r - l + 1
        return res""",
        "visible": [
            {"heights": [3, 1, 4, 1, 5]},
            {"heights": [8, 8, 8, 8]},
            {"heights": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"heights": [99]},
            {"heights": [4, 3, 2, 1]},
            {"heights": [1, 10, 1, 10, 1]},
            {"heights": [1000000000, 1, 1000000000]},
            {"heights": [2, 1, 5, 6, 2, 3]},
            {"heights": [7, 5, 5, 8, 5, 7]},
            {"heights": [5, 3, 4, 2, 4, 3, 5]},
            {"heights": _rng_ints(9001, 1000, 1, 500)},
            {"heights": _rng_ints(9002, 2000, 1, 1000000000)},
        ],
    },
    # 91
    {
        "slug": "91-max-index-distance-strictly-larger",
        "title": "Maximum Index Distance With Strictly Larger Endpoint",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "You are given an integer array `nums`. Find the maximum distance `j - i` over all index pairs `(i, j)` such that `0 <= i < j < nums.length` and `nums[i] < nums[j]`. If no such pair exists, return `0`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Any index `i2 > i1` with `nums[i2] >= nums[i1]` can never be the optimal left endpoint, because `i1` is further left and even smaller. Thus candidate left endpoints form a strictly decreasing monotonic stack built left to right.",
            "Next, scan right endpoints `j` from `n - 1` down to `0`: while the stack is non-empty and `nums[st[-1]] < nums[j]`, pop `i = st.pop()` and update `ans = max(ans, j - i)`. Because `j` only decreases, popping `i` once matched with the largest valid `j` never misses a better pair.",
        ],
        "explanations": [
            "Pair (1, 5) has nums[1] = 0 < 5 = nums[5] with distance 4 (notice (0, 5) is invalid because 6 > 5).",
            "Pair (2, 9) has nums[2] = 1 < 5 = nums[9] with distance 7.",
            "Array [5, 5, 3, 1] is non-increasing, so no pair satisfies nums[i] < nums[j]; return 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxStrictlyLargerDistance",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        st = []
        for i, x in enumerate(nums):
            if not st or x < nums[st[-1]]:
                st.append(i)
        ans = 0
        for j in range(n - 1, -1, -1):
            x = nums[j]
            while st and nums[st[-1]] < x:
                i = st.pop()
                if j - i > ans:
                    ans = j - i
        return ans""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int i = 0; i < n; i++) {
            if (top == 0 || nums[i] < nums[st[top - 1]]) {
                st[top++] = i;
            }
        }
        int ans = 0;
        for (int j = n - 1; j >= 0; j--) {
            int x = nums[j];
            while (top > 0 && nums[st[top - 1]] < x) {
                int i = st[--top];
                if (j - i > ans) {
                    ans = j - i;
                }
            }
        }
        return ans;""",
        "brute": """        n = len(nums)
        if n <= 600:
            ans = 0
            for i in range(n):
                xi = nums[i]
                for j in range(n - 1, i + ans, -1):
                    if xi < nums[j]:
                        ans = j - i
                        break
            return ans
        # Independent O(n log n) sweep by value ascending
        order = sorted(range(n), key=lambda idx: nums[idx])
        ans = 0
        min_idx = n
        p = 0
        while p < n:
            q = p
            val = nums[order[p]]
            while q < n and nums[order[q]] == val:
                idx = order[q]
                if min_idx < idx and idx - min_idx > ans:
                    ans = idx - min_idx
                q += 1
            for k in range(p, q):
                if order[k] < min_idx:
                    min_idx = order[k]
            p = q
        return ans""",
        "visible": [
            {"nums": [6, 0, 8, 2, 1, 5]},
            {"nums": [9, 8, 1, 0, 1, 9, 4, 0, 4, 5]},
            {"nums": [5, 5, 3, 1]},
        ],
        "hidden": [
            {"nums": [10]},
            {"nums": [1, 2]},
            {"nums": [2, 1]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [-1000000000, -500000000, -1000000000, 1000000000]},
            {"nums": [10, 9, 8, 7, 6, 7]},
            {"nums": [5, 4, 3, 2, 1, 5]},
            {"nums": _rng_ints(9101, 1500, -1000, 1000)},
            {"nums": _rng_ints(9102, 2500, -1000000000, 1000000000)},
        ],
    },
    # 92
    {
        "slug": "92-minimum-cost-tree-from-leaf-values",
        "title": "Minimum Cost Tree From Leaf Values",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Apple"],
        "leetcode": 1130,
        "desc": "Given an array `arr` of positive integers (`arr.length >= 2`), consider all full binary trees where each node has either `0` or `2` children, the leaf values in left-to-right in-order traversal equal `arr`, and the value of every non-leaf node equals the product of the largest leaf value in its left subtree and the largest leaf value in its right subtree. Return the minimum possible sum of all non-leaf node values across all such binary trees. It is guaranteed that the answer fits in a 32-bit signed integer.",
        "cons": [
            "2 <= arr.length <= 1000",
            "1 <= arr[i] <= 1000",
        ],
        "hints": [
            "Building the tree bottom-up is equivalent to repeatedly merging two adjacent elements `(a, b)` at cost `a * b` and replacing them with `max(a, b)` until one element remains.",
            "To minimize total cost, always eliminate a local valley element `mid` between two larger-or-equal neighbors using `min(left, right)`: maintain a decreasing monotonic stack so each popped valley `mid` adds `mid * min(st[-1], x)` in `O(n)` total time.",
        ],
        "explanations": [
            "Merge (2, 4) for cost 8 (max 4), then merge (6, 4) for cost 24; total minimum cost is 32.",
            "With two leaves [4, 11], there is only one tree with a single non-leaf node of value 4 * 11 = 44.",
            "For [1, 2, 3, 4], merge (1, 2) -> 2, (2, 3) -> 6, (3, 4) -> 12 for total cost 20.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "mctFromLeafValues",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        res = 0
        st = [10**9]
        for x in arr:
            while st[-1] <= x:
                mid = st.pop()
                res += mid * min(st[-1], x)
            st.append(x)
        while len(st) > 2:
            res += st.pop() * st[-1]
        return res""",
        "java": """        int res = 0;
        int[] st = new int[arr.length + 1];
        int top = 0;
        st[top++] = Integer.MAX_VALUE;
        for (int x : arr) {
            while (st[top - 1] <= x) {
                int mid = st[--top];
                res += mid * Math.min(st[top - 1], x);
            }
            st[top++] = x;
        }
        while (top > 2) {
            res += st[--top] * st[top - 1];
        }
        return res;""",
        "brute": """        n = len(arr)
        if n <= 35:
            mx = [[0] * n for _ in range(n)]
            for i in range(n):
                cur = arr[i]
                for j in range(i, n):
                    if arr[j] > cur:
                        cur = arr[j]
                    mx[i][j] = cur
            dp = [[0] * n for _ in range(n)]
            for length in range(2, n + 1):
                for i in range(n - length + 1):
                    j = i + length - 1
                    best = 10**18
                    for k in range(i, j):
                        cost = dp[i][k] + dp[k + 1][j] + mx[i][k] * mx[k + 1][j]
                        if cost < best:
                            best = cost
                    dp[i][j] = best
            return dp[0][n - 1]
        # Independent O(n^2) greedy elimination of global minimum
        a = list(arr)
        total = 0
        while len(a) > 1:
            idx = min(range(len(a)), key=lambda i: a[i])
            if idx == 0:
                total += a[0] * a[1]
            elif idx == len(a) - 1:
                total += a[-1] * a[-2]
            else:
                total += a[idx] * min(a[idx - 1], a[idx + 1])
            a.pop(idx)
        return total""",
        "visible": [
            {"arr": [6, 2, 4]},
            {"arr": [4, 11]},
            {"arr": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"arr": [1, 1]},
            {"arr": [5, 5, 5, 5, 5]},
            {"arr": [15, 13, 5, 3, 15]},
            {"arr": [10, 9, 8, 7, 6, 5]},
            {"arr": [1000, 1, 1000, 1, 1000]},
            {"arr": [7, 12, 8, 10, 4, 9, 6, 11]},
            {"arr": _rng_ints(9200, 25, 1, 100)},
            {"arr": _rng_ints(9201, 400, 1, 500)},
            {"arr": _rng_ints(9202, 1000, 1, 1000)},
        ],
    },
    # 93
    {
        "slug": "93-sum-of-visible-pair-distances",
        "title": "Sum of Mutually Visible Pair Distances",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Google", "Meta", "Amazon", "Uber", "Bloomberg"],
        "desc": "You are given an integer array `heights` of length `n` (which may contain duplicate heights). Two indices `i < j` are mutually visible if and only if every element strictly between them is strictly less than both endpoints: `heights[m] < min(heights[i], heights[j])` for all `i < m < j`. (In particular, every adjacent pair `(i, i + 1)` is mutually visible.) Return the sum of `(j - i)` over all mutually visible pairs `(i, j)` with `0 <= i < j < n` as a 64-bit integer.",
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Maintain a strictly decreasing monotonic stack of indices as you scan `j` from `0` to `n - 1`. Every popped index `i` with `heights[i] < heights[j]` forms a mutually visible pair `(i, j)`.",
            "After popping strictly shorter indices, if the stack is non-empty, `st[-1]` also forms a mutually visible pair `(st[-1], j)`. If `heights[st[-1]] == heights[j]`, pop `st[-1]` as well because `j` blocks `st[-1]` from seeing any future index and `st[-1]` already blocks `j` from seeing anything further left.",
        ],
        "explanations": [
            "In [5, 2, 5, 1, 5], visible pairs are (0,1)=1, (0,2)=2, (1,2)=1, (2,3)=1, (2,4)=2, (3,4)=1; notice (0,4) is blocked by index 2 (height 5). Total = 8.",
            "In [10, 5, 5, 10], visible pairs are (0,1)=1, (1,2)=1, (2,3)=1, and (0,3)=3 (both inner elements are 5 < 10). Total = 6.",
            "In [1, 2, 3, 4], only the 3 adjacent pairs are visible, each of distance 1; total = 3.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sumVisiblePairDistances",
        "params": [("heights", "int[]")],
        "ret": "long",
        "py": """        ans = 0
        st = []
        for j, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                ans += j - st.pop()
            if st:
                ans += j - st[-1]
                if heights[st[-1]] == h:
                    st.pop()
            st.append(j)
        return ans""",
        "java": """        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int j = 0; j < n; j++) {
            int h = heights[j];
            while (top > 0 && heights[st[top - 1]] < h) {
                ans += j - st[--top];
            }
            if (top > 0) {
                ans += j - st[top - 1];
                if (heights[st[top - 1]] == h) {
                    top--;
                }
            }
            st[top++] = j;
        }
        return ans;""",
        "brute": """        n = len(heights)
        ans = 0
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            for j in range(i + 1, n):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    ans += j - i
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
        return ans""",
        "visible": [
            {"heights": [5, 2, 5, 1, 5]},
            {"heights": [10, 5, 5, 10]},
            {"heights": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"heights": [7]},
            {"heights": [3, 9]},
            {"heights": [4, 4, 4, 4, 4]},
            {"heights": [10, 8, 6, 4, 2]},
            {"heights": [100, 1, 2, 3, 2, 1, 100]},
            {"heights": [5, 5, 1, 5, 5]},
            {"heights": [1000000000, 1, 1, 1, 1, 1000000000]},
            {"heights": _rng_ints(9301, 800, 1, 20)},
            {"heights": _rng_ints(9302, 1500, 1, 1000000000)},
        ],
    },
    # 94
    {
        "slug": "94-maximum-distance-between-visible-towers",
        "title": "Maximum Distance Between Visible Towers",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Google", "Meta", "Amazon", "Microsoft"],
        "desc": "You are given an integer array `heights` of length `n >= 2` (which may contain duplicate heights). Two towers at indices `i < j` are mutually visible if and only if every tower strictly between them is strictly shorter than both: `heights[m] < min(heights[i], heights[j])` for all `i < m < j`. Return the maximum distance `j - i` over all mutually visible pairs `(i, j)`.",
        "cons": [
            "2 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9",
        ],
        "hints": [
            "Every mutually visible pair `(i, j)` is encountered during a single left-to-right pass with a strictly decreasing monotonic stack of indices.",
            "Track `max(j - i)` for every popped index `i` (`heights[i] < heights[j]`) and for the remaining stack top `st[-1]` (popping `st[-1]` too if `heights[st[-1]] == heights[j]`).",
        ],
        "explanations": [
            "Towers 0 (10) and 4 (10) have heights [3, 6, 2] strictly between them, all < 10, giving maximum distance 4.",
            "In [5, 2, 5, 1, 5], pairs (0, 2) and (2, 4) have distance 2, while (0, 4) is blocked by index 2 (height 5); maximum is 2.",
            "All heights are equal, so only adjacent towers are mutually visible; maximum distance is 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxVisibleDistance",
        "params": [("heights", "int[]")],
        "ret": "int",
        "py": """        ans = 1
        st = []
        for j, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                d = j - st.pop()
                if d > ans:
                    ans = d
            if st:
                d = j - st[-1]
                if d > ans:
                    ans = d
                if heights[st[-1]] == h:
                    st.pop()
            st.append(j)
        return ans""",
        "java": """        int n = heights.length;
        int[] st = new int[n];
        int top = 0;
        int ans = 1;
        for (int j = 0; j < n; j++) {
            int h = heights[j];
            while (top > 0 && heights[st[top - 1]] < h) {
                int d = j - st[--top];
                if (d > ans) {
                    ans = d;
                }
            }
            if (top > 0) {
                int d = j - st[top - 1];
                if (d > ans) {
                    ans = d;
                }
                if (heights[st[top - 1]] == h) {
                    top--;
                }
            }
            st[top++] = j;
        }
        return ans;""",
        "brute": """        n = len(heights)
        ans = 1
        for i in range(n):
            hi = heights[i]
            max_mid = -1
            for j in range(i + 1, n):
                hj = heights[j]
                if max_mid < hi and max_mid < hj:
                    if j - i > ans:
                        ans = j - i
                if hj > max_mid:
                    max_mid = hj
                if max_mid >= hi:
                    break
        return ans""",
        "visible": [
            {"heights": [10, 3, 6, 2, 10]},
            {"heights": [5, 2, 5, 1, 5]},
            {"heights": [7, 7, 7, 7]},
        ],
        "hidden": [
            {"heights": [1, 2]},
            {"heights": [1, 2, 3, 4, 5, 6]},
            {"heights": [6, 5, 4, 3, 2, 1]},
            {"heights": [100, 1, 2, 3, 4, 5, 6, 7, 99]},
            {"heights": [50, 10, 10, 10, 50, 1, 2, 3, 4, 5, 60]},
            {"heights": [1000000000, 999999999, 1, 1, 999999998, 1000000000]},
            {"heights": [8, 2, 4, 3, 4, 2, 8]},
            {"heights": _rng_ints(9401, 800, 1, 25)},
            {"heights": _rng_ints(9402, 1500, 1, 1000000000)},
        ],
    },
    # 95
    {
        "slug": "95-sum-of-distances-to-next-greater",
        "title": "Sum of Distances to Next Greater Element",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Bloomberg"],
        "desc": "You are given an integer array `nums`. For each index `i`, define `d[i] = j - i` where `j` is the smallest index strictly greater than `i` satisfying `nums[j] > nums[i]`, or `d[i] = 0` if no such index exists. Return the sum of `d[i]` over all `0 <= i < nums.length` as a 64-bit integer.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Maintain a non-increasing monotonic stack of indices awaiting a strictly greater element to their right.",
            "Whenever `nums[j] > nums[st[-1]]`, pop `i = st.pop()` and add `j - i` to a 64-bit accumulator.",
        ],
        "explanations": [
            "Distances for [2, 1, 2, 4, 3] are [3, 1, 1, 0, 0], summing to 5.",
            "Every element except the last has its next greater element at distance 1: [1, 1, 1, 0], sum = 3.",
            "In non-increasing [5, 4, 4, 1], no element has a strictly greater element to its right, so sum = 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "sumNextGreaterDistances",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        ans = 0
        st = []
        for j, x in enumerate(nums):
            while st and nums[st[-1]] < x:
                ans += j - st.pop()
            st.append(j)
        return ans""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int j = 0; j < n; j++) {
            int x = nums[j];
            while (top > 0 && nums[st[top - 1]] < x) {
                ans += j - st[--top];
            }
            st[top++] = j;
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            xi = nums[i]
            for j in range(i + 1, n):
                if nums[j] > xi:
                    ans += j - i
                    break
        return ans""",
        "visible": [
            {"nums": [2, 1, 2, 4, 3]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [5, 4, 4, 1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-5, -5, -5, -5]},
            {"nums": [-1000000000, -1000000000, -1000000000, 1000000000]},
            {"nums": [10, 9, 8, 7, 6, 11]},
            {"nums": [1, 1, 1, 2, 1, 1, 3]},
            {"nums": list(range(500, 0, -1)) + [501]},
            {"nums": [3, -1, 2, -2, 4, -3, 5]},
            {"nums": _rng_ints(9501, 1000, -500, 500)},
            {"nums": _rng_ints(9502, 2000, -1000000000, 1000000000)},
        ],
    },
    # 96
    {
        "slug": "96-remove-elements-with-greater-to-right",
        "title": "Remove Elements With Greater Element to the Right",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Adobe"],
        "desc": "You are given an integer array `nums`. Remove every element `nums[i]` for which there exists an index `j > i` with `nums[j] > nums[i]` (a strictly greater element anywhere to its right), and return the remaining elements in their original relative order. Elements that only have equal or smaller values to their right are kept.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Maintain a non-increasing monotonic stack of values while scanning left to right: whenever `x > st[-1]`, the top element has a strictly greater element to its right and must be popped.",
            "After processing the whole array, the stack holds the exact surviving elements in their original order.",
        ],
        "explanations": [
            "5 and 2 are removed by 13, and 3 is removed by 8, leaving [13, 8].",
            "Equal elements are not strictly greater, so all elements of [5, 5, 5] survive.",
            "Every element except the last is smaller than the last element 4, leaving only [4].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "removeWithGreaterToRight",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for x in nums:
            while st and st[-1] < x:
                st.pop()
            st.append(x)
        return st""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
            }
            st[top++] = x;
        }
        return Arrays.copyOf(st, top);""",
        "brute": """        n = len(nums)
        if n <= 600:
            return [nums[i] for i in range(n) if all(nums[j] <= nums[i] for j in range(i + 1, n))]
        res = []
        suf_max = -10**18
        for i in range(n - 1, -1, -1):
            if nums[i] >= suf_max:
                res.append(nums[i])
                suf_max = nums[i]
        res.reverse()
        return res""",
        "visible": [
            {"nums": [5, 2, 13, 3, 8]},
            {"nums": [5, 5, 5]},
            {"nums": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"nums": [-7]},
            {"nums": [9, 7, 5, 3, 1]},
            {"nums": [-10, -5, -8, -5, -12]},
            {"nums": [1000000000, -1000000000, 1000000000, -1000000000]},
            {"nums": [3, 3, 2, 2, 3, 1, 1]},
            {"nums": [10, 1, 2, 3, 10, 5, 5]},
            {"nums": [-1, -2, -3, -2, -1]},
            {"nums": _rng_ints(9601, 1500, -1000, 1000)},
            {"nums": _rng_ints(9602, 2500, -1000000000, 1000000000)},
        ],
    },
    # 97
    {
        "slug": "97-filter-elements-with-no-smaller-to-left",
        "title": "Keep Elements With No Smaller Element to the Left",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Microsoft", "Atlassian"],
        "desc": "You are given an integer array `nums`. Return an integer array containing only those elements `nums[i]` that have no strictly smaller element anywhere to their left (`nums[j] >= nums[i]` for all `0 <= j < i`), preserving their original relative order. Elements equal to the running minimum are kept.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "An element `nums[i]` has no strictly smaller element to its left if and only if `nums[i]` is less than or equal to the minimum of all elements before it.",
            "Maintain a non-increasing monotonic stack while scanning left to right: append `x` whenever the stack is empty or `x <= st[-1]`.",
        ],
        "explanations": [
            "Running minimums encountered in [5, 7, 5, 3, 4, 3, 1] are 5, 5, 3, 3, 1; 7 and 4 have smaller elements to their left.",
            "In strictly increasing [1, 2, 3, 4], only the first element 1 has no smaller element to its left.",
            "All elements of [6, 6, 6] tie the running minimum, so all are kept.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "keepNoSmallerToLeft",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for x in nums:
            if not st or x <= st[-1]:
                st.append(x)
        return st""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        for (int x : nums) {
            if (top == 0 || x <= st[top - 1]) {
                st[top++] = x;
            }
        }
        return Arrays.copyOf(st, top);""",
        "brute": """        n = len(nums)
        if n <= 600:
            return [nums[i] for i in range(n) if all(nums[j] >= nums[i] for j in range(i))]
        res = []
        mn = 10**18
        for x in nums:
            if x <= mn:
                res.append(x)
                mn = x
        return res""",
        "visible": [
            {"nums": [5, 7, 5, 3, 4, 3, 1]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [6, 6, 6]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [9, 7, 5, 3, 1]},
            {"nums": [-1, -5, -3, -5, -10]},
            {"nums": [1000000000, -1000000000, -1000000000, 0]},
            {"nums": [4, 5, 4, 3, 4, 2, 2, 3]},
            {"nums": [10, 10, 20, 10, 5, 5, 6]},
            {"nums": [-1000000000, -999999999, -1000000000]},
            {"nums": _rng_ints(9701, 1500, -1000, 1000)},
            {"nums": _rng_ints(9702, 2500, -1000000000, 1000000000)},
        ],
    },
    # 98
    {
        "slug": "98-count-monotonic-stack-pops",
        "title": "Count Monotonic Stack Pops",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Google", "Amazon", "Meta", "LinkedIn"],
        "desc": "You are given an integer array `nums`. Simulate the standard left-to-right non-increasing monotonic stack used for Next Greater Element: starting from an empty stack, for each element `x` in `nums` from left to right, repeatedly pop the top of the stack while the stack is non-empty and `stack.top() < x`, and then push `x` onto the stack. Return the total number of pop operations performed across the entire simulation.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Every element is pushed onto the stack once and popped at most once, so simulating the stack directly runs in `O(n)` time.",
            "Equivalently, an element is eventually popped if and only if there exists a strictly greater element anywhere to its right.",
        ],
        "explanations": [
            "Trace [3, 1, 2, 4]: push 3 -> [3]; push 1 -> [3,1]; 2 pops 1 (1 pop) -> [3,2]; 4 pops 2 and 3 (2 pops) -> [4]. Total pops = 3.",
            "In non-increasing [5, 4, 4, 1], no element is ever strictly greater than the stack top, so 0 pops occur.",
            "In strictly increasing [1, 2, 3, 4, 5], each element after the first pops the previous one, giving 4 pops.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countMonotonicPops",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        st = []
        pops = 0
        for x in nums:
            while st and st[-1] < x:
                st.pop()
                pops += 1
            st.append(x)
        return pops""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int pops = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
                pops++;
            }
            st[top++] = x;
        }
        return pops;""",
        "brute": """        n = len(nums)
        if n <= 600:
            return sum(1 for i in range(n) if any(nums[j] > nums[i] for j in range(i + 1, n)))
        pops = 0
        suf_max = -10**18
        for i in range(n - 1, -1, -1):
            if nums[i] < suf_max:
                pops += 1
            else:
                suf_max = nums[i]
        return pops""",
        "visible": [
            {"nums": [3, 1, 2, 4]},
            {"nums": [5, 4, 4, 1]},
            {"nums": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [-10, -5, -8, -2, -9]},
            {"nums": [-1000000000, 1000000000, -1000000000, 1000000000]},
            {"nums": [10, 9, 8, 7, 6, 10]},
            {"nums": [10, 9, 8, 7, 6, 11]},
            {"nums": [2, 5, 2, 5, 2, 5]},
            {"nums": _rng_ints(9801, 1500, -1000, 1000)},
            {"nums": _rng_ints(9802, 2500, -1000000000, 1000000000)},
        ],
    },
    # 99
    {
        "slug": "99-max-monotonic-stack-size",
        "title": "Maximum Monotonic Stack Size",
        "difficulty": "Easy",
        "subtopic": "Stock Span",
        "companies": ["Google", "Amazon", "Microsoft", "Oracle"],
        "desc": "You are given an integer array `nums`. Simulate the standard left-to-right non-increasing monotonic stack: starting from an empty stack, for each element `x` in `nums` from left to right, repeatedly pop the top of the stack while the stack is non-empty and `stack.top() < x`, and then push `x` onto the stack. Return the maximum number of elements present in the stack at any point during the simulation.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Simulate the monotonic stack in a single left-to-right pass, updating `maxSize = max(maxSize, len(stack))` immediately after each push.",
            "Notice that pops only shrink the stack, so the stack size peaks right after pushing an element (often right before a large spike clears the stack).",
        ],
        "explanations": [
            "Stack states for [5, 3, 2, 4, 1]: [5], [5,3], [5,3,2] (size 3), [5,4], [5,4,1] (size 3). Maximum size is 3.",
            "In strictly increasing [1, 2, 3, 4], every push pops the previous element, so stack size never exceeds 1.",
            "In non-increasing [8, 6, 6, 2], nothing is ever popped, so stack reaches size 4.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxMonotonicStackSize",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        st = []
        best = 0
        for x in nums:
            while st and st[-1] < x:
                st.pop()
            st.append(x)
            if len(st) > best:
                best = len(st)
        return best""",
        "java": """        int n = nums.length;
        int[] st = new int[n];
        int top = 0;
        int best = 0;
        for (int x : nums) {
            while (top > 0 && st[top - 1] < x) {
                top--;
            }
            st[top++] = x;
            if (top > best) {
                best = top;
            }
        }
        return best;""",
        "brute": """        n = len(nums)
        if n <= 350:
            best = 0
            for k in range(n):
                cnt = 0
                suf = -10**18
                for i in range(k, -1, -1):
                    if nums[i] >= suf:
                        cnt += 1
                        suf = nums[i]
                if cnt > best:
                    best = cnt
            return best
        dq = deque()
        best = 0
        for x in nums:
            while dq and dq[-1] < x:
                dq.pop()
            dq.append(x)
            if len(dq) > best:
                best = len(dq)
        return best""",
        "visible": [
            {"nums": [5, 3, 2, 4, 1]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [8, 6, 6, 2]},
        ],
        "hidden": [
            {"nums": [9]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [10, 9, 8, 7, 100]},
            {"nums": [-1, -2, -3, -4, 0, -5, -6]},
            {"nums": [1000000000, 0, -1000000000, 1000000000]},
            {"nums": [4, 3, 5, 4, 3, 2, 6, 1]},
            {"nums": [10, 8, 9, 7, 8, 6, 7]},
            {"nums": _rng_ints(9901, 1500, -1000, 1000)},
            {"nums": _rng_ints(9902, 2500, -1000000000, 1000000000)},
        ],
    },
    # 100
    {
        "slug": "100-maximum-number-of-books-you-can-take",
        "title": "Maximum Number of Books You Can Take",
        "difficulty": "Hard",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Bloomberg"],
        "leetcode": 2355,
        "desc": "You are given a 0-indexed integer array `books` of length `n`, where `books[i]` is the number of books on the `i`-th shelf. You will choose a contiguous section of shelves `[l, r]` (`0 <= l <= r < n`) and take `taken[i]` books from each shelf `i` (`0 <= taken[i] <= books[i]`) such that for every `l <= i < r`, you take strictly fewer books from shelf `i` than from shelf `i + 1` (`taken[i] < taken[i + 1]`). Return the maximum total number of books you can take as a 64-bit integer.",
        "cons": [
            "1 <= books.length <= 10^5",
            "0 <= books[i] <= 10^5",
        ],
        "hints": [
            "Let `dp[i]` be the maximum number of books taken from a contiguous section ending at shelf `i` (where it is always optimal to take all `books[i]` from shelf `i`). Going left from `i`, taking `books[i] - (i - j)` books stays within `books[j]` as long as `books[j] - j >= books[i] - i`.",
            "Use a strictly increasing monotonic stack on the shifted key `books[i] - i` to find the nearest earlier bottleneck `j < i` with `books[j] - j < books[i] - i`: between `j + 1` and `i` you take a pure arithmetic progression of length `cnt = min(i - j, books[i])`, plus `dp[j]` if `j >= 0`.",
        ],
        "explanations": [
            "Take [1, 2, 7, 9] from shelves 1..4 (total 19 books), which satisfies 1 < 2 < 7 < 9 and respects shelf capacities.",
            "Take [1, 3, 4] from shelves 2..4 (total 8 books); shelf 2 caps shelf 2 at 1, so shelf 1 cannot contribute positively.",
            "Take [1, 2, 3, 7] from shelves 0..3 (total 13 books).",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maximumBooks",
        "params": [("books", "int[]")],
        "ret": "long",
        "py": """        n = len(books)
        dp = [0] * n
        st = []
        ans = 0
        for i, b in enumerate(books):
            key = b - i
            while st and books[st[-1]] - st[-1] >= key:
                st.pop()
            if st:
                j = st[-1]
                cnt = i - j
                dp[i] = dp[j] + cnt * (2 * b - cnt + 1) // 2
            else:
                cnt = i + 1 if i + 1 < b else b
                dp[i] = cnt * (2 * b - cnt + 1) // 2
            if dp[i] > ans:
                ans = dp[i]
            st.append(i)
        return ans""",
        "java": """        int n = books.length;
        long[] dp = new long[n];
        int[] st = new int[n];
        int top = 0;
        long ans = 0;
        for (int i = 0; i < n; i++) {
            long b = books[i];
            long key = b - i;
            while (top > 0 && (long) books[st[top - 1]] - st[top - 1] >= key) {
                top--;
            }
            if (top > 0) {
                int j = st[top - 1];
                long cnt = i - j;
                dp[i] = dp[j] + cnt * (2L * b - cnt + 1L) / 2L;
            } else {
                long cnt = Math.min((long) (i + 1), b);
                dp[i] = cnt * (2L * b - cnt + 1L) / 2L;
            }
            if (dp[i] > ans) {
                ans = dp[i];
            }
            st[top++] = i;
        }
        return ans;""",
        "brute": """        n = len(books)
        ans = 0
        for r in range(n):
            cur = books[r]
            total = cur
            for i in range(r - 1, -1, -1):
                cur = min(books[i], cur - 1)
                if cur <= 0:
                    break
                total += cur
            if total > ans:
                ans = total
        return ans""",
        "visible": [
            {"books": [8, 5, 2, 7, 9]},
            {"books": [0, 3, 1, 5, 4]},
            {"books": [8, 2, 3, 7, 3, 4, 0, 1, 4, 3]},
        ],
        "hidden": [
            {"books": [0]},
            {"books": [0, 0, 0, 0]},
            {"books": [100000]},
            {"books": [100000, 100000, 100000, 100000, 100000]},
            {"books": [1, 2, 3, 4, 5, 6, 7]},
            {"books": [7, 6, 5, 4, 3, 2, 1]},
            {"books": [5, 5, 5, 0, 10, 10, 10]},
            {"books": _rng_books(10001, 1000, 500, 0.05)},
            {"books": _rng_books(10002, 2000, 100000, 0.02)},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(72, 101))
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
        if "leetcode" in p:
            meta["leetcode"] = p["leetcode"]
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
        java_extra = ("\n\n" + p["java_extra"]) if p.get("java_extra") else ""
        (folder / "Solution.java").write_text(
            f"class Solution {{\n    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }"
            + java_extra
            + "\n}\n",
            encoding="utf-8",
        )

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} monotonic-stack problems (72-100) cleanly.")


if __name__ == "__main__":
    main()
