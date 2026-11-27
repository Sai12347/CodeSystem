#!/usr/bin/env python3
"""Generate prefix-sums problems 73-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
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


def _rand_ints(n: int, lo: int, hi: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_perm(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    arr = list(range(1, n + 1))
    rng.shuffle(arr)
    return arr


def _rand_str(n: int, alphabet: str, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


def _rand_meetings(q: int, days: int, max_span: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        s = rng.randint(1, days)
        e = min(days, s + rng.randint(0, max_span))
        res.append([s, e])
    return res


def _rand_range_updates(q: int, n: int, lo: int, hi: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        a = rng.randint(0, n - 1)
        b = rng.randint(0, n - 1)
        if a > b:
            a, b = b, a
        res.append([a, b, rng.randint(lo, hi)])
    return res


def _rand_2d_updates(q: int, m: int, n: int, lo: int, hi: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        r1 = rng.randint(0, m - 1)
        r2 = rng.randint(0, m - 1)
        if r1 > r2:
            r1, r2 = r2, r1
        c1 = rng.randint(0, n - 1)
        c2 = rng.randint(0, n - 1)
        if c1 > c2:
            c1, c2 = c2, c1
        res.append([r1, c1, r2, c2, rng.randint(lo, hi)])
    return res


def _rand_2d_rects(q: int, m: int, n: int, seed: int) -> list[list[int]]:
    rng = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        r1 = rng.randint(0, m - 1)
        r2 = rng.randint(0, m - 1)
        if r1 > r2:
            r1, r2 = r2, r1
        c1 = rng.randint(0, n - 1)
        c2 = rng.randint(0, n - 1)
        if c1 > c2:
            c1, c2 = c2, c1
        res.append([r1, c1, r2, c2])
    return res


def _rand_arith_updates(
    q: int, n: int, f_lo: int, f_hi: int, s_lo: int, s_hi: int, seed: int
) -> list[list[int]]:
    rng = random.Random(seed)
    res: list[list[int]] = []
    for _ in range(q):
        a = rng.randint(0, n - 1)
        b = rng.randint(0, n - 1)
        if a > b:
            a, b = b, a
        res.append([a, b, rng.randint(f_lo, f_hi), rng.randint(s_lo, s_hi)])
    return res


def _gen_non_overlapping_grid_rects(
    rows: int, cols: int, cell_w: int, cell_h: int, seed: int, keep_prob: float = 0.7
) -> tuple[int, list[list[int]]]:
    rng = random.Random(seed)
    rects: list[list[int]] = []
    for r in range(rows):
        for c in range(cols):
            if rng.random() <= keep_prob:
                sx = c * cell_w + rng.randint(0, max(0, cell_w - 2))
                ex = rng.randint(sx + 1, (c + 1) * cell_w)
                sy = r * cell_h + rng.randint(0, max(0, cell_h - 2))
                ey = rng.randint(sy + 1, (r + 1) * cell_h)
                rects.append([sx, sy, ex, ey])
    rng.shuffle(rects)
    n = max(rows * cell_h, cols * cell_w)
    return n, rects


def _assert_non_overlapping(n: int, rects: list[list[int]]) -> None:
    for sx, sy, ex, ey in rects:
        assert 0 <= sx < ex <= n and 0 <= sy < ey <= n, f"Out of bounds rect {(sx, sy, ex, ey)} for n={n}"
    for i in range(len(rects)):
        ax1, ay1, ax2, ay2 = rects[i]
        for j in range(i + 1, len(rects)):
            bx1, by1, bx2, by2 = rects[j]
            overlap_x = ax1 < bx2 and bx1 < ax2
            overlap_y = ay1 < by2 and by1 < ay2
            assert not (overlap_x and overlap_y), f"Overlapping rects {rects[i]} and {rects[j]}"


_N74_BIG, _R74_BIG = _gen_non_overlapping_grid_rects(12, 12, 10, 10, 7409, keep_prob=0.65)


TASKS = [
    # -----------------------------------------------------------------------
    # 73. Count Days Without Meetings
    # -----------------------------------------------------------------------
    {
        "slug": "73-count-days-without-meetings",
        "title": "Count Days Without Meetings",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "You are given a positive integer `days` representing the total number of days an employee is available for work (numbered `1` through `days`), "
            "and a 2D integer array `meetings` where `meetings[i] = [start_i, end_i]` denotes a scheduled meeting covering all days from `start_i` to `end_i` inclusive. "
            "Meetings may overlap or touch. Return the total number of days in `1..days` during which no meeting is scheduled."
        ),
        "cons": [
            "1 <= days <= 10^9",
            "1 <= meetings.length <= 10^5",
            "meetings[i].length == 2",
            "1 <= meetings[i][0] <= meetings[i][1] <= days",
        ],
        "hints": [
            "Because `days` can be as large as `10^9`, allocating a dense difference array of size `days` is infeasible; instead, think in terms of sparse sweep-line events or sorted intervals.",
            "Sort meetings by start day and merge overlapping ranges to count total busy days, then subtract from `days`.",
        ],
        "explanations": [
            "Meetings cover days 1-3, 5-7, and 9-10, leaving days 4 and 8 free (2 days).",
            "The intervals [1, 3] and [2, 4] merge into [1, 4], leaving only day 5 free (1 day).",
            "A single meeting spans [1, 6], covering all 6 days so 0 days are free.",
        ],
        "time": "O(m log m)",
        "space": "O(m)",
        "method": "countDays",
        "params": [("days", "int"), ("meetings", "int[][]")],
        "ret": "int",
        "py": """        intervals = sorted(meetings)
        covered = 0
        cur_s, cur_e = intervals[0]
        for s, e in intervals[1:]:
            if s <= cur_e:
                if e > cur_e:
                    cur_e = e
            else:
                covered += cur_e - cur_s + 1
                cur_s, cur_e = s, e
        covered += cur_e - cur_s + 1
        return days - covered""",
        "java": """        int[][] intervals = meetings.clone();
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        int covered = 0;
        int curS = intervals[0][0];
        int curE = intervals[0][1];
        for (int i = 1; i < intervals.length; i++) {
            int s = intervals[i][0];
            int e = intervals[i][1];
            if (s <= curE) {
                if (e > curE) {
                    curE = e;
                }
            } else {
                covered += curE - curS + 1;
                curS = s;
                curE = e;
            }
        }
        covered += curE - curS + 1;
        return days - covered;""",
        "brute": """        diff = defaultdict(int)
        for s, e in meetings:
            diff[s] += 1
            diff[e + 1] -= 1
        pts = sorted(diff.keys())
        active = 0
        covered = 0
        for i in range(len(pts)):
            if i > 0 and active > 0:
                covered += pts[i] - pts[i - 1]
            active += diff[pts[i]]
        return days - covered""",
        "visible": [
            {"days": 10, "meetings": [[5, 7], [1, 3], [9, 10]]},
            {"days": 5, "meetings": [[2, 4], [1, 3]]},
            {"days": 6, "meetings": [[1, 6]]},
        ],
        "hidden": [
            {"days": 1, "meetings": [[1, 1]]},
            {"days": 8, "meetings": [[3, 4], [4, 8], [2, 5], [3, 8]]},
            {"days": 1000000000, "meetings": [[1, 1], [1000000000, 1000000000]]},
            {"days": 1000000000, "meetings": [[2, 999999999], [1, 500000000], [499999999, 1000000000]]},
            {"days": 20, "meetings": [[2, 3], [5, 5], [7, 10], [10, 12], [15, 18]]},
            {"days": 15, "meetings": [[1, 10], [2, 3], [4, 5], [6, 9], [1, 10]]},
            {"days": 50, "meetings": [[10, 20], [10, 20], [30, 40], [21, 29]]},
            {"days": 100, "meetings": [[1, 1], [3, 3], [5, 5], [7, 7], [9, 9], [2, 8]]},
            {"days": 50000, "meetings": _rand_meetings(800, 50000, 80, 7309)},
        ],
    },
    # -----------------------------------------------------------------------
    # 74. Check if Grid can be Cut into Sections
    # -----------------------------------------------------------------------
    {
        "slug": "74-check-if-grid-can-be-cut-into-sections",
        "title": "Check if Grid can be Cut into Sections",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given an integer `n` representing an `n x n` grid and a 2D integer array `rectangles` where "
            "`rectangles[i] = [startx, starty, endx, endy]` represents an axis-aligned rectangle with bottom-left corner `(startx, starty)` and top-right corner `(endx, endy)`. "
            "No two rectangles overlap (they may touch along edges or corners). "
            "Determine if it is possible to make either two horizontal cuts or two vertical cuts on the grid such that each of the resulting three sections contains at least one rectangle and every rectangle belongs entirely to one section (no cut passes through the interior of any rectangle)."
        ),
        "cons": [
            "3 <= n <= 10^9",
            "3 <= rectangles.length <= 10^5",
            "rectangles[i].length == 4",
            "0 <= startx < endx <= n",
            "0 <= starty < endy <= n",
            "No two rectangles overlap.",
        ],
        "hints": [
            "Horizontal and vertical cuts are independent: project the rectangles onto the x-axis as `[startx, endx]` intervals and onto the y-axis as `[starty, endy]` intervals.",
            "On a single axis, sort the intervals by start coordinate and track the running maximum end. Each time the next interval starts at or after the running maximum end, a valid non-slicing cut exists between the two groups; check if at least 2 cuts exist on either axis.",
        ],
        "explanations": [
            "Two horizontal cuts at y = 2 and y = 4 split the rectangles into three non-empty sections without slicing any rectangle.",
            "Two vertical cuts at x = 2 and x = 3 separate the rectangles into three non-empty vertical sections.",
            "Merging intervals leaves at most 1 valid vertical cut (x = 3) and 1 valid horizontal cut (y = 2), so 2 cuts in one direction are impossible.",
        ],
        "time": "O(m log m)",
        "space": "O(m)",
        "method": "checkValidCuts",
        "params": [("n", "int"), ("rectangles", "int[][]")],
        "ret": "boolean",
        "py": """        def can_cut(intervals: List[tuple]) -> bool:
            intervals.sort()
            cuts = 0
            max_end = intervals[0][1]
            for s, e in intervals[1:]:
                if s >= max_end:
                    cuts += 1
                    if cuts >= 2:
                        return True
                if e > max_end:
                    max_end = e
            return False

        xs = [(r[0], r[2]) for r in rectangles]
        if can_cut(xs):
            return True
        ys = [(r[1], r[3]) for r in rectangles]
        return can_cut(ys)""",
        "java": """        int m = rectangles.length;
        int[][] xs = new int[m][2];
        int[][] ys = new int[m][2];
        for (int i = 0; i < m; i++) {
            xs[i][0] = rectangles[i][0];
            xs[i][1] = rectangles[i][2];
            ys[i][0] = rectangles[i][1];
            ys[i][1] = rectangles[i][3];
        }
        return canCut(xs) || canCut(ys);
    }

    private boolean canCut(int[][] intervals) {
        Arrays.sort(intervals, (a, b) -> Integer.compare(a[0], b[0]));
        int cuts = 0;
        int maxEnd = intervals[0][1];
        for (int i = 1; i < intervals.length; i++) {
            if (intervals[i][0] >= maxEnd) {
                cuts++;
                if (cuts >= 2) {
                    return true;
                }
            }
            if (intervals[i][1] > maxEnd) {
                maxEnd = intervals[i][1];
            }
        }
        return false;""",
        "brute": """        def check_axis(ivs):
            cands = sorted(set(e for _, e in ivs))
            valid = []
            for c in cands:
                if any(s < c < e for s, e in ivs):
                    continue
                has_left = any(e <= c for _, e in ivs)
                has_right = any(s >= c for s, _ in ivs)
                if has_left and has_right:
                    valid.append(c)
            if len(valid) < 2:
                return False
            c1, c2 = valid[0], valid[-1]
            return any(c1 <= s and e <= c2 for s, e in ivs)

        xs = [(r[0], r[2]) for r in rectangles]
        ys = [(r[1], r[3]) for r in rectangles]
        return check_axis(xs) or check_axis(ys)""",
        "visible": [
            {"n": 5, "rectangles": [[1, 0, 5, 2], [0, 2, 2, 4], [3, 2, 5, 3], [0, 4, 4, 5]]},
            {"n": 4, "rectangles": [[0, 0, 1, 1], [2, 0, 3, 4], [0, 2, 2, 3], [3, 0, 4, 3]]},
            {"n": 4, "rectangles": [[0, 2, 2, 4], [1, 0, 3, 2], [2, 2, 3, 4], [3, 0, 4, 2], [3, 2, 4, 4]]},
        ],
        "hidden": [
            {"n": 3, "rectangles": [[0, 0, 1, 3], [1, 0, 2, 3], [2, 0, 3, 3]]},
            {"n": 3, "rectangles": [[0, 0, 3, 1], [0, 1, 3, 2], [0, 2, 3, 3]]},
            {"n": 6, "rectangles": [[0, 0, 2, 2], [2, 1, 4, 3], [4, 2, 6, 4]]},
            {"n": 6, "rectangles": [[0, 0, 3, 2], [3, 0, 6, 2], [0, 2, 6, 4]]},
            {"n": 10, "rectangles": [[0, 0, 5, 3], [5, 0, 10, 4], [0, 3, 5, 10], [5, 4, 10, 10]]},
            {"n": 1000000000, "rectangles": [[0, 0, 10, 10], [500000000, 0, 500000010, 10], [999999990, 0, 1000000000, 10]]},
            {"n": 8, "rectangles": [[0, 0, 4, 2], [4, 0, 8, 4], [0, 2, 3, 8], [3, 4, 8, 8]]},
            {"n": 9, "rectangles": [[0, 0, 3, 3], [3, 0, 6, 3], [6, 0, 9, 3], [0, 3, 9, 6]]},
            {"n": _N74_BIG, "rectangles": _R74_BIG},
        ],
    },
    # -----------------------------------------------------------------------
    # 75. Smallest Rotation with Highest Score
    # -----------------------------------------------------------------------
    {
        "slug": "75-smallest-rotation-with-highest-score",
        "title": "Smallest Rotation with Highest Score",
        "difficulty": "Hard",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Goldman Sachs", "Amazon"],
        "desc": (
            "You are given an integer array `nums` of length `n` with `0 <= nums[i] < n`. "
            "You may rotate `nums` to the left by a non-negative integer `k` (`0 <= k < n`), producing `rotated` where `rotated[(i - k + n) % n] = nums[i]`. "
            "After rotating, each index `j` (`0 <= j < n`) awards `1` point if `rotated[j] <= j`, and `0` points otherwise. "
            "Return the smallest rotation index `k` that achieves the highest possible score."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] < nums.length",
        ],
        "hints": [
            "For each element `nums[i]`, determine the cyclic interval of rotation values `k` where its rotated index is at least `nums[i]`.",
            "Equivalently, track the score delta `change[k] = score(k) - score(k - 1)`: every step `k` wraps index `0` to `n - 1` (`+1`), while element `i` loses its point when rotating from index `nums[i]` to `nums[i] - 1` at `k = (i - nums[i] + 1 + n) % n` (`-1`).",
        ],
        "explanations": [
            "Scores for k = 0..4 are [2, 3, 3, 4, 3]; k = 3 gives the maximum score of 4.",
            "Scores for k = 0..4 are [3, 3, 3, 3, 3]; the smallest k achieving the maximum score of 3 is 0.",
            "All zeros always satisfy rotated[j] <= j for every rotation, so k = 0 is the smallest optimal rotation.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "bestRotation",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        bad = [0] * n
        for i, v in enumerate(nums):
            bad[(i - v + 1 + n) % n] -= 1
        best_score = -n
        best_k = 0
        cur = 0
        for k in range(n):
            cur += bad[k] + (1 if k > 0 else 0)
            if cur > best_score:
                best_score = cur
                best_k = k
        return best_k""",
        "java": """        int n = nums.length;
        int[] bad = new int[n];
        for (int i = 0; i < n; i++) {
            int idx = (i - nums[i] + 1 + n) % n;
            bad[idx]--;
        }
        int bestScore = Integer.MIN_VALUE;
        int bestK = 0;
        int cur = 0;
        for (int k = 0; k < n; k++) {
            cur += bad[k] + (k > 0 ? 1 : 0);
            if (cur > bestScore) {
                bestScore = cur;
                bestK = k;
            }
        }
        return bestK;""",
        "brute": """        n = len(nums)
        best_score = -1
        best_k = 0
        for k in range(n):
            score = 0
            for j in range(n):
                if nums[(j + k) % n] <= j:
                    score += 1
            if score > best_score:
                best_score = score
                best_k = k
        return best_k""",
        "visible": [
            {"nums": [2, 3, 1, 4, 0]},
            {"nums": [1, 3, 0, 2, 4]},
            {"nums": [0, 0, 0]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1, 0]},
            {"nums": [0, 1, 2, 3, 4]},
            {"nums": [4, 3, 2, 1, 0]},
            {"nums": [4, 4, 4, 4, 4]},
            {"nums": [2, 2, 2, 2, 2]},
            {"nums": [3, 0, 1, 2, 4, 5, 0, 2]},
            {"nums": [5, 4, 3, 2, 1, 0, 5, 4, 3]},
            {"nums": _rand_ints(600, 0, 599, 7509)},
        ],
    },
    # -----------------------------------------------------------------------
    # 76. Range XOR Updates on Array
    # -----------------------------------------------------------------------
    {
        "slug": "76-range-xor-updates-final-array",
        "title": "Range XOR Updates on Array",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given a positive integer `n` and a 2D integer array `updates` where each entry `updates[i] = [l, r, val]` describes a range bitwise-XOR operation. "
            "Starting from an all-zero integer array `arr` of length `n`, for each update replace `arr[j]` with `arr[j] ^ val` for every index `j` satisfying `l <= j <= r`. "
            "Return the resulting array after applying all updates."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "0 <= updates.length <= 10^5",
            "updates[i].length == 3",
            "0 <= l <= r < n",
            "0 <= val <= 10^9",
        ],
        "hints": [
            "Bitwise XOR is its own inverse (`x ^ val ^ val == x`), so a range XOR can be represented with a difference array just like range addition.",
            "For each `[l, r, val]`, XOR `diff[l]` with `val` and `diff[r + 1]` with `val`, then take the running prefix XOR of `diff`.",
        ],
        "explanations": [
            "Applying [1,3,2] gives [0,2,2,2,0], [2,4,3] gives [0,2,1,1,3], and [0,2,1] gives [1,3,0,1,3].",
            "XORing the entire range [0, 3] by 5 twice cancels out completely, returning [0, 0, 0, 0].",
            "With no updates, the array remains [0, 0, 0].",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "rangeXorUpdates",
        "params": [("n", "int"), ("updates", "int[][]")],
        "ret": "int[]",
        "py": """        diff = [0] * (n + 1)
        for l, r, val in updates:
            diff[l] ^= val
            diff[r + 1] ^= val
        res = [0] * n
        cur = 0
        for i in range(n):
            cur ^= diff[i]
            res[i] = cur
        return res""",
        "java": """        int[] diff = new int[n + 1];
        for (int[] u : updates) {
            diff[u[0]] ^= u[2];
            diff[u[1] + 1] ^= u[2];
        }
        int[] res = new int[n];
        int cur = 0;
        for (int i = 0; i < n; i++) {
            cur ^= diff[i];
            res[i] = cur;
        }
        return res;""",
        "brute": """        res = [0] * n
        for l, r, val in updates:
            for i in range(l, r + 1):
                res[i] ^= val
        return res""",
        "visible": [
            {"n": 5, "updates": [[1, 3, 2], [2, 4, 3], [0, 2, 1]]},
            {"n": 4, "updates": [[0, 3, 5], [0, 3, 5]]},
            {"n": 3, "updates": []},
        ],
        "hidden": [
            {"n": 1, "updates": [[0, 0, 42]]},
            {"n": 1, "updates": [[0, 0, 7], [0, 0, 7]]},
            {"n": 6, "updates": [[0, 0, 1], [5, 5, 2], [0, 5, 3]]},
            {"n": 5, "updates": [[0, 4, 1000000000], [1, 3, 999999999]]},
            {"n": 7, "updates": [[0, 6, 0], [2, 4, 0]]},
            {"n": 8, "updates": [[0, 3, 15], [2, 5, 10], [4, 7, 5], [1, 6, 3]]},
            {"n": 4, "updates": [[0, 1, 8], [1, 2, 4], [2, 3, 2], [0, 3, 1]]},
            {"n": 10, "updates": [[3, 3, 11], [3, 3, 22], [3, 3, 33]]},
            {"n": 600, "updates": _rand_range_updates(500, 600, 0, 1000000000, 7609)},
        ],
    },
    # -----------------------------------------------------------------------
    # 77. Maximum Value After Range Additions
    # -----------------------------------------------------------------------
    {
        "slug": "77-range-add-then-max-element",
        "title": "Maximum Value After Range Additions",
        "difficulty": "Easy",
        "subtopic": "Difference Array",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs", "Oracle"],
        "desc": (
            "You are given a positive integer `n` and a 2D integer array `updates` where each entry `updates[i] = [l, r, val]` adds `val` to every element in the inclusive index range `[l, r]`. "
            "Starting from an all-zero array of length `n`, apply all updates and return the maximum element value in the final array as a 64-bit integer (`long`)."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "0 <= updates.length <= 10^5",
            "updates[i].length == 3",
            "0 <= l <= r < n",
            "-10^9 <= val <= 10^9",
        ],
        "hints": [
            "Record each range addition `[l, r, val]` in O(1) using a 64-bit difference array: `diff[l] += val` and `diff[r + 1] -= val`.",
            "Reconstruct the final array values via prefix sum and track the maximum, remembering that all final values can be negative if negative updates cover the whole array.",
        ],
        "explanations": [
            "The final array is [100, 200, 300, 200, 100], whose maximum element is 300.",
            "The final array is [-5, -7, -7, -5], whose maximum element is -5.",
            "No updates are applied, so every element is 0 and the maximum is 0.",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "maxAfterRangeAdditions",
        "params": [("n", "int"), ("updates", "int[][]")],
        "ret": "long",
        "py": """        diff = [0] * (n + 1)
        for l, r, val in updates:
            diff[l] += val
            diff[r + 1] -= val
        cur = 0
        best = None
        for i in range(n):
            cur += diff[i]
            if best is None or cur > best:
                best = cur
        return best""",
        "java": """        long[] diff = new long[n + 1];
        for (int[] u : updates) {
            diff[u[0]] += u[2];
            diff[u[1] + 1] -= u[2];
        }
        long cur = 0;
        long best = Long.MIN_VALUE;
        for (int i = 0; i < n; i++) {
            cur += diff[i];
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "brute": """        arr = [0] * n
        for l, r, val in updates:
            for i in range(l, r + 1):
                arr[i] += val
        return max(arr)""",
        "visible": [
            {"n": 5, "updates": [[0, 2, 100], [1, 4, 100], [2, 3, 100]]},
            {"n": 4, "updates": [[0, 3, -5], [1, 2, -2]]},
            {"n": 3, "updates": []},
        ],
        "hidden": [
            {"n": 1, "updates": [[0, 0, -1000000000]]},
            {"n": 1, "updates": [[0, 0, 1000000000], [0, 0, 1000000000], [0, 0, 1000000000]]},
            {"n": 5, "updates": [[0, 4, -10], [2, 2, 5]]},
            {"n": 6, "updates": [[0, 5, 1000000000], [1, 4, 1000000000], [2, 3, 1000000000]]},
            {"n": 6, "updates": [[0, 5, -1000000000], [0, 5, -1000000000], [0, 5, -1000000000]]},
            {"n": 7, "updates": [[0, 2, 10], [4, 6, 10], [1, 5, -5]]},
            {"n": 4, "updates": [[0, 3, 7], [0, 3, -7]]},
            {"n": 8, "updates": [[7, 7, 50], [0, 6, 49]]},
            {"n": 600, "updates": _rand_range_updates(500, 600, -1000000, 1000000, 7709)},
        ],
    },
    # -----------------------------------------------------------------------
    # 78. Maximum Cell After 2D Submatrix Additions
    # -----------------------------------------------------------------------
    {
        "slug": "78-max-cell-after-2d-range-additions",
        "title": "Maximum Cell After 2D Submatrix Additions",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Meta", "Adobe"],
        "desc": (
            "You are given integers `m` and `n` specifying the dimensions of an `m x n` matrix initialized to all zeros, "
            "and a 2D integer array `updates` where each entry `updates[i] = [r1, c1, r2, c2, val]` adds `val` to every cell `(r, c)` with `r1 <= r <= r2` and `c1 <= c <= c2`. "
            "Return the maximum value of any cell in the matrix after all updates are applied (`long`)."
        ),
        "cons": [
            "1 <= m, n <= 500",
            "0 <= updates.length <= 10^5",
            "updates[i].length == 5",
            "0 <= r1 <= r2 < m",
            "0 <= c1 <= c2 < n",
            "-10^9 <= val <= 10^9",
        ],
        "hints": [
            "Use a 2D difference array of size `(m + 2) x (n + 2)` with 1-based indexing so every update touches only 4 corners.",
            "For `[r1, c1, r2, c2, val]`, add `val` at `(r1+1, c1+1)` and `(r2+2, c2+2)` and subtract `val` at `(r1+1, c2+2)` and `(r2+2, c1+1)`, then run a 2D prefix sum.",
        ],
        "explanations": [
            "The two submatrix additions overlap at cell (1, 1), producing 2 + 3 = 5, which is the maximum.",
            "Row 0 cells become -5 and row 1 cells become -4, so the maximum cell value is -4.",
            "With no updates, every cell remains 0.",
        ],
        "time": "O(m * n + q)",
        "space": "O(m * n)",
        "method": "maxCellAfter2DAdditions",
        "params": [("m", "int"), ("n", "int"), ("updates", "int[][]")],
        "ret": "long",
        "py": """        diff = [[0] * (n + 2) for _ in range(m + 2)]
        for r1, c1, r2, c2, val in updates:
            diff[r1 + 1][c1 + 1] += val
            diff[r1 + 1][c2 + 2] -= val
            diff[r2 + 2][c1 + 1] -= val
            diff[r2 + 2][c2 + 2] += val
        best = None
        for r in range(1, m + 1):
            row = diff[r]
            prev = diff[r - 1]
            for c in range(1, n + 1):
                row[c] += prev[c] + row[c - 1] - prev[c - 1]
                if best is None or row[c] > best:
                    best = row[c]
        return best""",
        "java": """        long[][] diff = new long[m + 2][n + 2];
        for (int[] u : updates) {
            int r1 = u[0] + 1, c1 = u[1] + 1, r2 = u[2] + 1, c2 = u[3] + 1;
            long val = u[4];
            diff[r1][c1] += val;
            diff[r1][c2 + 1] -= val;
            diff[r2 + 1][c1] -= val;
            diff[r2 + 1][c2 + 1] += val;
        }
        long best = Long.MIN_VALUE;
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                diff[r][c] += diff[r - 1][c] + diff[r][c - 1] - diff[r - 1][c - 1];
                if (diff[r][c] > best) {
                    best = diff[r][c];
                }
            }
        }
        return best;""",
        "brute": """        grid = [[0] * n for _ in range(m)]
        for r1, c1, r2, c2, val in updates:
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    grid[r][c] += val
        return max(max(row) for row in grid)""",
        "visible": [
            {"m": 3, "n": 3, "updates": [[0, 0, 1, 1, 2], [1, 1, 2, 2, 3]]},
            {"m": 2, "n": 2, "updates": [[0, 0, 1, 1, -4], [0, 0, 0, 1, -1]]},
            {"m": 2, "n": 3, "updates": []},
        ],
        "hidden": [
            {"m": 1, "n": 1, "updates": [[0, 0, 0, 0, -999999999]]},
            {"m": 1, "n": 5, "updates": [[0, 0, 0, 4, 1000000000], [0, 2, 0, 4, 1000000000], [0, 3, 0, 3, 1000000000]]},
            {"m": 5, "n": 1, "updates": [[0, 0, 4, 0, -10], [2, 0, 3, 0, 8]]},
            {"m": 4, "n": 4, "updates": [[0, 0, 3, 3, 5], [1, 1, 2, 2, -5], [0, 0, 0, 0, 1]]},
            {"m": 3, "n": 4, "updates": [[0, 0, 2, 3, -1000000000], [0, 0, 2, 3, -1000000000], [0, 0, 2, 3, -1000000000]]},
            {"m": 4, "n": 5, "updates": [[3, 4, 3, 4, 9], [0, 0, 2, 3, 8]]},
            {"m": 5, "n": 5, "updates": [[0, 0, 4, 4, 1], [1, 1, 3, 3, 1], [2, 2, 2, 2, 1]]},
            {"m": 6, "n": 6, "updates": [[0, 0, 5, 2, 10], [0, 3, 5, 5, 10], [2, 0, 3, 5, -4]]},
            {"m": 40, "n": 40, "updates": _rand_2d_updates(300, 40, 40, -1000000, 1000000, 7809)},
        ],
    },
    # -----------------------------------------------------------------------
    # 79. Count Grid Cells Covered At Least K Times
    # -----------------------------------------------------------------------
    {
        "slug": "79-count-cells-covered-at-least-k-times-2d",
        "title": "Count Grid Cells Covered At Least K Times",
        "difficulty": "Medium",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Uber", "Salesforce"],
        "desc": (
            "You are given the dimensions `m` and `n` of an `m x n` grid, a 2D integer array `rects` where each rectangle `rects[i] = [r1, c1, r2, c2]` covers every cell `(r, c)` with `r1 <= r <= r2` and `c1 <= c <= c2`, and a positive integer `k`. "
            "Return the number of grid cells that are covered by at least `k` rectangles."
        ),
        "cons": [
            "1 <= m, n <= 500",
            "0 <= rects.length <= 10^5",
            "rects[i].length == 4",
            "0 <= r1 <= r2 < m",
            "0 <= c1 <= c2 < n",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Each rectangle adds `+1` to its submatrix; record all rectangles in O(1) each using a 2D difference array.",
            "Compute the 2D prefix sum to recover the exact coverage count of every cell, then count how many cells have coverage `>= k`.",
        ],
        "explanations": [
            "Column 1 cells (0,1), (1,1), and (2,1) are covered 2, 3, and 2 times respectively; all other cells have count <= 1, giving 3 cells.",
            "Both rectangles cover the entire 2x2 grid, so all 4 cells have coverage 2 >= 2.",
            "The single rectangle gives coverage at most 1, so 0 cells reach k = 2.",
        ],
        "time": "O(m * n + q)",
        "space": "O(m * n)",
        "method": "countCoveredCells",
        "params": [("m", "int"), ("n", "int"), ("rects", "int[][]"), ("k", "int")],
        "ret": "int",
        "py": """        diff = [[0] * (n + 2) for _ in range(m + 2)]
        for r1, c1, r2, c2 in rects:
            diff[r1 + 1][c1 + 1] += 1
            diff[r1 + 1][c2 + 2] -= 1
            diff[r2 + 2][c1 + 1] -= 1
            diff[r2 + 2][c2 + 2] += 1
        ans = 0
        for r in range(1, m + 1):
            row = diff[r]
            prev = diff[r - 1]
            for c in range(1, n + 1):
                row[c] += prev[c] + row[c - 1] - prev[c - 1]
                if row[c] >= k:
                    ans += 1
        return ans""",
        "java": """        int[][] diff = new int[m + 2][n + 2];
        for (int[] rect : rects) {
            int r1 = rect[0] + 1, c1 = rect[1] + 1, r2 = rect[2] + 1, c2 = rect[3] + 1;
            diff[r1][c1]++;
            diff[r1][c2 + 1]--;
            diff[r2 + 1][c1]--;
            diff[r2 + 1][c2 + 1]++;
        }
        int ans = 0;
        for (int r = 1; r <= m; r++) {
            for (int c = 1; c <= n; c++) {
                diff[r][c] += diff[r - 1][c] + diff[r][c - 1] - diff[r - 1][c - 1];
                if (diff[r][c] >= k) {
                    ans++;
                }
            }
        }
        return ans;""",
        "brute": """        grid = [[0] * n for _ in range(m)]
        for r1, c1, r2, c2 in rects:
            for r in range(r1, r2 + 1):
                for c in range(c1, c2 + 1):
                    grid[r][c] += 1
        return sum(1 for row in grid for v in row if v >= k)""",
        "visible": [
            {"m": 3, "n": 3, "rects": [[0, 0, 1, 1], [1, 1, 2, 2], [0, 1, 2, 1]], "k": 2},
            {"m": 2, "n": 2, "rects": [[0, 0, 1, 1], [0, 0, 1, 1]], "k": 2},
            {"m": 3, "n": 3, "rects": [[0, 0, 0, 2]], "k": 2},
        ],
        "hidden": [
            {"m": 1, "n": 1, "rects": [[0, 0, 0, 0]], "k": 1},
            {"m": 3, "n": 3, "rects": [], "k": 1},
            {"m": 4, "n": 4, "rects": [[0, 0, 3, 3], [1, 1, 2, 2], [1, 1, 2, 2]], "k": 3},
            {"m": 4, "n": 4, "rects": [[0, 0, 3, 3], [1, 1, 2, 2], [1, 1, 2, 2]], "k": 4},
            {"m": 1, "n": 6, "rects": [[0, 0, 0, 3], [0, 2, 0, 5], [0, 1, 0, 4]], "k": 2},
            {"m": 6, "n": 1, "rects": [[0, 0, 2, 0], [2, 0, 4, 0], [4, 0, 5, 0]], "k": 2},
            {"m": 5, "n": 5, "rects": [[0, 0, 4, 0], [0, 0, 0, 4], [4, 0, 4, 4], [0, 4, 4, 4]], "k": 2},
            {"m": 5, "n": 5, "rects": [[0, 0, 4, 0], [0, 0, 0, 4], [4, 0, 4, 4], [0, 4, 4, 4]], "k": 1},
            {"m": 40, "n": 40, "rects": _rand_2d_rects(300, 40, 40, 7909), "k": 35},
        ],
    },
    # -----------------------------------------------------------------------
    # 80. Minimum Number of Increments on Subarrays to Form a Target Array
    # -----------------------------------------------------------------------
    {
        "slug": "80-minimum-number-of-increments-on-subarrays-to-form-target",
        "title": "Minimum Number of Increments on Subarrays to Form a Target Array",
        "difficulty": "Hard",
        "subtopic": "Difference Array",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an integer array `target` of positive integers. You also have an array `initial` of the same length with all elements initially set to `0`. "
            "In one operation, you may choose any contiguous subarray of `initial` and increment every element in that subarray by `1`. "
            "Return the minimum number of operations required to transform `initial` into `target`."
        ),
        "cons": [
            "1 <= target.length <= 10^5",
            "1 <= target[i] <= 10^4",
        ],
        "hints": [
            "View each subarray increment on `[l, r]` in the difference array `d`: it adds `+1` at `d[l]` and `-1` at `d[r + 1]`.",
            "Every positive jump `max(0, target[i] - target[i - 1])` (starting from `target[-1] = 0`) requires starting that many new increment operations, while decreases can simply end existing operations for free.",
        ],
        "explanations": [
            "Increment [0..4], then [1..3], then [2..2] to reach [1, 2, 3, 2, 1] in 3 operations.",
            "Start 3 operations at index 0 (covering [0..3], [0..0], [0..0]) and 1 new operation at index 3: 3 + 1 = 4.",
            "Start 3 operations at index 0 and 4 additional operations when rising from 1 to 5 at index 2: 3 + 4 = 7.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minNumberOperations",
        "params": [("target", "int[]")],
        "ret": "int",
        "py": """        ans = target[0]
        for i in range(1, len(target)):
            if target[i] > target[i - 1]:
                ans += target[i] - target[i - 1]
        return ans""",
        "java": """        int ans = target[0];
        for (int i = 1; i < target.length; i++) {
            if (target[i] > target[i - 1]) {
                ans += target[i] - target[i - 1];
            }
        }
        return ans;""",
        "brute": """        stack = [(0, len(target), 0)]
        ans = 0
        while stack:
            l, r, base = stack.pop()
            if l >= r:
                continue
            mn = min(target[l:r])
            ans += mn - base
            i = l
            while i < r:
                while i < r and target[i] == mn:
                    i += 1
                j = i
                while j < r and target[j] > mn:
                    j += 1
                if i < j:
                    stack.append((i, j, mn))
                i = j
        return ans""",
        "visible": [
            {"target": [1, 2, 3, 2, 1]},
            {"target": [3, 1, 1, 2]},
            {"target": [3, 1, 5, 4, 2]},
        ],
        "hidden": [
            {"target": [1]},
            {"target": [10000]},
            {"target": [5, 5, 5, 5, 5]},
            {"target": [1, 2, 3, 4, 5, 6]},
            {"target": [6, 5, 4, 3, 2, 1]},
            {"target": [1, 10, 1, 10, 1, 10]},
            {"target": [10, 1, 10, 1, 10, 1]},
            {"target": [2, 4, 2, 4, 6, 3, 5, 1, 8]},
            {"target": _rand_ints(800, 1, 10000, 8009)},
        ],
    },
    # -----------------------------------------------------------------------
    # 81. Second-Order Difference Array Arithmetic Updates
    # -----------------------------------------------------------------------
    {
        "slug": "81-second-order-difference-arithmetic-updates",
        "title": "Second-Order Difference Array Arithmetic Updates",
        "difficulty": "Hard",
        "subtopic": "Difference Array",
        "companies": ["Google", "Meta", "Goldman Sachs", "Uber"],
        "desc": (
            "You are given a positive integer `n` and a 2D integer array `updates` where each entry `updates[j] = [l, r, first, step]` defines an arithmetic progression range update. "
            "Starting from an all-zero 64-bit integer array `arr` of length `n`, for each update add `first + (i - l) * step` to `arr[i]` for every index `i` satisfying `l <= i <= r`. "
            "Return the final array `long[]` after all updates have been applied."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "0 <= updates.length <= 10^5",
            "updates[j].length == 4",
            "0 <= l <= r < n",
            "-10^6 <= first, step <= 10^6",
        ],
        "hints": [
            "The first-order difference of an arithmetic progression on `[l, r]` jumps by `+first` at `l`, adds constant `+step` on `[l + 1, r]`, and drops by `-last` at `r + 1`, where `last = first + (r - l) * step`.",
            "Taking one more difference yields only 4 point updates in a 2nd-order difference array `d2` of size `n + 2`: `d2[l] += first`, `d2[l + 1] += step - first`, `d2[r + 1] -= last + step`, and `d2[r + 2] += last` (which remains valid even when `l == r`). Take two prefix sums to recover `arr`.",
        ],
        "explanations": [
            "Adding 2, 5, 8, 11 to indices 1..4 produces [0, 2, 5, 8, 11].",
            "First update gives [1, 2, 3, 4, 0]; second adds [0, 0, 5, 3, 1], summing to [1, 2, 8, 7, 1].",
            "Single-element update adds 7 at index 2, and constant step-0 update adds 1 everywhere, yielding [1, 1, 8, 1].",
        ],
        "time": "O(n + q)",
        "space": "O(n)",
        "method": "applyArithmeticUpdates",
        "params": [("n", "int"), ("updates", "int[][]")],
        "ret": "long[]",
        "py": """        d2 = [0] * (n + 2)
        for l, r, first, step in updates:
            last = first + (r - l) * step
            d2[l] += first
            d2[l + 1] += step - first
            d2[r + 1] -= last + step
            d2[r + 2] += last
        ans = [0] * n
        cur1 = 0
        cur2 = 0
        for i in range(n):
            cur1 += d2[i]
            cur2 += cur1
            ans[i] = cur2
        return ans""",
        "java": """        long[] d2 = new long[n + 2];
        for (int[] u : updates) {
            int l = u[0], r = u[1];
            long first = u[2], step = u[3];
            long last = first + (long) (r - l) * step;
            d2[l] += first;
            d2[l + 1] += step - first;
            d2[r + 1] -= last + step;
            d2[r + 2] += last;
        }
        long[] ans = new long[n];
        long cur1 = 0;
        long cur2 = 0;
        for (int i = 0; i < n; i++) {
            cur1 += d2[i];
            cur2 += cur1;
            ans[i] = cur2;
        }
        return ans;""",
        "brute": """        ans = [0] * n
        for l, r, first, step in updates:
            for i in range(l, r + 1):
                ans[i] += first + (i - l) * step
        return ans""",
        "visible": [
            {"n": 5, "updates": [[1, 4, 2, 3]]},
            {"n": 5, "updates": [[0, 3, 1, 1], [2, 4, 5, -2]]},
            {"n": 4, "updates": [[2, 2, 7, 100], [0, 3, 1, 0]]},
        ],
        "hidden": [
            {"n": 1, "updates": [[0, 0, -5, 999]]},
            {"n": 2, "updates": [[0, 0, 3, 10], [1, 1, -4, -10], [0, 1, 1, 5]]},
            {"n": 3, "updates": [[0, 1, 2, 3], [1, 2, 4, -2], [2, 2, 9, 7]]},
            {"n": 6, "updates": []},
            {"n": 6, "updates": [[0, 5, 1000000, 1000000], [0, 5, 1000000, 1000000], [0, 5, 1000000, 1000000]]},
            {"n": 7, "updates": [[0, 5, 10, -3], [1, 6, -10, 3], [5, 5, 100, -50], [6, 6, -20, 40]]},
            {"n": 5, "updates": [[0, 4, 5, 2], [0, 4, -5, -2]]},
            {"n": 8, "updates": [[0, 1, 1, 1], [1, 2, 2, 2], [6, 7, 3, 3], [5, 6, 4, -4]]},
            {"n": 500, "updates": _rand_arith_updates(400, 500, -100000, 100000, -10000, 10000, 8109)},
        ],
    },
    # -----------------------------------------------------------------------
    # 82. Make Sum Divisible by P
    # -----------------------------------------------------------------------
    {
        "slug": "82-make-sum-divisible-by-p",
        "title": "Make Sum Divisible by P",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given an array of positive integers `nums` and a positive integer `p`. "
            "Remove the smallest contiguous subarray (possibly empty, but you are not allowed to remove the entire array) so that the sum of the remaining elements is divisible by `p`. "
            "Return the length of the smallest subarray that must be removed, or `-1` if it is impossible."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "1 <= p <= 10^9",
        ],
        "hints": [
            "Let `rem = sum(nums) % p`. If `rem == 0`, return `0`. Otherwise, removing subarray `nums[l..r]` makes the remaining sum divisible by `p` iff `sum(nums[l..r]) % p == rem`.",
            "Track the latest index for each prefix sum modulo `p` in a hash map; at index `i` with prefix remainder `cur`, look up `(cur - rem + p) % p`.",
        ],
        "explanations": [
            "Total sum is 10 (10 % 6 = 4). Removing the length-1 subarray [4] leaves sum 6, which is divisible by 6.",
            "Total sum is 16 (16 % 9 = 7). Removing [5, 2] of length 2 leaves sum 9, divisible by 9.",
            "Total sum is 6, which is already divisible by 3, so remove 0 elements.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minSubarray",
        "params": [("nums", "int[]"), ("p", "int")],
        "ret": "int",
        "py": """        rem = sum(nums) % p
        if rem == 0:
            return 0
        n = len(nums)
        last = {0: -1}
        cur = 0
        ans = n
        for i, x in enumerate(nums):
            cur = (cur + x) % p
            need = (cur - rem) % p
            if need in last:
                length = i - last[need]
                if length < ans:
                    ans = length
            last[cur] = i
        return ans if ans < n else -1""",
        "java": """        long total = 0;
        for (int x : nums) {
            total += x;
        }
        int rem = (int) (total % p);
        if (rem == 0) {
            return 0;
        }
        int n = nums.length;
        Map<Integer, Integer> last = new HashMap<>();
        last.put(0, -1);
        int cur = 0;
        int ans = n;
        for (int i = 0; i < n; i++) {
            cur = (int) ((cur + (long) nums[i]) % p);
            int need = (cur - rem + p) % p;
            Integer prev = last.get(need);
            if (prev != null) {
                int len = i - prev;
                if (len < ans) {
                    ans = len;
                }
            }
            last.put(cur, i);
        }
        return ans < n ? ans : -1;""",
        "brute": """        n = len(nums)
        total = sum(nums)
        rem = total % p
        if rem == 0:
            return 0
        ans = n
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % p == rem and (j - i + 1) < ans:
                    ans = j - i + 1
        return ans if ans < n else -1""",
        "visible": [
            {"nums": [3, 1, 4, 2], "p": 6},
            {"nums": [6, 3, 5, 2], "p": 9},
            {"nums": [1, 2, 3], "p": 3},
        ],
        "hidden": [
            {"nums": [1, 2, 3], "p": 7},
            {"nums": [1000000000, 1000000000, 1000000000], "p": 3},
            {"nums": [5], "p": 5},
            {"nums": [5], "p": 3},
            {"nums": [26, 19, 11, 14, 18, 4, 7, 1, 30, 23, 19, 8, 10, 6, 26, 3], "p": 26},
            {"nums": [4, 4, 2], "p": 7},
            {"nums": [8, 32, 31, 18, 34, 20, 21, 13, 1, 27, 23, 22, 11, 15, 30, 4, 2], "p": 148},
            {"nums": [1000000000, 999999999, 1000000000], "p": 1000000000},
            {"nums": _rand_ints(600, 1, 1000000, 8209), "p": 997},
        ],
    },
    # -----------------------------------------------------------------------
    # 83. Number of Sub-arrays With Odd Sum
    # -----------------------------------------------------------------------
    {
        "slug": "83-number-of-subarrays-with-odd-sum",
        "title": "Number of Sub-arrays With Odd Sum",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Bloomberg", "Apple"],
        "desc": (
            "Given an array of integers `arr`, return the number of contiguous subarrays whose sum is odd. "
            "Since the answer may be large, return it modulo `10^9 + 7`."
        ),
        "cons": [
            "1 <= arr.length <= 10^5",
            "1 <= arr[i] <= 100",
        ],
        "hints": [
            "A subarray `arr[l..r]` has an odd sum iff the prefix sums at `r + 1` and `l` have opposite parities (one even, one odd).",
            "Maintain counts `even` (initially `1` for the empty prefix) and `odd` (initially `0`); at each step, toggle the running parity and add the opposite parity count to the answer.",
        ],
        "explanations": [
            "The subarrays with odd sum are [1], [3], [5], and [1, 3, 5], giving 4.",
            "Every element is even, so every subarray has an even sum and the count is 0.",
            "There are 4 even prefix sums (including empty) and 4 odd prefix sums, forming 4 * 4 = 16 odd-sum subarrays.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numOfSubarrays",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        MOD = 1_000_000_007
        even = 1
        odd = 0
        parity = 0
        ans = 0
        for x in arr:
            parity ^= x & 1
            if parity:
                ans += even
                odd += 1
            else:
                ans += odd
                even += 1
        return ans % MOD""",
        "java": """        final long MOD = 1_000_000_007L;
        long even = 1;
        long odd = 0;
        int parity = 0;
        long ans = 0;
        for (int x : arr) {
            parity ^= (x & 1);
            if (parity == 1) {
                ans += even;
                odd++;
            } else {
                ans += odd;
                even++;
            }
        }
        return (int) (ans % MOD);""",
        "brute": """        MOD = 1_000_000_007
        n = len(arr)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += arr[j]
                if s & 1:
                    ans += 1
        return ans % MOD""",
        "visible": [
            {"arr": [1, 3, 5]},
            {"arr": [2, 4, 6]},
            {"arr": [1, 2, 3, 4, 5, 6, 7]},
        ],
        "hidden": [
            {"arr": [1]},
            {"arr": [2]},
            {"arr": [100, 100, 99, 99]},
            {"arr": [7, 7, 7, 7, 7]},
            {"arr": [2, 2, 1, 2, 2]},
            {"arr": [1, 1, 1, 1, 1, 1]},
            {"arr": [2, 1, 2, 1, 2, 1, 2]},
            {"arr": [99, 100, 1, 2, 3, 4, 5, 6, 7, 8, 9]},
            {"arr": _rand_ints(700, 1, 100, 8309)},
        ],
    },
    # -----------------------------------------------------------------------
    # 84. Count Subarrays With Median K
    # -----------------------------------------------------------------------
    {
        "slug": "84-count-subarrays-with-median-k",
        "title": "Count Subarrays With Median K",
        "difficulty": "Hard",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Meta", "Amazon", "Goldman Sachs"],
        "desc": (
            "You are given an array `nums` of length `n` consisting of a permutation of the distinct integers from `1` to `n`, and an integer `k` (`1 <= k <= n`). "
            "Return the number of non-empty contiguous subarrays of `nums` whose median equals `k`. "
            "For an array of even length `2m`, the median is defined as the lower (left) middle element — the `m`-th smallest element in sorted order."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "nums is a permutation of 1..nums.length.",
        ],
        "hints": [
            "Replace elements less than `k` with `-1`, `k` itself with `0`, and elements greater than `k` with `+1`. Because `k` is unique, a subarray has median `k` iff it contains `k` and its transformed sum is `0` (odd length) or `1` (even length).",
            "Count the prefix balance frequencies from `k`'s position going left, then sweep right from `k`'s position adding `left_count[-bal] + left_count[1 - bal]`.",
        ],
        "explanations": [
            "The subarrays with median 4 are [4], [4, 5], and [1, 4, 5], totaling 3.",
            "Only [3] has median 3 (since [2, 3] has lower median 2 and [2, 3, 1] has median 2).",
            "The valid subarrays are [2], [2, 3], [1, 2, 3], and [1, 2, 3, 4], giving 4.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countSubarrays",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        pos = nums.index(k)
        left_cnt = defaultdict(int)
        bal = 0
        for i in range(pos, -1, -1):
            if nums[i] > k:
                bal += 1
            elif nums[i] < k:
                bal -= 1
            left_cnt[bal] += 1
        ans = 0
        bal = 0
        for i in range(pos, len(nums)):
            if nums[i] > k:
                bal += 1
            elif nums[i] < k:
                bal -= 1
            ans += left_cnt[-bal] + left_cnt[1 - bal]
        return ans""",
        "java": """        int n = nums.length;
        int pos = 0;
        for (int i = 0; i < n; i++) {
            if (nums[i] == k) {
                pos = i;
                break;
            }
        }
        Map<Integer, Integer> leftCnt = new HashMap<>();
        int bal = 0;
        for (int i = pos; i >= 0; i--) {
            if (nums[i] > k) {
                bal++;
            } else if (nums[i] < k) {
                bal--;
            }
            leftCnt.merge(bal, 1, Integer::sum);
        }
        int ans = 0;
        bal = 0;
        for (int i = pos; i < n; i++) {
            if (nums[i] > k) {
                bal++;
            } else if (nums[i] < k) {
                bal--;
            }
            ans += leftCnt.getOrDefault(-bal, 0) + leftCnt.getOrDefault(1 - bal, 0);
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            has_k = False
            bal = 0
            for j in range(i, n):
                if nums[j] == k:
                    has_k = True
                elif nums[j] > k:
                    bal += 1
                else:
                    bal -= 1
                if has_k and (bal == 0 or bal == 1):
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [3, 2, 1, 4, 5], "k": 4},
            {"nums": [2, 3, 1], "k": 3},
            {"nums": [1, 2, 3, 4], "k": 2},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2], "k": 1},
            {"nums": [1, 2], "k": 2},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [1, 5, 2, 6, 3, 7, 4, 8], "k": 4},
            {"nums": [2, 5, 1, 4, 3, 6], "k": 1},
            {"nums": [2, 5, 1, 4, 3, 6], "k": 6},
            {"nums": [4, 1, 3, 2, 6, 5, 7], "k": 4},
            {"nums": _rand_perm(600, 8409), "k": 300},
        ],
    },
    # -----------------------------------------------------------------------
    # 85. Longest Well-Performing Interval
    # -----------------------------------------------------------------------
    {
        "slug": "85-longest-well-performing-interval",
        "title": "Longest Well-Performing Interval",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": (
            "You are given an integer array `hours` representing the number of hours worked per day by an employee. "
            "A day is considered tiring if `hours[i] > 8`, and non-tiring if `hours[i] <= 8`. "
            "A well-performing interval is a contiguous subarray where the number of tiring days is strictly greater than the number of non-tiring days. "
            "Return the length of the longest well-performing interval, or `0` if none exists."
        ),
        "cons": [
            "1 <= hours.length <= 10^4",
            "0 <= hours[i] <= 16",
        ],
        "hints": [
            "Map each day to `+1` if `hours[i] > 8` and `-1` otherwise; we want the longest subarray with a strictly positive sum.",
            "Maintain the running prefix sum `pref` and the first index where each `pref` value appears. If `pref > 0`, the entire prefix `[0..i]` works; otherwise, because `pref` changes by `±1` at each step, the earliest index with prefix sum `< pref` must have prefix sum exactly `pref - 1`.",
        ],
        "explanations": [
            "The subarray [9, 9, 6] has 2 tiring days and 1 non-tiring day, giving maximum length 3.",
            "No day exceeds 8 hours, so no well-performing interval exists (0).",
            "The full array [6, 9, 9] has 2 tiring days vs. 1 non-tiring day, giving length 3.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestWPI",
        "params": [("hours", "int[]")],
        "ret": "int",
        "py": """        first = {}
        pref = 0
        ans = 0
        for i, h in enumerate(hours):
            pref += 1 if h > 8 else -1
            if pref > 0:
                ans = i + 1
            else:
                if pref - 1 in first:
                    length = i - first[pref - 1]
                    if length > ans:
                        ans = length
                if pref not in first:
                    first[pref] = i
        return ans""",
        "java": """        Map<Integer, Integer> first = new HashMap<>();
        int pref = 0;
        int ans = 0;
        for (int i = 0; i < hours.length; i++) {
            pref += hours[i] > 8 ? 1 : -1;
            if (pref > 0) {
                ans = i + 1;
            } else {
                Integer prev = first.get(pref - 1);
                if (prev != null && i - prev > ans) {
                    ans = i - prev;
                }
                first.putIfAbsent(pref, i);
            }
        }
        return ans;""",
        "brute": """        n = len(hours)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if hours[j] > 8 else -1
                if bal > 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"hours": [9, 9, 6, 0, 6, 6, 9]},
            {"hours": [6, 6, 6]},
            {"hours": [6, 9, 9]},
        ],
        "hidden": [
            {"hours": [9]},
            {"hours": [8]},
            {"hours": [9, 9, 9, 9]},
            {"hours": [6, 6, 9, 6, 6, 9, 9]},
            {"hours": [8, 8, 9, 8, 9, 8, 9, 8, 8]},
            {"hours": [9, 6, 6, 6, 6, 9, 9, 9]},
            {"hours": [6, 6, 6, 9, 9, 6, 9, 6, 9, 9]},
            {"hours": [10, 0, 10, 0, 10, 0, 10]},
            {"hours": _rand_ints(600, 0, 16, 8509)},
        ],
    },
    # -----------------------------------------------------------------------
    # 86. Maximum Good Subarray Sum
    # -----------------------------------------------------------------------
    {
        "slug": "86-maximum-good-subarray-sum",
        "title": "Maximum Good Subarray Sum",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`. "
            "A contiguous subarray `nums[l..r]` is called good if the absolute difference between its first and last elements is equal to `k`, i.e., `|nums[l] - nums[r]| == k`. "
            "Return the maximum sum (`long`) of a good subarray of `nums`. If no good subarray exists, return `0`."
        ),
        "cons": [
            "2 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "A good subarray ending at index `r` with value `x = nums[r]` must start at some earlier index `l` where `nums[l]` is either `x - k` or `x + k`.",
            "To maximize `pref[r + 1] - pref[l]`, maintain a hash map storing only the minimum prefix sum `pref[l]` seen before each value `nums[l]`. Initialize the best answer to negative infinity and return `0` only if no good subarray is ever found.",
        ],
        "explanations": [
            "Among good subarrays with |first - last| == 1, [5, 6] has the largest sum of 11.",
            "Good subarrays are [-1, 3, 2] (sum 4) and [2, 4, 5] (sum 11); the maximum is 11.",
            "Good subarrays are [-1, -2, -3] (sum -6) and [-2, -3, -4] (sum -9); the maximum is -6.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maximumSubarraySum",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        min_pref = {}
        pref = 0
        best = None
        for x in nums:
            pref_after = pref + x
            for target in (x - k, x + k):
                if target in min_pref:
                    cand = pref_after - min_pref[target]
                    if best is None or cand > best:
                        best = cand
            if x not in min_pref or pref < min_pref[x]:
                min_pref[x] = pref
            pref = pref_after
        return best if best is not None else 0""",
        "java": """        Map<Long, Long> minPref = new HashMap<>();
        long pref = 0;
        long best = Long.MIN_VALUE;
        boolean found = false;
        for (int num : nums) {
            long x = num;
            long prefAfter = pref + x;
            Long p1 = minPref.get(x - k);
            if (p1 != null) {
                long cand = prefAfter - p1;
                if (!found || cand > best) {
                    best = cand;
                    found = true;
                }
            }
            Long p2 = minPref.get(x + k);
            if (p2 != null) {
                long cand = prefAfter - p2;
                if (!found || cand > best) {
                    best = cand;
                    found = true;
                }
            }
            Long curMin = minPref.get(x);
            if (curMin == null || pref < curMin) {
                minPref.put(x, pref);
            }
            pref = prefAfter;
        }
        return found ? best : 0L;""",
        "brute": """        n = len(nums)
        best = None
        for i in range(n):
            s = nums[i]
            for j in range(i + 1, n):
                s += nums[j]
                if abs(nums[i] - nums[j]) == k:
                    if best is None or s > best:
                        best = s
        return best if best is not None else 0""",
        "visible": [
            {"nums": [1, 2, 3, 4, 5, 6], "k": 1},
            {"nums": [-1, 3, 2, 4, 5], "k": 3},
            {"nums": [-1, -2, -3, -4], "k": 2},
        ],
        "hidden": [
            {"nums": [1, 5], "k": 2},
            {"nums": [1, 5], "k": 4},
            {"nums": [-1000000000, -1000000000, 0], "k": 1000000000},
            {"nums": [1000000000, 1000000000, 0], "k": 1000000000},
            {"nums": [3, -10, 3, 5, 4], "k": 1},
            {"nums": [2, -5, 2, -1, 0], "k": 2},
            {"nums": [5, 5, 5, 5], "k": 1},
            {"nums": [-5, -5, -10, -5, -1], "k": 4},
            {"nums": _rand_ints(600, -50, 50, 8609), "k": 17},
        ],
    },
    # -----------------------------------------------------------------------
    # 87. Count Substrings With All Even Character Frequencies
    # -----------------------------------------------------------------------
    {
        "slug": "87-count-substrings-with-all-even-frequencies",
        "title": "Count Substrings With All Even Character Frequencies",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Adobe"],
        "desc": (
            "You are given a string `s` consisting only of lowercase English letters from `'a'` to `'j'`. "
            "Return the number of non-empty contiguous substrings of `s` in which every character appears an even number of times (possibly zero times)."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of lowercase letters 'a' through 'j'.",
        ],
        "hints": [
            "Because only 10 distinct characters `'a'..'j'` can appear, encode the parity (even/odd) of each character's prefix frequency in a 10-bit integer bitmask.",
            "A substring `s[l..r]` has all even character frequencies iff the prefix bitmasks at `r + 1` and `l` are identical; count matching masks with a `1024`-entry frequency array.",
        ],
        "explanations": [
            "The substrings with all even frequencies are \"aa\", \"bb\", and \"aabb\", totaling 3.",
            "Every non-empty substring of \"aba\" has at least one character with an odd count, giving 0.",
            "The valid substrings of \"abba\" are \"bb\" and \"abba\", giving 2.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countEvenFreqSubstrings",
        "params": [("s", "String")],
        "ret": "long",
        "py": """        cnt = [0] * 1024
        cnt[0] = 1
        mask = 0
        ans = 0
        for ch in s:
            mask ^= 1 << (ord(ch) - 97)
            ans += cnt[mask]
            cnt[mask] += 1
        return ans""",
        "java": """        int[] cnt = new int[1024];
        cnt[0] = 1;
        int mask = 0;
        long ans = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            ans += cnt[mask];
            cnt[mask]++;
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            mask = 0
            for j in range(i, n):
                mask ^= 1 << (ord(s[j]) - 97)
                if mask == 0:
                    ans += 1
        return ans""",
        "visible": [
            {"s": "aabb"},
            {"s": "aba"},
            {"s": "abba"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "aaaaaa"},
            {"s": "abcdefghij"},
            {"s": "abcdeedcba"},
            {"s": "abababab"},
            {"s": "aabbccddeeffgghhiijj"},
            {"s": "aabbaabb"},
            {"s": _rand_str(700, "abcdef", 8709)},
        ],
    },
    # -----------------------------------------------------------------------
    # 88. Longest Substring With All Even Character Frequencies
    # -----------------------------------------------------------------------
    {
        "slug": "88-longest-substring-with-all-even-frequencies",
        "title": "Longest Substring With All Even Character Frequencies",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": (
            "You are given a string `s` consisting only of lowercase English letters from `'a'` to `'j'`. "
            "Return the length of the longest contiguous substring of `s` in which every character appears an even number of times (possibly zero times). "
            "If no non-empty such substring exists, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of lowercase letters 'a' through 'j'.",
        ],
        "hints": [
            "Represent the prefix character parities for `'a'..'j'` as a 10-bit bitmask.",
            "Store the earliest index where each bitmask appears (initializing mask `0` at index `-1`). Whenever the current mask has been seen before at `first[mask]`, update the answer with `i - first[mask]`.",
        ],
        "explanations": [
            "The entire string \"abccba\" contains two 'a's, two 'b's, and two 'c's, so the maximum length is 6.",
            "The substring \"abba\" has two 'a's and two 'b's, giving maximum length 4.",
            "All characters in \"abcde\" appear once, so no non-empty substring has all even frequencies (0).",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestEvenFreqSubstring",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        first = [-2] * 1024
        first[0] = -1
        mask = 0
        ans = 0
        for i, ch in enumerate(s):
            mask ^= 1 << (ord(ch) - 97)
            if first[mask] != -2:
                length = i - first[mask]
                if length > ans:
                    ans = length
            else:
                first[mask] = i
        return ans""",
        "java": """        int[] first = new int[1024];
        Arrays.fill(first, -2);
        first[0] = -1;
        int mask = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            mask ^= 1 << (s.charAt(i) - 'a');
            if (first[mask] != -2) {
                int len = i - first[mask];
                if (len > ans) {
                    ans = len;
                }
            } else {
                first[mask] = i;
            }
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            mask = 0
            for j in range(i, n):
                mask ^= 1 << (ord(s[j]) - 97)
                if mask == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"s": "abccba"},
            {"s": "cabba"},
            {"s": "abcde"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "aaaaaaa"},
            {"s": "abcdefghijjihgfedcba"},
            {"s": "dabccbae"},
            {"s": "abacaba"},
            {"s": "abcabccba"},
            {"s": "jjiiihhggff"},
            {"s": _rand_str(700, "abcdefghij", 8809)},
        ],
    },
    # -----------------------------------------------------------------------
    # 89. Count Subarrays With Equal Zeros and Ones
    # -----------------------------------------------------------------------
    {
        "slug": "89-count-subarrays-with-equal-zeros-and-ones",
        "title": "Count Subarrays With Equal Zeros and Ones",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Meta", "Google", "Bloomberg"],
        "desc": (
            "You are given a binary array `nums` containing only `0`s and `1`s. "
            "Return the total number of non-empty contiguous subarrays of `nums` that contain an equal number of `0`s and `1`s (`long`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "nums[i] is either 0 or 1.",
        ],
        "hints": [
            "Treat every `0` as `-1` and every `1` as `+1`. A subarray has equal `0`s and `1`s iff its transformed sum is `0`.",
            "Maintain a hash map counting occurrences of each prefix balance (starting with `{0: 1}`); each time a balance repeats, add its previous frequency to the answer.",
        ],
        "explanations": [
            "The valid subarrays are [0, 1] and [1, 0], totaling 2.",
            "The valid subarrays are [0, 1], [1, 0], and [0, 1, 1, 0], totaling 3.",
            "There are no zeros, so 0 subarrays have equal zeros and ones.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countEqualZerosOnes",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        cnt = defaultdict(int)
        cnt[0] = 1
        bal = 0
        ans = 0
        for x in nums:
            bal += 1 if x == 1 else -1
            ans += cnt[bal]
            cnt[bal] += 1
        return ans""",
        "java": """        Map<Integer, Integer> cnt = new HashMap<>();
        cnt.put(0, 1);
        int bal = 0;
        long ans = 0;
        for (int x : nums) {
            bal += (x == 1) ? 1 : -1;
            int c = cnt.getOrDefault(bal, 0);
            ans += c;
            cnt.put(bal, c + 1);
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if nums[j] == 1 else -1
                if bal == 0:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [0, 1, 0]},
            {"nums": [0, 1, 1, 0]},
            {"nums": [1, 1, 1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [0, 1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [0, 1, 0, 1, 0, 1]},
            {"nums": [0, 0, 1, 0, 0, 0, 1, 1]},
            {"nums": [1, 1, 0, 0, 1, 1, 0, 0]},
            {"nums": [1, 0, 0, 1, 0, 1, 1]},
            {"nums": _rand_ints(700, 0, 1, 8909)},
        ],
    },
    # -----------------------------------------------------------------------
    # 90. Longest Subarray With Zero Bitwise XOR
    # -----------------------------------------------------------------------
    {
        "slug": "90-longest-subarray-with-xor-zero",
        "title": "Longest Subarray With Zero Bitwise XOR",
        "difficulty": "Easy",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Microsoft", "Oracle"],
        "desc": (
            "You are given an array of non-negative integers `nums`. "
            "Return the length of the longest non-empty contiguous subarray whose elements have a bitwise XOR equal to `0`. "
            "If no such subarray exists, return `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
        ],
        "hints": [
            "The bitwise XOR of subarray `nums[l..r]` equals `prefixXor[r + 1] ^ prefixXor[l]`, which is `0` iff `prefixXor[r + 1] == prefixXor[l]`.",
            "Store the earliest index where each prefix XOR occurs (initializing `0 -> -1`) and maximize `i - first[px]` whenever `px` repeats.",
        ],
        "explanations": [
            "The subarray [1, 2, 3] has 1 ^ 2 ^ 3 = 0 and maximum length 3.",
            "The subarray [2, 6, 4] has 2 ^ 6 ^ 4 = 0 and maximum length 3.",
            "No non-empty subarray of [1, 2, 4] has bitwise XOR equal to 0, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestZeroXorSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        first = {0: -1}
        px = 0
        ans = 0
        for i, x in enumerate(nums):
            px ^= x
            if px in first:
                length = i - first[px]
                if length > ans:
                    ans = length
            else:
                first[px] = i
        return ans""",
        "java": """        Map<Integer, Integer> first = new HashMap<>();
        first.put(0, -1);
        int px = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            px ^= nums[i];
            Integer prev = first.get(px);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(px, i);
            }
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            x = 0
            for j in range(i, n):
                x ^= nums[j]
                if x == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"nums": [1, 2, 3, 4]},
            {"nums": [4, 2, 2, 6, 4]},
            {"nums": [1, 2, 4]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [5]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [7, 7, 7]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [1000000000, 1000000000]},
            {"nums": [5, 1, 2, 3, 0, 4, 4, 5]},
            {"nums": [8, 4, 2, 1, 15, 3, 3]},
            {"nums": _rand_ints(700, 0, 31, 9009)},
        ],
    },
    # -----------------------------------------------------------------------
    # 91. Longest Subarray With Zero Sum
    # -----------------------------------------------------------------------
    {
        "slug": "91-longest-subarray-with-zero-sum",
        "title": "Longest Subarray With Zero Sum",
        "difficulty": "Easy",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Microsoft", "Goldman Sachs"],
        "desc": (
            "You are given an integer array `nums` which may contain positive, negative, and zero values. "
            "Return the length of the longest non-empty contiguous subarray whose sum of elements equals `0`. "
            "If no such subarray exists, return `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "A subarray `nums[l..r]` sums to `0` iff `prefixSum[r + 1] == prefixSum[l]`.",
            "Keep a 64-bit running prefix sum and map each distinct sum to its earliest index (`0 -> -1`); update the maximum length whenever a sum repeats.",
        ],
        "explanations": [
            "The subarray [-2, 2, -8, 1, 7] sums to 0 and has maximum length 5.",
            "All elements are positive, so no non-empty subarray sums to 0.",
            "The entire array [1, 0, -1] sums to 0, giving length 3.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestZeroSumSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        first = {0: -1}
        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            if pref in first:
                length = i - first[pref]
                if length > ans:
                    ans = length
            else:
                first[pref] = i
        return ans""",
        "java": """        Map<Long, Integer> first = new HashMap<>();
        first.put(0L, -1);
        long pref = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            pref += nums[i];
            Integer prev = first.get(pref);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(pref, i);
            }
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"nums": [15, -2, 2, -8, 1, 7, 10, 23]},
            {"nums": [1, 2, 3]},
            {"nums": [1, 0, -1]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-5]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [1000000000, 1000000000, -1000000000, -1000000000]},
            {"nums": [-1, -2, -3]},
            {"nums": [3, -1, -2, 5, -5, 2, -2]},
            {"nums": [4, -4, 1, 2, -3, 7]},
            {"nums": [2, -1, 1, -2, 3, -3, 4]},
            {"nums": _rand_ints(700, -20, 20, 9109)},
        ],
    },
    # -----------------------------------------------------------------------
    # 92. Count Subarrays With Zero Sum
    # -----------------------------------------------------------------------
    {
        "slug": "92-count-zero-sum-subarrays",
        "title": "Count Subarrays With Zero Sum",
        "difficulty": "Easy",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Microsoft", "Meta", "Oracle"],
        "desc": (
            "You are given an integer array `nums` which may contain positive, negative, and zero values. "
            "Return the total number of non-empty contiguous subarrays whose sum equals `0` (`long`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Subarray `nums[l..r]` sums to `0` iff `prefixSum[r + 1] == prefixSum[l]`.",
            "Maintain a hash map of 64-bit prefix sum frequencies initialized with `{0: 1}`; each new occurrence of `pref` forms `cnt[pref]` zero-sum subarrays ending at the current index.",
        ],
        "explanations": [
            "The zero-sum subarrays are [0] (idx 0), [0] (idx 1), [0,0] (0..1), [0] (idx 4), [0] (idx 5), and [0,0] (4..5), totaling 6.",
            "The zero-sum subarrays are [-1,-3,4], [-2,2], [-1,-3,4,-2,2], and [2,4,6,-12], totaling 4.",
            "All elements are positive, so 0 subarrays sum to 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countZeroSumSubarrays",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        cnt = defaultdict(int)
        cnt[0] = 1
        pref = 0
        ans = 0
        for x in nums:
            pref += x
            ans += cnt[pref]
            cnt[pref] += 1
        return ans""",
        "java": """        Map<Long, Integer> cnt = new HashMap<>();
        cnt.put(0L, 1);
        long pref = 0;
        long ans = 0;
        for (int x : nums) {
            pref += x;
            int c = cnt.getOrDefault(pref, 0);
            ans += c;
            cnt.put(pref, c + 1);
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == 0:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [0, 0, 5, 5, 0, 0]},
            {"nums": [6, -1, -3, 4, -2, 2, 4, 6, -12, -7]},
            {"nums": [1, 2, 3]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [7]},
            {"nums": [0, 0, 0, 0, 0]},
            {"nums": [1, -1, 1, -1, 1, -1]},
            {"nums": [1000000000, -1000000000, 1000000000, -1000000000]},
            {"nums": [-5, -4, -3]},
            {"nums": [2, -2, 0, 3, -3]},
            {"nums": [1, 2, -3, 3, -1, -2]},
            {"nums": _rand_ints(700, -15, 15, 9209)},
        ],
    },
    # -----------------------------------------------------------------------
    # 93. Shortest Subarray With Exact Sum K
    # -----------------------------------------------------------------------
    {
        "slug": "93-shortest-subarray-with-exact-sum-k",
        "title": "Shortest Subarray With Exact Sum K",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "You are given an integer array `nums` (which may contain negative numbers, zeros, and positive numbers) and an integer `k`. "
            "Return the length of the shortest non-empty contiguous subarray of `nums` whose sum equals `k`. "
            "If no such subarray exists, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= k <= 10^9",
        ],
        "hints": [
            "Because `nums` can contain negative numbers, a sliding window cannot be used; instead, rely on prefix sums where `pref[r + 1] - pref[l] == k`.",
            "To minimize subarray length `i - l`, store the LATEST index of each prefix sum in a hash map (`last[0] = -1`), and always check `pref - k` before updating `last[pref] = i` (crucial when `k == 0`).",
        ],
        "explanations": [
            "The single-element subarray [3] at index 5 sums to 3 with minimum length 1.",
            "Both [1, 2, 3] and [3, -2, 5] sum to 6 with minimum length 3.",
            "No contiguous subarray of [1, 2, 3] sums to 7, so return -1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "shortestSubarraySumK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        last = {0: -1}
        pref = 0
        ans = n + 1
        for i, x in enumerate(nums):
            pref += x
            need = pref - k
            if need in last:
                length = i - last[need]
                if length < ans:
                    ans = length
            last[pref] = i
        return ans if ans <= n else -1""",
        "java": """        int n = nums.length;
        Map<Long, Integer> last = new HashMap<>();
        last.put(0L, -1);
        long pref = 0;
        int ans = n + 1;
        for (int i = 0; i < n; i++) {
            pref += nums[i];
            Integer prev = last.get(pref - k);
            if (prev != null) {
                int len = i - prev;
                if (len < ans) {
                    ans = len;
                }
            }
            last.put(pref, i);
        }
        return ans <= n ? ans : -1;""",
        "brute": """        n = len(nums)
        ans = n + 1
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == k and j - i + 1 < ans:
                    ans = j - i + 1
        return ans if ans <= n else -1""",
        "visible": [
            {"nums": [2, -1, 2, 1, -1, 3], "k": 3},
            {"nums": [1, 2, 3, -2, 5], "k": 6},
            {"nums": [1, 2, 3], "k": 7},
        ],
        "hidden": [
            {"nums": [0], "k": 0},
            {"nums": [1], "k": 0},
            {"nums": [1, -1, 0], "k": 0},
            {"nums": [5, -5, 5, -5, 5], "k": 0},
            {"nums": [-2, -3, -1, 4, -5], "k": -4},
            {"nums": [1000000000, 1000000000, -1000000000], "k": 1000000000},
            {"nums": [1, 0, 0, 2, 3], "k": 5},
            {"nums": [4, -2, -2, 4, 1], "k": 5},
            {"nums": _rand_ints(700, -25, 25, 9309), "k": 12},
        ],
    },
    # -----------------------------------------------------------------------
    # 94. Count Subarrays With Average Equal to K
    # -----------------------------------------------------------------------
    {
        "slug": "94-count-subarrays-with-average-equal-to-k",
        "title": "Count Subarrays With Average Equal to K",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Goldman Sachs", "Bloomberg"],
        "desc": (
            "You are given an integer array `nums` and an integer `k`. "
            "Return the number of non-empty contiguous subarrays whose exact arithmetic mean equals `k` (`long`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= k <= 10^9",
        ],
        "hints": [
            "A subarray `nums[l..r]` has arithmetic mean `k` iff `(nums[l] + ... + nums[r]) == k * (r - l + 1)`, which rearranges to `sum(nums[i] - k) == 0`.",
            "Subtract `k` from each element on the fly (using 64-bit arithmetic) and count zero-sum subarrays via a prefix-sum frequency hash map.",
        ],
        "explanations": [
            "The subarrays with mean 2 are [2], [1, 3], and [2, 1, 3], totaling 3.",
            "The subarrays with mean 2 are [0, 4] and [4, 3, -1], totaling 2.",
            "No element or subarray of [1, 2, 3] can have mean 5, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countSubarraysWithAverageK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        cnt = defaultdict(int)
        cnt[0] = 1
        pref = 0
        ans = 0
        for x in nums:
            pref += x - k
            ans += cnt[pref]
            cnt[pref] += 1
        return ans""",
        "java": """        Map<Long, Integer> cnt = new HashMap<>();
        cnt.put(0L, 1);
        long pref = 0;
        long ans = 0;
        for (int x : nums) {
            pref += (long) x - k;
            int c = cnt.getOrDefault(pref, 0);
            ans += c;
            cnt.put(pref, c + 1);
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s == k * (j - i + 1):
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [2, 1, 3], "k": 2},
            {"nums": [0, 4, 3, -1], "k": 2},
            {"nums": [1, 2, 3], "k": 5},
        ],
        "hidden": [
            {"nums": [5], "k": 5},
            {"nums": [5], "k": 4},
            {"nums": [3, 3, 3, 3], "k": 3},
            {"nums": [-1000000000, 1000000000], "k": 0},
            {"nums": [-1000000000, -1000000000], "k": -1000000000},
            {"nums": [-5, -1, -3, -7, 1], "k": -3},
            {"nums": [1, 3, 1, 3, 1, 3], "k": 2},
            {"nums": [10, 0, 5, 5, 10, 0], "k": 5},
            {"nums": _rand_ints(700, -10, 10, 9409), "k": 1},
        ],
    },
    # -----------------------------------------------------------------------
    # 95. Longest Subarray With Sum Divisible by K
    # -----------------------------------------------------------------------
    {
        "slug": "95-longest-subarray-with-sum-divisible-by-k",
        "title": "Longest Subarray With Sum Divisible by K",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Meta", "Apple"],
        "desc": (
            "You are given an integer array `nums` (which may contain negative integers and zeros) and a positive integer `k`. "
            "Return the length of the longest non-empty contiguous subarray whose sum is divisible by `k`. "
            "If no such subarray exists, return `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "A subarray `nums[l..r]` has sum divisible by `k` iff `prefixSum[r + 1]` and `prefixSum[l]` have the same non-negative remainder modulo `k`.",
            "Normalize negative remainders into `[0, k - 1]` using `((rem + x) % k + k) % k` and store the earliest index of each remainder (initializing remainder `0` at `-1`).",
        ],
        "explanations": [
            "The subarray [7, 6, 1, 4] has sum 18, which is divisible by 3, with maximum length 4.",
            "The subarray [2, -5, 12, -11, -1] has sum -3, divisible by 3, giving maximum length 5.",
            "Subarrays have sums 1, 1, and 2, none divisible by 5, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(min(n, k))",
        "method": "longestSubarrayDivByK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        first = {0: -1}
        rem = 0
        ans = 0
        for i, x in enumerate(nums):
            rem = (rem + x) % k
            if rem in first:
                length = i - first[rem]
                if length > ans:
                    ans = length
            else:
                first[rem] = i
        return ans""",
        "java": """        int[] first = new int[k];
        Arrays.fill(first, -2);
        first[0] = -1;
        int rem = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            rem = (int) (((rem + (long) nums[i]) % k + k) % k);
            if (first[rem] != -2) {
                int len = i - first[rem];
                if (len > ans) {
                    ans = len;
                }
            } else {
                first[rem] = i;
            }
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += nums[j]
                if s % k == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"nums": [2, 7, 6, 1, 4, 5], "k": 3},
            {"nums": [-2, 2, -5, 12, -11, -1, 7], "k": 3},
            {"nums": [1, 1], "k": 5},
        ],
        "hidden": [
            {"nums": [0], "k": 7},
            {"nums": [-7], "k": 7},
            {"nums": [5], "k": 1},
            {"nums": [-1000000000, -1000000000, 200000000], "k": 100000},
            {"nums": [-1, -2, -3, -4], "k": 5},
            {"nums": [4, 5, 0, -2, -3, 1], "k": 5},
            {"nums": [1, 2, 3, 4, 5], "k": 100},
            {"nums": [-3, 3, -3, 3, -3], "k": 6},
            {"nums": _rand_ints(700, -1000, 1000, 9509), "k": 97},
        ],
    },
    # -----------------------------------------------------------------------
    # 96. Longest Substring With Equal Letters and Digits
    # -----------------------------------------------------------------------
    {
        "slug": "96-longest-subarray-equal-letters-and-digits",
        "title": "Longest Substring With Equal Letters and Digits",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Google", "Microsoft", "LinkedIn"],
        "desc": (
            "You are given an alphanumeric string `s` consisting exclusively of English letters (`'a'-'z'`, `'A'-'Z'`) and digits (`'0'-'9'`). "
            "Return the length of the longest contiguous substring of `s` that contains an equal number of letters and digits. "
            "If no non-empty such substring exists, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "Every character in s is an ASCII letter or digit.",
        ],
        "hints": [
            "Assign `+1` to each letter and `-1` to each digit; a substring has equal letters and digits iff its sum is `0`.",
            "Record the earliest index of each prefix balance (starting with `0 -> -1`) in a hash map and maximize `i - first[bal]` whenever a balance repeats.",
        ],
        "explanations": [
            "Both \"a1b2\" and \"1b2c\" have 2 letters and 2 digits, giving maximum length 4.",
            "Substrings \"A12b3C\" and \"b3C45d\" each contain 3 letters and 3 digits, giving maximum length 6.",
            "The string \"abcde\" has no digits, so no valid non-empty substring exists (0).",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestEqualLettersDigits",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        first = {0: -1}
        bal = 0
        ans = 0
        for i, ch in enumerate(s):
            bal += 1 if ch.isalpha() else -1
            if bal in first:
                length = i - first[bal]
                if length > ans:
                    ans = length
            else:
                first[bal] = i
        return ans""",
        "java": """        Map<Integer, Integer> first = new HashMap<>();
        first.put(0, -1);
        int bal = 0;
        int ans = 0;
        for (int i = 0; i < s.length(); i++) {
            bal += Character.isLetter(s.charAt(i)) ? 1 : -1;
            Integer prev = first.get(bal);
            if (prev != null) {
                int len = i - prev;
                if (len > ans) {
                    ans = len;
                }
            } else {
                first.put(bal, i);
            }
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if s[j].isalpha() else -1
                if bal == 0 and j - i + 1 > ans:
                    ans = j - i + 1
        return ans""",
        "visible": [
            {"s": "a1b2c"},
            {"s": "A12b3C45d"},
            {"s": "abcde"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "Z"},
            {"s": "a0"},
            {"s": "123456"},
            {"s": "a1B2c3D4"},
            {"s": "aaa111bbb222"},
            {"s": "999abcde00"},
            {"s": "AB12CD3456EF"},
            {"s": _rand_str(700, "abcABC012345", 9609)},
        ],
    },
    # -----------------------------------------------------------------------
    # 97. Count Subarrays With Equal Evens and Odds
    # -----------------------------------------------------------------------
    {
        "slug": "97-count-subarrays-with-equal-evens-and-odds",
        "title": "Count Subarrays With Equal Evens and Odds",
        "difficulty": "Easy",
        "subtopic": "Hash + Prefix",
        "companies": ["Amazon", "Adobe", "Bloomberg", "Atlassian"],
        "desc": (
            "You are given an integer array `nums` (which may contain negative integers, zero, and positive integers). "
            "Return the number of non-empty contiguous subarrays that contain an equal number of even and odd integers (`long`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Map every even integer to `+1` and every odd integer to `-1` (using bitwise `x & 1` handles negative integers cleanly).",
            "Count subarrays with sum `0` by tallying equal prefix balances in a hash map initialized with `{0: 1}`.",
        ],
        "explanations": [
            "The valid subarrays are [1, 2], [2, 3], [3, 4], and [1, 2, 3, 4], totaling 4.",
            "Parity alternates even, odd, even, odd (since -2 and 0 are even and -3, 5 are odd), yielding 4 valid subarrays.",
            "Every element is even, so 0 subarrays have equal evens and odds.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countEqualEvensOdds",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        cnt = defaultdict(int)
        cnt[0] = 1
        bal = 0
        ans = 0
        for x in nums:
            bal += 1 if (x & 1) == 0 else -1
            ans += cnt[bal]
            cnt[bal] += 1
        return ans""",
        "java": """        Map<Integer, Integer> cnt = new HashMap<>();
        cnt.put(0, 1);
        int bal = 0;
        long ans = 0;
        for (int x : nums) {
            bal += ((x & 1) == 0) ? 1 : -1;
            int c = cnt.getOrDefault(bal, 0);
            ans += c;
            cnt.put(bal, c + 1);
        }
        return ans;""",
        "brute": """        n = len(nums)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if (nums[j] & 1) == 0 else -1
                if bal == 0:
                    ans += 1
        return ans""",
        "visible": [
            {"nums": [1, 2, 3, 4]},
            {"nums": [-2, -3, 0, 5]},
            {"nums": [2, 4, 6]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-1]},
            {"nums": [1, 3, 5, 7]},
            {"nums": [-1000000000, -999999999, 1000000000, 999999999]},
            {"nums": [2, 2, 1, 1, 2, 2]},
            {"nums": [1, 2, 2, 1, 1, 2]},
            {"nums": [0, 1, 0, 1, 0]},
            {"nums": [-4, -2, -1, -3, 0, 7]},
            {"nums": _rand_ints(700, -1000000, 1000000, 9709)},
        ],
    },
    # -----------------------------------------------------------------------
    # 98. Count Substrings With Equal A, B, and C Counts
    # -----------------------------------------------------------------------
    {
        "slug": "98-count-substrings-with-equal-a-b-c",
        "title": "Count Substrings With Equal A, B, and C Counts",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given a string `s` consisting only of the characters `'a'`, `'b'`, and `'c'`. "
            "Return the number of non-empty contiguous substrings of `s` that contain an equal number of `'a'`, `'b'`, and `'c'` characters (`long`)."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists only of 'a', 'b', and 'c'.",
        ],
        "hints": [
            "Track prefix counts `(a, b, c)`. A substring `s[l..r]` has equal counts of all three letters iff `a[r+1] - a[l] == b[r+1] - b[l] == c[r+1] - c[l]`.",
            "Rearranging shows that the pair `(a - b, a - c)` must be identical at both endpoints; count matching pairs with a hash map initialized with `(0, 0) -> 1`.",
        ],
        "explanations": [
            "Valid substrings are \"abc\" (0..2), \"bca\" (1..3), \"cab\" (2..4), \"abc\" (3..5), and \"abcabc\" (0..5), totaling 5.",
            "Only the entire string \"aaabbbccc\" has equal counts of 'a', 'b', and 'c' (3 of each), giving 1.",
            "The character 'c' does not appear, so no non-empty substring can have equal counts (0).",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countEqualABC",
        "params": [("s", "String")],
        "ret": "long",
        "py": """        cnt = defaultdict(int)
        cnt[(0, 0)] = 1
        a = b = c = 0
        ans = 0
        for ch in s:
            if ch == "a":
                a += 1
            elif ch == "b":
                b += 1
            else:
                c += 1
            key = (a - b, a - c)
            ans += cnt[key]
            cnt[key] += 1
        return ans""",
        "java": """        Map<Long, Integer> cnt = new HashMap<>();
        cnt.put(0L, 1);
        int a = 0, b = 0, c = 0;
        long ans = 0;
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (ch == 'a') {
                a++;
            } else if (ch == 'b') {
                b++;
            } else {
                c++;
            }
            long key = (((long) (a - b)) << 32) | ((long) (a - c) & 0xFFFFFFFFL);
            int cur = cnt.getOrDefault(key, 0);
            ans += cur;
            cnt.put(key, cur + 1);
        }
        return ans;""",
        "brute": """        n = len(s)
        ans = 0
        for i in range(n):
            a = b = c = 0
            for j in range(i, n):
                ch = s[j]
                if ch == "a":
                    a += 1
                elif ch == "b":
                    b += 1
                else:
                    c += 1
                if a == b == c:
                    ans += 1
        return ans""",
        "visible": [
            {"s": "abcabc"},
            {"s": "aaabbbccc"},
            {"s": "aabb"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "abc"},
            {"s": "cbaabc"},
            {"s": "abacbc"},
            {"s": "ababab"},
            {"s": "abcabcabcabc"},
            {"s": "acbbcaacb"},
            {"s": "cccbbaaacba"},
            {"s": _rand_str(700, "abc", 9809)},
        ],
    },
    # -----------------------------------------------------------------------
    # 99. Find Two Non-overlapping Sub-arrays Each With Target Sum
    # -----------------------------------------------------------------------
    {
        "slug": "99-find-two-non-overlapping-subarrays-each-with-target-sum",
        "title": "Find Two Non-overlapping Sub-arrays Each With Target Sum",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "You are given an array of positive integers `arr` and a positive integer `target`. "
            "Find two non-overlapping contiguous subarrays of `arr` each with sum equal to `target`. "
            "Return the minimum possible sum of the lengths of these two subarrays, or `-1` if no two such non-overlapping subarrays exist."
        ),
        "cons": [
            "2 <= arr.length <= 10^5",
            "1 <= arr[i] <= 1000",
            "1 <= target <= 10^8",
        ],
        "hints": [
            "Use a prefix-sum hash map `seen` mapping each prefix sum to its index (since all elements are positive, prefix sums are strictly increasing).",
            "Maintain `bestBefore[i]`, the shortest length of a valid subarray ending at or before index `i`. Whenever a subarray `(prev + 1..i)` sums to `target`, combine its length with `bestBefore[prev]`.",
        ],
        "explanations": [
            "The two length-1 subarrays [3] at indices 0 and 4 are non-overlapping, giving minimum sum of lengths 1 + 1 = 2.",
            "The two [7] subarrays at indices 0 and 3 give minimum sum of lengths 1 + 1 = 2.",
            "Only [6] sums to 6, so two non-overlapping subarrays do not exist (-1).",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minSumOfLengths",
        "params": [("arr", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(arr)
        INF = n + 1
        best_before = [INF] * n
        seen = {0: -1}
        pref = 0
        ans = INF
        for i, x in enumerate(arr):
            pref += x
            cur_best = best_before[i - 1] if i > 0 else INF
            need = pref - target
            if need in seen:
                prev = seen[need]
                length = i - prev
                if prev >= 0 and best_before[prev] < INF:
                    cand = length + best_before[prev]
                    if cand < ans:
                        ans = cand
                if length < cur_best:
                    cur_best = length
            best_before[i] = cur_best
            seen[pref] = i
        return ans if ans < INF else -1""",
        "java": """        int n = arr.length;
        int inf = n + 1;
        int[] bestBefore = new int[n];
        Map<Long, Integer> seen = new HashMap<>();
        seen.put(0L, -1);
        long pref = 0;
        int ans = inf;
        for (int i = 0; i < n; i++) {
            pref += arr[i];
            int curBest = i > 0 ? bestBefore[i - 1] : inf;
            Integer prev = seen.get(pref - target);
            if (prev != null) {
                int len = i - prev;
                if (prev >= 0 && bestBefore[prev] < inf) {
                    int cand = len + bestBefore[prev];
                    if (cand < ans) {
                        ans = cand;
                    }
                }
                if (len < curBest) {
                    curBest = len;
                }
            }
            bestBefore[i] = curBest;
            seen.put(pref, i);
        }
        return ans < inf ? ans : -1;""",
        "brute": """        n = len(arr)
        ivs = []
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += arr[j]
                if s == target:
                    ivs.append((i, j))
                    break
                if s > target:
                    break
        ans = n + 1
        for a in range(len(ivs)):
            l1, r1 = ivs[a]
            for b in range(a + 1, len(ivs)):
                l2, r2 = ivs[b]
                if r1 < l2:
                    cand = (r1 - l1 + 1) + (r2 - l2 + 1)
                    if cand < ans:
                        ans = cand
        return ans if ans <= n else -1""",
        "visible": [
            {"arr": [3, 2, 2, 4, 3], "target": 3},
            {"arr": [7, 3, 4, 7], "target": 7},
            {"arr": [4, 3, 2, 6, 2, 3, 4], "target": 6},
        ],
        "hidden": [
            {"arr": [5, 5, 4, 4, 5], "target": 3},
            {"arr": [3, 1, 1, 1, 5, 1, 2, 1], "target": 3},
            {"arr": [1, 1, 1, 2, 2, 2, 4, 4], "target": 6},
            {"arr": [1, 2, 2, 3, 2, 6, 7, 2, 1, 4, 8], "target": 5},
            {"arr": [1, 6, 1], "target": 7},
            {"arr": [2, 1, 3, 3, 2, 3, 1], "target": 6},
            {"arr": [1, 1], "target": 1},
            {"arr": [2, 2, 2, 2, 2, 2], "target": 4},
            {"arr": _rand_ints(700, 1, 10, 9909), "target": 15},
        ],
    },
    # -----------------------------------------------------------------------
    # 100. Maximum Number of Non-Overlapping Subarrays With Sum Equals Target
    # -----------------------------------------------------------------------
    {
        "slug": "100-maximum-number-of-non-overlapping-subarrays-with-sum-k",
        "title": "Maximum Number of Non-Overlapping Subarrays With Sum Equals Target",
        "difficulty": "Medium",
        "subtopic": "Hash + Prefix",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "You are given an integer array `nums` (which may contain negative numbers, zeros, and positive numbers) and an integer `target`. "
            "Return the maximum number of non-empty non-overlapping contiguous subarrays such that the sum of values in each subarray equals `target`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "-10^6 <= target <= 10^6",
        ],
        "hints": [
            "Greedily picking the valid subarray with the earliest right endpoint is always optimal, because finishing earlier leaves the largest remaining suffix for subsequent subarrays.",
            "Track the latest index of each prefix sum in a hash map (`last[0] = -1`) along with `lastCut = -1`. Whenever `pref - target` was seen at an index `>= lastCut`, increment the answer and set `lastCut = i`.",
        ],
        "explanations": [
            "Two non-overlapping subarrays [1, 1] at (0..1) and [1, 1] at (2..3) each sum to 2.",
            "The non-overlapping subarrays [5, 1] and [4, 2] each sum to 6, giving 2.",
            "Three non-overlapping subarrays [-2, 6, 6], [5, 4, 1], and [2, 8] each sum to 10.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxNonOverlapping",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        last = {0: -1}
        last_cut = -1
        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            need = pref - target
            if need in last and last[need] >= last_cut:
                ans += 1
                last_cut = i
            last[pref] = i
        return ans""",
        "java": """        Map<Long, Integer> last = new HashMap<>();
        last.put(0L, -1);
        int lastCut = -1;
        long pref = 0;
        int ans = 0;
        for (int i = 0; i < nums.length; i++) {
            pref += nums[i];
            Integer prev = last.get(pref - target);
            if (prev != null && prev >= lastCut) {
                ans++;
                lastCut = i;
            }
            last.put(pref, i);
        }
        return ans;""",
        "brute": """        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        dp = [0] * (n + 1)
        for i in range(1, n + 1):
            best = dp[i - 1]
            for j in range(i):
                if pref[i] - pref[j] == target:
                    if dp[j] + 1 > best:
                        best = dp[j] + 1
            dp[i] = best
        return dp[n]""",
        "visible": [
            {"nums": [1, 1, 1, 1, 1], "target": 2},
            {"nums": [-1, 3, 5, 1, 4, 2, -9], "target": 6},
            {"nums": [-2, 6, 6, 3, 5, 4, 1, 2, 8], "target": 10},
        ],
        "hidden": [
            {"nums": [0], "target": 0},
            {"nums": [0, 0, 0], "target": 0},
            {"nums": [1, 2, 3], "target": 10},
            {"nums": [-5, 5, -4, 5, 4], "target": 5},
            {"nums": [1, -1, 1, -1, 1, -1], "target": 0},
            {"nums": [3, 0, 2, 0, 2, 3, 3, 0, 0, 2, 1, 1, 1, 0], "target": 3},
            {"nums": [-1, -2, 8, -3, 8, -5, 5, -4, 5, 4, 1], "target": 5},
            {"nums": [2, 2, 2, -2, 2, 2], "target": 4},
            {"nums": _rand_ints(600, -10, 10, 10009), "target": 5},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(73, 101))
    actual_prefixes = [int(p["slug"].split("-", 1)[0]) for p in TASKS]
    assert actual_prefixes == expected_prefixes, f"Prefix mismatch: {actual_prefixes}"

    # Verify non-overlapping invariant on problem 74 tests
    p74 = next(p for p in TASKS if p["slug"] == "74-check-if-grid-can-be-cut-into-sections")
    for t in p74["visible"] + p74["hidden"]:
        _assert_non_overlapping(t["n"], t["rectangles"])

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

    print(f"Generated {len(TASKS)} prefix-sums problems (73-100) cleanly.")


if __name__ == "__main__":
    main()
