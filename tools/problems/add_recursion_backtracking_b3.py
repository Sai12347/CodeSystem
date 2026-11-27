#!/usr/bin/env python3
"""Generate recursion-backtracking problems 73-100 (Batch 3) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "recursion-backtracking"

ALLOWED_SUBTOPICS = {
    "Subsets",
    "Permutations",
    "Combinations",
    "Constraint Pruning",
    "Board Puzzles",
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


# ---------------------------------------------------------------------------
# Deterministic test data generators
# ---------------------------------------------------------------------------

def _rng_statements(seed: int, n: int, p_state: float = 0.45) -> list[list[int]]:
    r = random.Random(seed)
    # Pick a hidden truth assignment for some fraction of good people, then add noise
    mat = [[2] * n for _ in range(n)]
    truth = [r.choice([0, 1]) for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if r.random() < p_state:
                if truth[i] == 1:
                    mat[i][j] = truth[j]
                else:
                    mat[i][j] = r.choice([0, 1])
    return mat


def _rng_statements_random(seed: int, n: int) -> list[list[int]]:
    r = random.Random(seed)
    mat = [[2] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                mat[i][j] = r.choice([0, 1, 2, 2])
    return mat


def _rng_requests(seed: int, n: int, m: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randrange(n), r.randrange(n)] for _ in range(m)]


def _rng_distribute(seed: int, distinct: int, max_freq: int, q_len: int, max_q: int) -> tuple[list[int], list[int]]:
    r = random.Random(seed)
    vals = r.sample(range(1, 1001), distinct)
    nums: list[int] = []
    for v in vals:
        nums.extend([v] * r.randint(1, max_freq))
    r.shuffle(nums)
    qty = [r.randint(1, max_q) for _ in range(q_len)]
    return nums, qty


def _rng_graph(seed: int, n: int, p: float) -> list[list[int]]:
    r = random.Random(seed)
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            if r.random() < p:
                edges.append([i, j])
    return edges


def _rng_gold_grid(seed: int, m: int, n: int, gold_cells: int) -> list[list[int]]:
    r = random.Random(seed)
    grid = [[0] * n for _ in range(m)]
    coords = [(i, j) for i in range(m) for j in range(n)]
    chosen = r.sample(coords, gold_cells)
    for i, j in chosen:
        grid[i][j] = r.randint(1, 50)
    return grid


def _rng_consecutive_grid(seed: int, m: int, n: int, lo: int, hi: int) -> list[list[int]]:
    r = random.Random(seed)
    return [[r.randint(lo, hi) for _ in range(n)] for _ in range(m)]


def _rng_rooks_board(seed: int, n: int, block_p: float) -> list[list[int]]:
    r = random.Random(seed)
    return [[1 if r.random() < block_p else 0 for _ in range(n)] for _ in range(n)]


def _sudoku_base() -> list[list[int]]:
    return [
        [5, 3, 4, 6, 7, 8, 9, 1, 2],
        [6, 7, 2, 1, 9, 5, 3, 4, 8],
        [1, 9, 8, 3, 4, 2, 5, 6, 7],
        [8, 5, 9, 7, 6, 1, 4, 2, 3],
        [4, 2, 6, 8, 5, 3, 7, 9, 1],
        [7, 1, 3, 9, 2, 4, 8, 5, 6],
        [9, 6, 1, 5, 3, 7, 2, 8, 4],
        [2, 8, 7, 4, 1, 9, 6, 3, 5],
        [3, 4, 5, 2, 8, 6, 1, 7, 9],
    ]


def _sudoku_with_holes(holes: list[tuple[int, int]]) -> list[list[int]]:
    b = _sudoku_base()
    for r, c in holes:
        b[r][c] = 0
    return b


def _sudoku_rng_holes(seed: int, count: int) -> list[list[int]]:
    r = random.Random(seed)
    coords = [(i, j) for i in range(9) for j in range(9)]
    return _sudoku_with_holes(r.sample(coords, count))


def _sudoku_unsolvable() -> list[list[int]]:
    # Valid clues (no row/col/box duplicates) but cell (0, 2) has no valid digit:
    # Start from valid base, erase (0,0)=5, (0,2)=4, (4,0)=4, then place 4 at (0,0).
    # Row 0 now has {4,3,0,6,7,8,9,1,2} -> (0,2) must be 5, but col 2 already has 5 at (8,2)!
    b = _sudoku_base()
    b[0][0] = 4
    b[0][2] = 0
    b[4][0] = 0
    return b


def _sudoku_two_solutions() -> list[list[int]]:
    # Swap-rectangle of {1, 9} or construct directly from a band-aligned grid:
    # Base cyclic Sudoku has (0,0)=1,(0,1)=2, wait: build a known valid grid with a 2x2 {1,2} rectangle
    # In _sudoku_base(): look at rows 0 and 1? Let's use explicit valid Sudoku with (0,0)=1,(0,1)=2,(3,0)=2,(3,1)=1:
    b = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 1, 4, 3, 6, 5, 8, 9, 7],
        [3, 6, 5, 8, 9, 7, 2, 1, 4],
        [8, 9, 7, 2, 1, 4, 3, 6, 5],
        [5, 3, 1, 6, 4, 2, 9, 7, 8],
        [6, 4, 2, 9, 7, 8, 5, 3, 1],
        [9, 7, 8, 5, 3, 1, 6, 4, 2],
    ]
    # Note: (0,0)=1, (0,1)=2, (3,0)=2, (3,1)=1 -> erasing these 4 cells gives exactly 2 solutions!
    for r, c in [(0, 0), (0, 1), (3, 0), (3, 1)]:
        b[r][c] = 0
    return b


def _sudoku_multi_rectangles(k: int) -> list[list[int]]:
    # Uses the grid above which has 3 disjoint 2x2 swappable rectangles in rows (0,3):
    # (0,0),(0,1),(3,0),(3,1) for {1,2}; (0,3),(0,4),(3,3),(3,4) — wait (0,3)=4,(0,4)=5,(3,3)=3,(3,4)=6
    # Better: rows 0 and 3 have (0,0)=1,(0,1)=2,(3,0)=2,(3,1)=1 AND
    # rows 1 and 4: (1,6)=1,(1,7)=2,(4,6)=2,(4,7)=1 AND
    # rows 2 and 5: (2,3)=1,(2,4)=2,(5,3)=2,(5,4)=1 -> 3 completely independent rectangles => 2^k solutions!
    b = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 1, 4, 3, 6, 5, 8, 9, 7],
        [3, 6, 5, 8, 9, 7, 2, 1, 4],
        [8, 9, 7, 2, 1, 4, 3, 6, 5],
        [5, 3, 1, 6, 4, 2, 9, 7, 8],
        [6, 4, 2, 9, 7, 8, 5, 3, 1],
        [9, 7, 8, 5, 3, 1, 6, 4, 2],
    ]
    rects = [
        [(0, 0), (0, 1), (3, 0), (3, 1)],
        [(1, 6), (1, 7), (4, 6), (4, 7)],
        [(2, 3), (2, 4), (5, 3), (5, 4)],
        [(6, 0), (6, 2), (7, 0), (7, 2)],  # (6,0)=5,(6,2)=1,(7,0)=6,(7,2)=2 -> not pair; use (0,5),(0,4) etc.
    ]
    for rect in rects[:k]:
        for r, c in rect:
            b[r][c] = 0
    return b


def _rng_crossword(seed: int, m: int, n: int, word: str, place: bool) -> list[list[str]]:
    r = random.Random(seed)
    board = [["#" if r.random() < 0.3 else (" " if r.random() < 0.85 else r.choice("abcde")) for _ in range(n)] for _ in range(m)]
    if place and len(word) <= n:
        row = r.randrange(m)
        start = r.randrange(0, n - len(word) + 1)
        if start > 0:
            board[row][start - 1] = "#"
        if start + len(word) < n:
            board[row][start + len(word)] = "#"
        rev = r.choice([False, True])
        w = word[::-1] if rev else word
        for i, ch in enumerate(w):
            board[row][start + i] = ch if r.random() < 0.4 else " "
    return board


# ---------------------------------------------------------------------------
# Problems 73 - 100
# ---------------------------------------------------------------------------

TASKS = [
    # 73
    {
        "slug": "73-remove-invalid-parentheses",
        "title": "Remove Invalid Parentheses",
        "difficulty": "Hard",
        "subtopic": "Constraint Pruning",
        "leetcode": 301,
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Bloomberg", "Uber"],
        "desc": "Given a string `s` that contains parentheses `'('` and `')'` along with lowercase English letters, remove the minimum number of invalid parentheses to make the input string valid. A string is valid if every opening parenthesis `'('` is properly matched with a closing parenthesis `')'` in order; letters may appear anywhere and must never be removed. Return a list of all unique valid strings formed by removing the minimum number of parentheses. You may return the results in any order.",
        "cons": [
            "1 <= s.length <= 20",
            "s consists of lowercase English letters and parentheses '(' and ')'.",
            "There are at most 20 parentheses in s.",
        ],
        "hints": [
            "First scan `s` left to right to determine the exact minimum number of `'('` (`remL`) and `')'` (`remR`) that must be removed.",
            "Run DFS backtracking with exact removal budgets `remL` and `remR`, pruning immediately whenever `openCount < 0`, `remL < 0`, `remR < 0`, or the remaining characters cannot satisfy `remL + remR` or close all open parentheses.",
        ],
        "explanations": [
            "Removing one ')' yields two distinct valid expressions: \"(())()\" and \"()()()\".",
            "Removing one ')' while preserving the letter 'a' produces \"(a())()\" and \"(a)()()\".",
            "Both parentheses are invalid, so removing both leaves the empty string \"\".",
        ],
        "time": "O(2^n)",
        "space": "O(n)",
        "compare": "sorted",
        "method": "removeInvalidParentheses",
        "params": [("s", "String")],
        "ret": "List<String>",
        "py": """        rem_l = 0
        rem_r = 0
        for ch in s:
            if ch == "(":
                rem_l += 1
            elif ch == ")":
                if rem_l > 0:
                    rem_l -= 1
                else:
                    rem_r += 1

        n = len(s)
        suf_r = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf_r[i] = suf_r[i + 1] + (1 if s[i] == ")" else 0)

        res: set[str] = set()
        path: list[str] = []

        def dfs(idx: int, rl: int, rr: int, opened: int) -> None:
            if opened < 0 or opened > suf_r[idx] or n - idx < rl + rr:
                return
            if idx == n:
                if rl == 0 and rr == 0 and opened == 0:
                    res.add("".join(path))
                return
            ch = s[idx]
            if ch == "(":
                if rl > 0:
                    dfs(idx + 1, rl - 1, rr, opened)
                path.append(ch)
                dfs(idx + 1, rl, rr, opened + 1)
                path.pop()
            elif ch == ")":
                if rr > 0:
                    dfs(idx + 1, rl, rr - 1, opened)
                if opened > 0:
                    path.append(ch)
                    dfs(idx + 1, rl, rr, opened - 1)
                    path.pop()
            else:
                path.append(ch)
                dfs(idx + 1, rl, rr, opened)
                path.pop()

        dfs(0, rem_l, rem_r, 0)
        return sorted(res)""",
        "java": """        int remL = 0, remR = 0;
        int n = s.length();
        for (int i = 0; i < n; i++) {
            char ch = s.charAt(i);
            if (ch == '(') {
                remL++;
            } else if (ch == ')') {
                if (remL > 0) remL--;
                else remR++;
            }
        }
        int[] sufR = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) {
            sufR[i] = sufR[i + 1] + (s.charAt(i) == ')' ? 1 : 0);
        }
        Set<String> res = new HashSet<>();
        StringBuilder path = new StringBuilder();
        dfs(s, 0, remL, remR, 0, sufR, path, res);
        List<String> ans = new ArrayList<>(res);
        Collections.sort(ans);
        return ans;""",
        "java_extra": """    private void dfs(String s, int idx, int rl, int rr, int opened, int[] sufR, StringBuilder path, Set<String> res) {
        int n = s.length();
        if (opened < 0 || opened > sufR[idx] || n - idx < rl + rr) return;
        if (idx == n) {
            if (rl == 0 && rr == 0 && opened == 0) {
                res.add(path.toString());
            }
            return;
        }
        char ch = s.charAt(idx);
        if (ch == '(') {
            if (rl > 0) dfs(s, idx + 1, rl - 1, rr, opened, sufR, path, res);
            path.append(ch);
            dfs(s, idx + 1, rl, rr, opened + 1, sufR, path, res);
            path.deleteCharAt(path.length() - 1);
        } else if (ch == ')') {
            if (rr > 0) dfs(s, idx + 1, rl, rr - 1, opened, sufR, path, res);
            if (opened > 0) {
                path.append(ch);
                dfs(s, idx + 1, rl, rr, opened - 1, sufR, path, res);
                path.deleteCharAt(path.length() - 1);
            }
        } else {
            path.append(ch);
            dfs(s, idx + 1, rl, rr, opened, sufR, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }""",
        "brute": """        def is_valid(st: str) -> bool:
            bal = 0
            for c in st:
                if c == "(":
                    bal += 1
                elif c == ")":
                    bal -= 1
                    if bal < 0:
                        return False
            return bal == 0

        level = {s}
        while level:
            valid = [st for st in level if is_valid(st)]
            if valid:
                return sorted(valid)
            nxt = set()
            for st in level:
                for i, c in enumerate(st):
                    if c in "()":
                        nxt.add(st[:i] + st[i + 1 :])
            level = nxt
        return [""]""",
        "visible": [
            {"s": "()())()"},
            {"s": "(a)())()"},
            {"s": ")("},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "("},
            {"s": ")"},
            {"s": "()"},
            {"s": "(((("},
            {"s": "))))"},
            {"s": "n"},
            {"s": "((a)b))((c)"},
            {"s": ")(f)(a()())("},
        ],
    },
    # 74
    {
        "slug": "74-word-pattern-ii",
        "title": "Word Pattern II",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "leetcode": 291,
        "companies": ["Google", "Meta", "Uber", "Amazon", "Bloomberg"],
        "desc": "Given a `pattern` string and a string `s`, return `true` if `s` matches `pattern`, and `false` otherwise. A string `s` matches `pattern` if there exists a bijection (one-to-one and onto mapping) from every distinct character in `pattern` to a distinct non-empty substring such that replacing each character in `pattern` with its mapped substring yields `s`.",
        "cons": [
            "1 <= pattern.length <= 12",
            "1 <= s.length <= 24",
            "pattern and s consist only of lowercase English letters.",
        ],
        "hints": [
            "Use backtracking with a map `p2s` (pattern char -> substring) and a set `used` of already-assigned substrings to enforce a bijection.",
            "Prune the maximum candidate length of an unmapped character `ch` using how many times `ch` appears in the remaining suffix of `pattern` and the minimum length required by all other remaining pattern characters.",
        ],
        "explanations": [
            "Mapping 'a' -> \"red\" and 'b' -> \"blue\" produces \"redblueredblue\".",
            "Mapping 'a' -> \"asd\" reproduces \"asdasdasdasd\".",
            "Bijection forbids mapping both 'a' and 'b' to the same substring, and no distinct non-empty mapping works for \"xyzabcxzyabc\".",
        ],
        "time": "O(n^m)",
        "space": "O(m + n)",
        "method": "wordPatternMatch",
        "params": [("pattern", "String"), ("s", "String")],
        "ret": "boolean",
        "py": """        m, n = len(pattern), len(s)
        p2s: dict[str, str] = {}
        used: set[str] = set()

        def dfs(pi: int, si: int) -> bool:
            if pi == m and si == n:
                return True
            if pi == m or si == n:
                return False
            ch = pattern[pi]
            if ch in p2s:
                w = p2s[ch]
                if not s.startswith(w, si):
                    return False
                return dfs(pi + 1, si + len(w))

            cnt = 0
            other_min = 0
            for k in range(pi, m):
                c = pattern[k]
                if c == ch:
                    cnt += 1
                elif c in p2s:
                    other_min += len(p2s[c])
                else:
                    other_min += 1

            max_len = (n - si - other_min) // cnt
            if max_len < 1:
                return False

            for length in range(1, max_len + 1):
                sub = s[si : si + length]
                if sub in used:
                    continue
                p2s[ch] = sub
                used.add(sub)
                if dfs(pi + 1, si + length):
                    return True
                del p2s[ch]
                used.remove(sub)
            return False

        return dfs(0, 0)""",
        "java": """        Map<Character, String> p2s = new HashMap<>();
        Set<String> used = new HashSet<>();
        return dfs(pattern, s, 0, 0, p2s, used);""",
        "java_extra": """    private boolean dfs(String pattern, String s, int pi, int si, Map<Character, String> p2s, Set<String> used) {
        int m = pattern.length(), n = s.length();
        if (pi == m && si == n) return true;
        if (pi == m || si == n) return false;
        char ch = pattern.charAt(pi);
        if (p2s.containsKey(ch)) {
            String w = p2s.get(ch);
            if (!s.startsWith(w, si)) return false;
            return dfs(pattern, s, pi + 1, si + w.length(), p2s, used);
        }
        int cnt = 0, otherMin = 0;
        for (int k = pi; k < m; k++) {
            char c = pattern.charAt(k);
            if (c == ch) cnt++;
            else if (p2s.containsKey(c)) otherMin += p2s.get(c).length();
            else otherMin++;
        }
        int maxLen = (n - si - otherMin) / cnt;
        if (maxLen < 1) return false;
        for (int len = 1; len <= maxLen; len++) {
            String sub = s.substring(si, si + len);
            if (used.contains(sub)) continue;
            p2s.put(ch, sub);
            used.add(sub);
            if (dfs(pattern, s, pi + 1, si + len, p2s, used)) return true;
            p2s.remove(ch);
            used.remove(sub);
        }
        return false;
    }""",
        "brute": """        m, n = len(pattern), len(s)
        p2s: dict[str, str] = {}
        s2p: dict[str, str] = {}

        def go(pi: int, si: int) -> bool:
            if pi == m and si == n:
                return True
            if pi == m or si == n or (n - si) < (m - pi):
                return False
            c = pattern[pi]
            if c in p2s:
                w = p2s[c]
                return s[si : si + len(w)] == w and go(pi + 1, si + len(w))
            for end in range(si + 1, n - (m - pi - 1) + 1):
                sub = s[si:end]
                if sub not in s2p:
                    p2s[c] = sub
                    s2p[sub] = c
                    if go(pi + 1, end):
                        return True
                    del p2s[c]
                    del s2p[sub]
            return False

        return go(0, 0)""",
        "visible": [
            {"pattern": "abab", "s": "redblueredblue"},
            {"pattern": "aaaa", "s": "asdasdasdasd"},
            {"pattern": "aabb", "s": "xyzabcxzyabc"},
        ],
        "hidden": [
            {"pattern": "a", "s": "z"},
            {"pattern": "ab", "s": "aa"},
            {"pattern": "ab", "s": "a"},
            {"pattern": "aba", "s": "aaaa"},
            {"pattern": "abba", "s": "dogcatcatdog"},
            {"pattern": "abba", "s": "dogdogdogdog"},
            {"pattern": "abcba", "s": "xxxyyzyyxxx"},
            {"pattern": "abacaba", "s": "pqprpqp"},
            {"pattern": "abcdabcd", "s": "oneTwoThreeFouroneTwoThr".lower()},
        ],
    },
    # 75
    {
        "slug": "75-strobogrammatic-number-ii",
        "title": "Strobogrammatic Number II",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "leetcode": 247,
        "companies": ["Google", "Meta", "Amazon", "Microsoft", "Bloomberg"],
        "desc": "A strobogrammatic number is a numeric string that looks identical when rotated 180 degrees (viewed upside down). Under a 180-degree rotation, `'0'`, `'1'`, and `'8'` map to themselves, `'6'` maps to `'9'`, and `'9'` maps to `'6'`. Given an integer `n`, return all strobogrammatic numbers of length `n` that have no leading zeros (except `\"0\"` itself when `n == 1`). You may return the strings in any order.",
        "cons": [
            "1 <= n <= 10",
        ],
        "hints": [
            "Build each number symmetrically from the outside in (filling positions `lo` and `hi` together) using the five valid digit pairs `('0','0')`, `('1','1')`, `('6','9')`, `('8','8')`, and `('9','6')`.",
            "Prune leading zeros by forbidding `('0','0')` when `lo == 0` and `n > 1`; when `lo == hi` (odd `n`), the middle digit can only be `'0'`, `'1'`, or `'8'`.",
        ],
        "explanations": [
            "The 4 two-digit strobogrammatic numbers without leading zeros are \"11\", \"69\", \"88\", and \"96\".",
            "The 3 single-digit strobogrammatic numbers are \"0\", \"1\", and \"8\".",
        ],
        "time": "O(n * 5^(n/2))",
        "space": "O(n)",
        "compare": "sorted",
        "method": "findStrobogrammatic",
        "params": [("n", "int")],
        "ret": "List<String>",
        "py": """        pairs = (("0", "0"), ("1", "1"), ("6", "9"), ("8", "8"), ("9", "6"))
        mids = ("0", "1", "8")
        buf = [""] * n
        res: list[str] = []

        def dfs(lo: int, hi: int) -> None:
            if lo > hi:
                res.append("".join(buf))
                return
            if lo == hi:
                for d in mids:
                    buf[lo] = d
                    res.append("".join(buf))
                return
            for a, b in pairs:
                if lo == 0 and a == "0":
                    continue
                buf[lo] = a
                buf[hi] = b
                dfs(lo + 1, hi - 1)

        dfs(0, n - 1)
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        char[] buf = new char[n];
        dfs(0, n - 1, buf, res);
        return res;""",
        "java_extra": """    private static final char[][] PAIRS = {{'0', '0'}, {'1', '1'}, {'6', '9'}, {'8', '8'}, {'9', '6'}};
    private static final char[] MIDS = {'0', '1', '8'};

    private void dfs(int lo, int hi, char[] buf, List<String> res) {
        if (lo > hi) {
            res.add(new String(buf));
            return;
        }
        if (lo == hi) {
            for (char d : MIDS) {
                buf[lo] = d;
                res.add(new String(buf));
            }
            return;
        }
        for (char[] p : PAIRS) {
            if (lo == 0 && p[0] == '0') continue;
            buf[lo] = p[0];
            buf[hi] = p[1];
            dfs(lo + 1, hi - 1, buf, res);
        }
    }""",
        "brute": """        from itertools import product

        rot = {"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}
        if n <= 6:
            ans = []
            for tup in product("01689", repeat=n):
                if n > 1 and tup[0] == "0":
                    continue
                s = "".join(tup)
                if "".join(rot[c] for c in reversed(s)) == s:
                    ans.append(s)
            return ans
        half = n // 2
        ans = []
        mids = ("0", "1", "8") if n % 2 == 1 else ("",)
        for left in product("01689", repeat=half):
            if left[0] == "0":
                continue
            lstr = "".join(left)
            rstr = "".join(rot[c] for c in reversed(left))
            for m in mids:
                ans.append(lstr + m + rstr)
        return ans""",
        "visible": [
            {"n": 2},
            {"n": 1},
        ],
        "hidden": [
            {"n": 3},
            {"n": 4},
            {"n": 5},
            {"n": 6},
            {"n": 7},
            {"n": 8},
            {"n": 9},
            {"n": 10},
        ],
    },
    # 76
    {
        "slug": "76-smallest-missing-binary-string",
        "title": "Smallest Missing Binary String",
        "difficulty": "Easy",
        "subtopic": "Constraint Pruning",
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "Given an array of strings `nums` containing `n` unique binary strings each of length `n`, return the lexicographically smallest binary string of length `n` that does not appear in `nums`.",
        "cons": [
            "1 <= nums.length <= 16",
            "nums[i].length == nums.length",
            "nums[i] consists only of '0' and '1'.",
            "All strings in nums are unique.",
        ],
        "hints": [
            "Run a lexicographical DFS trying `'0'` before `'1'` at every position and stop as soon as you reach a length-`n` binary string not present in `nums`.",
            "Because `nums` contains only `n` strings, at most `n` leaves can fail before the very first missing binary string is found, bounding total work to `O(n^2)`.",
        ],
        "explanations": [
            "Of the 4 binary strings of length 2 (\"00\", \"01\", \"10\", \"11\"), \"00\" is the lexicographically smallest missing string.",
            "Both \"00\" and \"01\" are present, so the smallest missing length-2 binary string is \"10\".",
            "Strings \"000\", \"001\", and \"010\" are all present, so \"011\" is the lexicographically smallest missing string.",
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "method": "findSmallestMissingBinaryString",
        "params": [("nums", "String[]")],
        "ret": "String",
        "py": """        n = len(nums)
        present = set(nums)
        buf = ["0"] * n
        ans = ""

        def dfs(idx: int) -> bool:
            nonlocal ans
            if idx == n:
                cand = "".join(buf)
                if cand not in present:
                    ans = cand
                    return True
                return False
            buf[idx] = "0"
            if dfs(idx + 1):
                return True
            buf[idx] = "1"
            return dfs(idx + 1)

        dfs(0)
        return ans""",
        "java": """        int n = nums.length;
        Set<String> present = new HashSet<>(Arrays.asList(nums));
        char[] buf = new char[n];
        String[] ans = new String[1];
        dfs(0, n, buf, present, ans);
        return ans[0];""",
        "java_extra": """    private boolean dfs(int idx, int n, char[] buf, Set<String> present, String[] ans) {
        if (idx == n) {
            String cand = new String(buf);
            if (!present.contains(cand)) {
                ans[0] = cand;
                return true;
            }
            return false;
        }
        buf[idx] = '0';
        if (dfs(idx + 1, n, buf, present, ans)) return true;
        buf[idx] = '1';
        return dfs(idx + 1, n, buf, present, ans);
    }""",
        "brute": """        n = len(nums)
        present = set(nums)
        for x in range(n + 1):
            s = format(x, f"0{n}b")
            if s not in present:
                return s
        return "" """,
        "visible": [
            {"nums": ["01", "10"]},
            {"nums": ["00", "01"]},
            {"nums": ["000", "001", "010"]},
        ],
        "hidden": [
            {"nums": ["0"]},
            {"nums": ["1"]},
            {"nums": ["11", "10"]},
            {"nums": ["000", "010", "011"]},
            {"nums": ["0000", "0001", "0010", "0011"]},
            {"nums": ["0000", "0001", "0011", "0100"]},
            {"nums": [format(i, "08b") for i in range(8)]},
            {"nums": [format(i, "012b") for i in [0, 1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12]]},
            {"nums": [format(i, "016b") for i in range(16)]},
        ],
    },
    # 77
    {
        "slug": "77-maximum-good-people-based-on-statements",
        "title": "Maximum Good People Based on Statements",
        "difficulty": "Hard",
        "subtopic": "Constraint Pruning",
        "leetcode": 2151,
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "There are two types of people: good people (who always tell the truth) and bad people (who may tell either the truth or a lie). You are given a 0-indexed `n x n` integer matrix `statements` where `statements[i][j]` is `0` if person `i` says person `j` is bad, `1` if person `i` says person `j` is good, or `2` if person `i` made no statement about person `j` (with `statements[i][i] == 2`). Return the maximum number of people who can be good simultaneously without any contradiction among the statements made by good people.",
        "cons": [
            "2 <= statements.length <= 15",
            "statements[i].length == statements.length",
            "statements[i][j] is 0, 1, or 2.",
            "statements[i][i] == 2",
        ],
        "hints": [
            "Precompute bitmasks `mustGood[i]` and `mustBad[i]` capturing all people person `i` claims to be good or bad.",
            "Use branch-and-bound backtracking tracking `assigned`, `goodMask`, `reqGood`, and `reqBad`: prune immediately when `reqGood & reqBad != 0`, when an assignment contradicts `reqGood`/`reqBad`, or when `curGood + (n - idx) <= best`.",
        ],
        "explanations": [
            "At most 2 people can be good: if person 2 is good, person 2 says 0 is good and 1 is bad, which agrees with person 0's statement that 2 is good.",
            "Person 0 and person 1 accuse each other of being bad, so at most 1 of them can be good.",
            "No one contradicts anyone else, so all 3 people can be good.",
        ],
        "time": "O(n * 2^n)",
        "space": "O(n)",
        "method": "maximumGood",
        "params": [("statements", "int[][]")],
        "ret": "int",
        "py": """        n = len(statements)
        must_good = [0] * n
        must_bad = [0] * n
        for i in range(n):
            mg = 0
            mb = 0
            for j in range(n):
                if statements[i][j] == 1:
                    mg |= 1 << j
                elif statements[i][j] == 0:
                    mb |= 1 << j
            must_good[i] = mg
            must_bad[i] = mb

        best = 0

        def dfs(idx: int, cur_good: int, good_mask: int, bad_mask: int, req_good: int, req_bad: int) -> None:
            nonlocal best
            if cur_good + (n - idx) <= best:
                return
            if idx == n:
                best = cur_good
                return
            bit = 1 << idx
            # Branch 1: try assigning idx as good
            if not (req_bad & bit):
                ng = good_mask | bit
                nrg = req_good | must_good[idx]
                nrb = req_bad | must_bad[idx]
                if (nrg & nrb) == 0 and (nrg & bad_mask) == 0 and (nrb & ng) == 0:
                    dfs(idx + 1, cur_good + 1, ng, bad_mask, nrg, nrb)
            # Branch 2: try assigning idx as bad
            if not (req_good & bit):
                dfs(idx + 1, cur_good, good_mask, bad_mask | bit, req_good, req_bad)

        dfs(0, 0, 0, 0, 0, 0)
        return best""",
        "java": """        int n = statements.length;
        int[] mustGood = new int[n];
        int[] mustBad = new int[n];
        for (int i = 0; i < n; i++) {
            int mg = 0, mb = 0;
            for (int j = 0; j < n; j++) {
                if (statements[i][j] == 1) mg |= (1 << j);
                else if (statements[i][j] == 0) mb |= (1 << j);
            }
            mustGood[i] = mg;
            mustBad[i] = mb;
        }
        int[] best = new int[1];
        dfs(0, n, 0, 0, 0, 0, 0, mustGood, mustBad, best);
        return best[0];""",
        "java_extra": """    private void dfs(int idx, int n, int curGood, int goodMask, int badMask, int reqGood, int reqBad,
                     int[] mustGood, int[] mustBad, int[] best) {
        if (curGood + (n - idx) <= best[0]) return;
        if (idx == n) {
            best[0] = curGood;
            return;
        }
        int bit = 1 << idx;
        if ((reqBad & bit) == 0) {
            int ng = goodMask | bit;
            int nrg = reqGood | mustGood[idx];
            int nrb = reqBad | mustBad[idx];
            if ((nrg & nrb) == 0 && (nrg & badMask) == 0 && (nrb & ng) == 0) {
                dfs(idx + 1, n, curGood + 1, ng, badMask, nrg, nrb, mustGood, mustBad, best);
            }
        }
        if ((reqGood & bit) == 0) {
            dfs(idx + 1, n, curGood, goodMask, badMask | bit, reqGood, reqBad, mustGood, mustBad, best);
        }
    }""",
        "brute": """        n = len(statements)
        best = 0
        for mask in range(1 << n):
            cnt = mask.bit_count()
            if cnt <= best:
                continue
            ok = True
            for i in range(n):
                if (mask >> i) & 1:
                    row = statements[i]
                    for j in range(n):
                        if row[j] != 2 and row[j] != ((mask >> j) & 1):
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                best = cnt
        return best""",
        "visible": [
            {"statements": [[2, 1, 2], [1, 2, 2], [2, 0, 2]]},
            {"statements": [[2, 0], [0, 2]]},
            {"statements": [[2, 2, 2], [2, 2, 2], [2, 2, 2]]},
        ],
        "hidden": [
            {"statements": [[2, 1], [1, 2]]},
            {"statements": [[2, 1], [0, 2]]},
            {"statements": [[2, 0, 0], [0, 2, 0], [0, 0, 2]]},
            {"statements": [[2, 1, 0], [0, 2, 1], [1, 0, 2]]},
            {"statements": [[2, 1, 1, 0], [1, 2, 1, 0], [1, 1, 2, 0], [1, 1, 1, 2]]},
            {"statements": [[2, 1, 2, 0, 2], [2, 2, 1, 2, 0], [0, 2, 2, 1, 2], [2, 0, 2, 2, 1], [1, 2, 0, 2, 2]]},
            {"statements": _rng_statements(7701, 8, 0.5)},
            {"statements": _rng_statements_random(7702, 12)},
            {"statements": _rng_statements(7703, 14, 0.4)},
        ],
    },
    # 78
    {
        "slug": "78-maximum-achievable-transfer-requests",
        "title": "Maximum Number of Achievable Transfer Requests",
        "difficulty": "Hard",
        "subtopic": "Constraint Pruning",
        "leetcode": 1601,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": "We have `n` buildings numbered `0` to `n - 1`. Each employee transfer request `requests[i] = [from_i, to_i]` asks to move one employee from building `from_i` to building `to_i`. A subset of requests is achievable if, after executing every request in the subset, the net change in the number of employees in every building is `0`. Return the maximum number of achievable requests.",
        "cons": [
            "1 <= n <= 20",
            "1 <= requests.length <= 16",
            "requests[i].length == 2",
            "0 <= from_i, to_i < n",
        ],
        "hints": [
            "Self-transfers (`from_i == to_i`) cause zero net change in every building, so always include them immediately and backtrack only on the remaining requests.",
            "Maintain per-building net balances `delta` and the total imbalance `absSum = sum(|delta[b]|)`. Prune whenever `chosen + remaining <= best` or `absSum > 2 * remaining` (since each remaining request can reduce `absSum` by at most 2).",
        ],
        "explanations": [
            "Executing requests [0,1], [1,0], [0,1], [1,2], and [2,0] leaves every building with net change 0 (5 requests).",
            "Request [0,0] is a self-transfer and [1,2], [2,1] form a balanced 2-cycle, so all 3 requests are achievable.",
            "All 4 requests form the directed cycle 0 -> 3 -> 1 -> 2 -> 0, so all 4 are achievable.",
        ],
        "time": "O(2^m)",
        "space": "O(n + m)",
        "method": "maximumRequests",
        "params": [("n", "int"), ("requests", "int[][]")],
        "ret": "int",
        "py": """        base = 0
        rem_reqs: list[list[int]] = []
        for u, v in requests:
            if u == v:
                base += 1
            else:
                rem_reqs.append([u, v])

        m = len(rem_reqs)
        delta = [0] * n
        best = 0

        def dfs(idx: int, chosen: int, abs_sum: int) -> None:
            nonlocal best
            left = m - idx
            if chosen + left <= best or abs_sum > 2 * left:
                return
            if idx == m:
                if abs_sum == 0 and chosen > best:
                    best = chosen
                return
            u, v = rem_reqs[idx]
            # Include request u -> v
            du, dv = delta[u], delta[v]
            new_abs = abs_sum - abs(du) - abs(dv) + abs(du - 1) + abs(dv + 1)
            delta[u] = du - 1
            delta[v] = dv + 1
            dfs(idx + 1, chosen + 1, new_abs)
            delta[u] = du
            delta[v] = dv
            # Skip request
            dfs(idx + 1, chosen, abs_sum)

        dfs(0, 0, 0)
        return base + best""",
        "java": """        int base = 0;
        List<int[]> rem = new ArrayList<>();
        for (int[] req : requests) {
            if (req[0] == req[1]) base++;
            else rem.add(req);
        }
        int m = rem.size();
        int[][] arr = rem.toArray(new int[0][]);
        int[] delta = new int[n];
        int[] best = new int[1];
        dfs(0, m, 0, 0, arr, delta, best);
        return base + best[0];""",
        "java_extra": """    private void dfs(int idx, int m, int chosen, int absSum, int[][] arr, int[] delta, int[] best) {
        int left = m - idx;
        if (chosen + left <= best[0] || absSum > 2 * left) return;
        if (idx == m) {
            if (absSum == 0 && chosen > best[0]) best[0] = chosen;
            return;
        }
        int u = arr[idx][0], v = arr[idx][1];
        int du = delta[u], dv = delta[v];
        int newAbs = absSum - Math.abs(du) - Math.abs(dv) + Math.abs(du - 1) + Math.abs(dv + 1);
        delta[u] = du - 1;
        delta[v] = dv + 1;
        dfs(idx + 1, m, chosen + 1, newAbs, arr, delta, best);
        delta[u] = du;
        delta[v] = dv;
        dfs(idx + 1, m, chosen, absSum, arr, delta, best);
    }""",
        "brute": """        m = len(requests)
        best = 0
        for mask in range(1 << m):
            cnt = mask.bit_count()
            if cnt <= best:
                continue
            bal = [0] * n
            for i in range(m):
                if (mask >> i) & 1:
                    bal[requests[i][0]] -= 1
                    bal[requests[i][1]] += 1
            if all(x == 0 for x in bal):
                best = cnt
        return best""",
        "visible": [
            {"n": 5, "requests": [[0, 1], [1, 0], [0, 1], [1, 2], [2, 0], [3, 4]]},
            {"n": 3, "requests": [[0, 0], [1, 2], [2, 1]]},
            {"n": 4, "requests": [[0, 3], [3, 1], [1, 2], [2, 0]]},
        ],
        "hidden": [
            {"n": 1, "requests": [[0, 0]]},
            {"n": 2, "requests": [[0, 1]]},
            {"n": 3, "requests": [[0, 1], [1, 2], [0, 2]]},
            {"n": 4, "requests": [[0, 0], [1, 1], [2, 2], [3, 3]]},
            {"n": 6, "requests": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 2], [2, 0]]},
            {"n": 5, "requests": [[0, 1], [0, 1], [1, 0], [1, 2], [2, 1], [2, 3], [3, 0], [4, 4]]},
            {"n": 8, "requests": _rng_requests(7801, 8, 12)},
            {"n": 6, "requests": _rng_requests(7802, 6, 14)},
            {"n": 10, "requests": _rng_requests(7803, 10, 15)},
        ],
    },
    # 79
    {
        "slug": "79-distribute-repeating-integers",
        "title": "Distribute Repeating Integers",
        "difficulty": "Hard",
        "subtopic": "Constraint Pruning",
        "leetcode": 1655,
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "You are given an integer array `nums` containing at most 50 distinct values, and an integer array `quantity` where `quantity[j]` is the number of integers the `j`-th customer ordered. Determine whether it is possible to distribute elements from `nums` so that every customer `j` receives `quantity[j]` copies of the exact same integer value, using each element of `nums` at most once. Return `true` if such a distribution exists, and `false` otherwise.",
        "cons": [
            "1 <= nums.length <= 10^4",
            "1 <= nums[i] <= 1000",
            "1 <= quantity.length <= 10",
            "1 <= quantity[j] <= 10^4",
            "nums contains at most 50 distinct values.",
        ],
        "hints": [
            "Only the frequencies of distinct values in `nums` matter; discard any frequency smaller than `min(quantity)` and sort `quantity` in descending order so the most constrained orders are placed first.",
            "At each recursion depth, skip trying two frequency buckets that currently hold the exact same remaining count, as they produce symmetric subproblems.",
        ],
        "explanations": [
            "The counts are {1:1, 2:1, 3:1, 4:1}; no single integer appears twice, so customer 0 cannot receive 2 identical copies.",
            "The value 3 appears 3 times, so we can give two 3s to customer 0.",
            "We have three 1s and two 2s, satisfying orders of size 2 and 2 using 1s for one customer and 2s for the other.",
        ],
        "time": "O(m * k^m) pruned",
        "space": "O(k + m)",
        "method": "canDistribute",
        "params": [("nums", "int[]"), ("quantity", "int[]")],
        "ret": "boolean",
        "py": """        min_q = min(quantity)
        counts = sorted((c for c in Counter(nums).values() if c >= min_q), reverse=True)
        qty = sorted(quantity, reverse=True)
        if not counts or sum(counts) < sum(qty) or counts[0] < qty[0]:
            return False

        m = len(qty)
        k = len(counts)

        def dfs(idx: int) -> bool:
            if idx == m:
                return True
            need = qty[idx]
            seen: set[int] = set()
            for i in range(k):
                c = counts[i]
                if c >= need and c not in seen:
                    seen.add(c)
                    counts[i] = c - need
                    if dfs(idx + 1):
                        return True
                    counts[i] = c
            return False

        return dfs(0)""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) freq.merge(x, 1, Integer::sum);
        int minQ = Integer.MAX_VALUE, sumQ = 0;
        for (int q : quantity) {
            minQ = Math.min(minQ, q);
            sumQ += q;
        }
        List<Integer> list = new ArrayList<>();
        int sumC = 0;
        for (int c : freq.values()) {
            if (c >= minQ) {
                list.add(c);
                sumC += c;
            }
        }
        if (list.isEmpty() || sumC < sumQ) return false;
        list.sort(Collections.reverseOrder());
        int[] counts = new int[list.size()];
        for (int i = 0; i < counts.length; i++) counts[i] = list.get(i);

        int m = quantity.length;
        int[] qty = Arrays.copyOf(quantity, m);
        Arrays.sort(qty);
        for (int l = 0, r = m - 1; l < r; l++, r--) {
            int t = qty[l]; qty[l] = qty[r]; qty[r] = t;
        }
        if (counts[0] < qty[0]) return false;
        return dfs(0, qty, counts);""",
        "java_extra": """    private boolean dfs(int idx, int[] qty, int[] counts) {
        if (idx == qty.length) return true;
        int need = qty[idx];
        Set<Integer> seen = new HashSet<>();
        for (int i = 0; i < counts.length; i++) {
            int c = counts[i];
            if (c >= need && seen.add(c)) {
                counts[i] = c - need;
                if (dfs(idx + 1, qty, counts)) return true;
                counts[i] = c;
            }
        }
        return false;
    }""",
        "brute": """        counts = list(Counter(nums).values())
        m = len(quantity)
        full = (1 << m) - 1
        sub_sum = [0] * (1 << m)
        for mask in range(1, 1 << m):
            lsb = mask & -mask
            sub_sum[mask] = sub_sum[mask ^ lsb] + quantity[lsb.bit_length() - 1]
        dp = [False] * (1 << m)
        dp[0] = True
        for c in counts:
            ndp = dp[:]
            for mask in range(1 << m):
                if not dp[mask]:
                    continue
                rem = full ^ mask
                sub = rem
                while sub:
                    if sub_sum[sub] <= c:
                        ndp[mask | sub] = True
                    sub = (sub - 1) & rem
            dp = ndp
            if dp[full]:
                return True
        return dp[full]""",
        "visible": [
            {"nums": [1, 2, 3, 4], "quantity": [2]},
            {"nums": [1, 2, 3, 3], "quantity": [2]},
            {"nums": [1, 1, 2, 2], "quantity": [2, 2]},
        ],
        "hidden": [
            {"nums": [1], "quantity": [1]},
            {"nums": [1], "quantity": [2]},
            {"nums": [1, 1, 2, 2, 2, 2, 3, 3], "quantity": [2, 2, 3]},
            {"nums": [1, 1, 1, 1, 1, 2, 2, 2, 2], "quantity": [3, 3, 3]},
            {"nums": [1, 1, 1, 2, 2, 2, 3, 3, 3], "quantity": [2, 2, 2, 2]},
            {"nums": [1] * 6 + [2] * 6, "quantity": [4, 4, 2, 2]},
            {"nums": [1] * 5 + [2] * 5 + [3] * 5, "quantity": [4, 3, 3, 3, 2]},
            dict(zip(["nums", "quantity"], _rng_distribute(7901, 15, 8, 9, 6))),
            dict(zip(["nums", "quantity"], _rng_distribute(7902, 25, 10, 10, 7))),
        ],
    },
    # 80
    {
        "slug": "80-check-sum-of-distinct-powers-of-k",
        "title": "Check Sum of Distinct Powers of K",
        "difficulty": "Easy",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": "Given two positive integers `n` and `k`, return `true` if `n` can be represented as the sum of one or more distinct non-negative integer powers of `k` (that is, `n = k^{e_1} + k^{e_2} + ... + k^{e_t}` with `0 <= e_1 < e_2 < ... < e_t`), and `false` otherwise.",
        "cons": [
            "1 <= n <= 10^9",
            "2 <= k <= 10",
        ],
        "hints": [
            "In base `k`, every positive integer has a unique representation as a sum of `d_i * k^i` with `0 <= d_i < k`.",
            "Therefore `n` is a sum of distinct powers of `k` if and only if every base-`k` digit of `n` is `0` or `1`, which you can check recursively via `n % k <= 1` and recursing on `n // k`.",
        ],
        "explanations": [
            "12 = 3^1 + 3^2 (base-3 representation is 110), so return true.",
            "21 = 2*3^2 + 3^1 requires two copies of 3^2 (base-3 is 210), so return false.",
            "Every positive integer is a sum of distinct powers of 2 (its binary representation), so return true.",
        ],
        "time": "O(log_k n)",
        "space": "O(log_k n)",
        "method": "checkPowersOfK",
        "params": [("n", "int"), ("k", "int")],
        "ret": "boolean",
        "py": """        def check(x: int) -> bool:
            if x == 0:
                return True
            if x % k > 1:
                return False
            return check(x // k)

        return check(n)""",
        "java": """        return check(n, k);""",
        "java_extra": """    private boolean check(int x, int k) {
        if (x == 0) return true;
        if (x % k > 1) return false;
        return check(x / k, k);
    }""",
        "brute": """        powers = []
        p = 1
        while p <= n:
            powers.append(p)
            p *= k
        powers.reverse()
        m = len(powers)
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = suf[i + 1] + powers[i]

        def dfs(idx: int, rem: int) -> bool:
            if rem == 0:
                return True
            if idx == m or rem < 0 or rem > suf[idx]:
                return False
            if dfs(idx + 1, rem - powers[idx]):
                return True
            return dfs(idx + 1, rem)

        return dfs(0, n)""",
        "visible": [
            {"n": 12, "k": 3},
            {"n": 21, "k": 3},
            {"n": 19, "k": 2},
        ],
        "hidden": [
            {"n": 1, "k": 2},
            {"n": 1, "k": 10},
            {"n": 91, "k": 3},
            {"n": 1000000000, "k": 10},
            {"n": 111111111, "k": 10},
            {"n": 111111112, "k": 10},
            {"n": 1000000000, "k": 2},
            {"n": 5**12 + 5**7 + 5**3 + 1, "k": 5},
            {"n": 7**9 + 2 * 7**4 + 1, "k": 7},
        ],
    },
    # 81
    {
        "slug": "81-stepping-numbers",
        "title": "Stepping Numbers",
        "difficulty": "Easy",
        "subtopic": "Constraint Pruning",
        "leetcode": 1215,
        "companies": ["Google", "Amazon", "Meta", "Adobe"],
        "desc": "A stepping number is a non-negative integer whose adjacent digits have an absolute difference of exactly `1` (all single-digit integers `0` through `9` are stepping numbers). For example, `321` is a stepping number whereas `421` is not. Given two integers `low` and `high`, return a sorted ascending list of all stepping numbers in the inclusive range `[low, high]`.",
        "cons": [
            "0 <= low <= high <= 10^9",
        ],
        "hints": [
            "Instead of checking every integer in `[low, high]`, generate stepping numbers digit-by-digit starting from `1..9` (plus `0` if `low == 0`).",
            "From a stepping number ending in digit `d`, branch only to `cur * 10 + (d - 1)` (if `d > 0`) and `cur * 10 + (d + 1)` (if `d < 9`), pruning any branch exceeding `high`. Using BFS produces results already sorted in ascending order.",
        ],
        "explanations": [
            "All single-digit numbers 0..9 plus 10, 12, and 21 are stepping numbers in [0, 21].",
            "Only 10 and 12 lie in [10, 15] with adjacent digit difference 1.",
            "No integer between 13 and 20 has adjacent digits differing by 1, so return [].",
        ],
        "time": "O(2^D)",
        "space": "O(2^D)",
        "method": "countSteppingNumbers",
        "params": [("low", "int"), ("high", "int")],
        "ret": "List<Integer>",
        "py": """        res: list[int] = []
        if low == 0:
            res.append(0)
        q = deque(range(1, 10))
        while q:
            cur = q.popleft()
            if cur > high:
                continue
            if cur >= low:
                res.append(cur)
            last = cur % 10
            if last > 0:
                nxt = cur * 10 + (last - 1)
                if nxt <= high:
                    q.append(nxt)
            if last < 9:
                nxt = cur * 10 + (last + 1)
                if nxt <= high:
                    q.append(nxt)
        return res""",
        "java": """        List<Integer> res = new ArrayList<>();
        if (low == 0) res.add(0);
        ArrayDeque<Long> q = new ArrayDeque<>();
        for (long d = 1; d <= 9; d++) q.add(d);
        while (!q.isEmpty()) {
            long cur = q.poll();
            if (cur > high) continue;
            if (cur >= low) res.add((int) cur);
            long last = cur % 10;
            if (last > 0) {
                long nxt = cur * 10 + (last - 1);
                if (nxt <= high) q.add(nxt);
            }
            if (last < 9) {
                long nxt = cur * 10 + (last + 1);
                if (nxt <= high) q.add(nxt);
            }
        }
        return res;""",
        "brute": """        if high - low <= 50000:
            ans = []
            for x in range(low, high + 1):
                s = str(x)
                if all(abs(ord(s[i]) - ord(s[i + 1])) == 1 for i in range(len(s) - 1)):
                    ans.append(x)
            return ans
        ans = []
        if low == 0:
            ans.append(0)

        def dfs(cur: int) -> None:
            if cur > high:
                return
            if cur >= low:
                ans.append(cur)
            d = cur % 10
            if d > 0:
                dfs(cur * 10 + d - 1)
            if d < 9:
                dfs(cur * 10 + d + 1)

        for start in range(1, 10):
            dfs(start)
        ans.sort()
        return ans""",
        "visible": [
            {"low": 0, "high": 21},
            {"low": 10, "high": 15},
            {"low": 13, "high": 20},
        ],
        "hidden": [
            {"low": 0, "high": 0},
            {"low": 7, "high": 7},
            {"low": 100, "high": 100},
            {"low": 98, "high": 102},
            {"low": 0, "high": 100},
            {"low": 1000, "high": 2500},
            {"low": 98765432, "high": 987654321},
            {"low": 100000000, "high": 200000000},
            {"low": 900000000, "high": 1000000000},
        ],
    },
    # 82
    {
        "slug": "82-count-valid-parentheses-bounded-depth",
        "title": "Count Valid Parentheses With Bounded Depth",
        "difficulty": "Easy",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Atlassian"],
        "desc": "Given two positive integers `n` and `maxDepth`, return the number of distinct valid balanced parentheses strings consisting of `n` pairs of `'('` and `')'` (length `2 * n`) whose maximum nesting depth never exceeds `maxDepth`. The nesting depth at any prefix is the number of unmatched `'('` characters currently open.",
        "cons": [
            "1 <= n <= 12",
            "1 <= maxDepth <= n",
        ],
        "hints": [
            "Track the remaining positions (or remaining `'('` and `')'` counts) together with the current open depth `depth`.",
            "Prune any branch where `depth < 0`, `depth > maxDepth`, or `depth > remainingSteps`, and memoize on `(pos, depth)` for an `O(n * maxDepth)` solution.",
        ],
        "explanations": [
            "Of the 5 balanced strings for n = 3, only \"((()))\" exceeds depth 2, leaving 4 valid strings.",
            "With maxDepth = 1, only \"()()()\" stays within depth 1.",
            "With maxDepth = n = 3, all 5 Catalan strings of 3 pairs are allowed.",
        ],
        "time": "O(n * maxDepth)",
        "space": "O(n * maxDepth)",
        "method": "countBoundedParentheses",
        "params": [("n", "int"), ("maxDepth", "int")],
        "ret": "int",
        "py": """        total = 2 * n

        @lru_cache(maxsize=None)
        def dfs(pos: int, depth: int) -> int:
            rem = total - pos
            if depth < 0 or depth > maxDepth or depth > rem:
                return 0
            if pos == total:
                return 1 if depth == 0 else 0
            return dfs(pos + 1, depth + 1) + dfs(pos + 1, depth - 1)

        return dfs(0, 0)""",
        "java": """        int total = 2 * n;
        int[][] memo = new int[total + 1][maxDepth + 1];
        for (int[] row : memo) Arrays.fill(row, -1);
        return dfs(0, 0, total, maxDepth, memo);""",
        "java_extra": """    private int dfs(int pos, int depth, int total, int maxDepth, int[][] memo) {
        int rem = total - pos;
        if (depth < 0 || depth > maxDepth || depth > rem) return 0;
        if (pos == total) return depth == 0 ? 1 : 0;
        if (memo[pos][depth] != -1) return memo[pos][depth];
        int ans = dfs(pos + 1, depth + 1, total, maxDepth, memo)
                + dfs(pos + 1, depth - 1, total, maxDepth, memo);
        memo[pos][depth] = ans;
        return ans;
    }""",
        "brute": """        def bt(opened: int, closed: int) -> int:
            depth = opened - closed
            if depth > maxDepth:
                return 0
            if opened == n and closed == n:
                return 1
            res = 0
            if opened < n and depth < maxDepth:
                res += bt(opened + 1, closed)
            if closed < opened:
                res += bt(opened, closed + 1)
            return res

        return bt(0, 0)""",
        "visible": [
            {"n": 3, "maxDepth": 2},
            {"n": 3, "maxDepth": 1},
            {"n": 3, "maxDepth": 3},
        ],
        "hidden": [
            {"n": 1, "maxDepth": 1},
            {"n": 2, "maxDepth": 1},
            {"n": 2, "maxDepth": 2},
            {"n": 4, "maxDepth": 2},
            {"n": 5, "maxDepth": 3},
            {"n": 7, "maxDepth": 2},
            {"n": 9, "maxDepth": 4},
            {"n": 11, "maxDepth": 5},
            {"n": 12, "maxDepth": 12},
        ],
    },
    # 83
    {
        "slug": "83-graph-m-coloring",
        "title": "Graph M-Coloring Decision",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Oracle"],
        "desc": "Given an undirected simple graph with `n` vertices numbered `0` to `n - 1`, an array `edges` where `edges[i] = [u, v]` denotes an undirected edge between `u` and `v`, and a positive integer `m`, determine whether every vertex can be assigned a color from `{1, ..., m}` such that no two adjacent vertices share the same color. Return `true` if a proper `m`-coloring exists, and `false` otherwise.",
        "cons": [
            "1 <= n <= 16",
            "0 <= edges.length <= n * (n - 1) / 2",
            "edges[i].length == 2",
            "0 <= edges[i][0], edges[i][1] < n",
            "edges[i][0] != edges[i][1], with no duplicate undirected edges.",
            "1 <= m <= n",
        ],
        "hints": [
            "Order vertices dynamically using DSATUR / Minimum Remaining Values (pick the uncolored vertex with the highest number of distinct colors already used among its neighbors, breaking ties by highest degree).",
            "Break color-permutation symmetry: when considering unused colors for a vertex, only try the smallest brand-new color (`usedColors`) rather than all remaining unused colors.",
        ],
        "explanations": [
            "A 4-vertex graph with edges forming a square plus one diagonal can be 3-colored (e.g., colors [1, 2, 1, 3]).",
            "A triangle (K3) requires at least 3 colors, so m = 2 is impossible.",
            "With no edges, every vertex can share the single color 1.",
        ],
        "time": "O(m^n) pruned",
        "space": "O(n + E)",
        "method": "canColorGraph",
        "params": [("n", "int"), ("edges", "int[][]"), ("m", "int")],
        "ret": "boolean",
        "py": """        adj = [0] * n
        deg = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        for i in range(n):
            deg[i] = adj[i].bit_count()

        if m >= n or not edges:
            return True
        if m == 1:
            return False

        color = [-1] * n
        adj_list = [[v for v in range(n) if (adj[u] >> v) & 1] for u in range(n)]
        used_mask = [0] * n

        def dfs(colored: int, max_used: int) -> bool:
            if colored == n:
                return True
            best_u = -1
            best_sat = -1
            best_deg = -1
            for u in range(n):
                if color[u] == -1:
                    sat = used_mask[u].bit_count()
                    if sat >= m:
                        return False
                    if sat > best_sat or (sat == best_sat and deg[u] > best_deg):
                        best_sat = sat
                        best_deg = deg[u]
                        best_u = u

            limit = min(m, max_used + 1)
            for c in range(limit):
                if (used_mask[best_u] >> c) & 1:
                    continue
                color[best_u] = c
                changed = []
                bit = 1 << c
                ok = True
                for nb in adj_list[best_u]:
                    if color[nb] == -1 and not (used_mask[nb] & bit):
                        used_mask[nb] |= bit
                        changed.append(nb)
                        if used_mask[nb].bit_count() == m:
                            ok = False
                            break
                if ok and dfs(colored + 1, max(max_used, c + 1)):
                    return True
                for nb in changed:
                    used_mask[nb] ^= bit
                color[best_u] = -1
            return False

        return dfs(0, 0)""",
        "java": """        if (m >= n || edges.length == 0) return true;
        if (m == 1) return false;
        int[][] adj = new int[n][];
        int[] deg = new int[n];
        for (int[] e : edges) {
            deg[e[0]]++;
            deg[e[1]]++;
        }
        for (int i = 0; i < n; i++) adj[i] = new int[deg[i]];
        int[] ptr = new int[n];
        for (int[] e : edges) {
            adj[e[0]][ptr[e[0]]++] = e[1];
            adj[e[1]][ptr[e[1]]++] = e[0];
        }
        int[] color = new int[n];
        Arrays.fill(color, -1);
        int[] usedMask = new int[n];
        return dfs(0, 0, n, m, adj, deg, color, usedMask);""",
        "java_extra": """    private boolean dfs(int colored, int maxUsed, int n, int m, int[][] adj, int[] deg, int[] color, int[] usedMask) {
        if (colored == n) return true;
        int bestU = -1, bestSat = -1, bestDeg = -1;
        for (int u = 0; u < n; u++) {
            if (color[u] == -1) {
                int sat = Integer.bitCount(usedMask[u]);
                if (sat >= m) return false;
                if (sat > bestSat || (sat == bestSat && deg[u] > bestDeg)) {
                    bestSat = sat;
                    bestDeg = deg[u];
                    bestU = u;
                }
            }
        }
        int limit = Math.min(m, maxUsed + 1);
        int[] changed = new int[adj[bestU].length];
        for (int c = 0; c < limit; c++) {
            int bit = 1 << c;
            if ((usedMask[bestU] & bit) != 0) continue;
            color[bestU] = c;
            int chLen = 0;
            boolean ok = true;
            for (int nb : adj[bestU]) {
                if (color[nb] == -1 && (usedMask[nb] & bit) == 0) {
                    usedMask[nb] |= bit;
                    changed[chLen++] = nb;
                    if (Integer.bitCount(usedMask[nb]) == m) {
                        ok = false;
                        break;
                    }
                }
            }
            if (ok && dfs(colored + 1, Math.max(maxUsed, c + 1), n, m, adj, deg, color, usedMask)) {
                return true;
            }
            for (int i = 0; i < chLen; i++) usedMask[changed[i]] ^= bit;
            color[bestU] = -1;
        }
        return false;
    }""",
        "brute": """        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        order = sorted(range(n), key=lambda u: -len(adj[u]))
        color = [-1] * n

        def bt(idx: int, used: int) -> bool:
            if idx == n:
                return True
            u = order[idx]
            for c in range(min(m, used + 1)):
                if all(color[nb] != c for nb in adj[u]):
                    color[u] = c
                    if bt(idx + 1, max(used, c + 1)):
                        return True
                    color[u] = -1
            return False

        return bt(0, 0)""",
        "visible": [
            {"n": 4, "edges": [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]], "m": 3},
            {"n": 3, "edges": [[0, 1], [1, 2], [2, 0]], "m": 2},
            {"n": 4, "edges": [], "m": 1},
        ],
        "hidden": [
            {"n": 1, "edges": [], "m": 1},
            {"n": 4, "edges": [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], "m": 3},
            {"n": 4, "edges": [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], "m": 4},
            {"n": 5, "edges": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], "m": 2},
            {"n": 5, "edges": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]], "m": 3},
            {"n": 6, "edges": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]], "m": 2},
            # Petersen graph (10 vertices, chromatic number 3)
            {"n": 10, "edges": [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [5, 7], [7, 9], [9, 6], [6, 8], [8, 5], [0, 5], [1, 6], [2, 7], [3, 8], [4, 9]], "m": 3},
            {"n": 12, "edges": _rng_graph(8301, 12, 0.45), "m": 4},
            {"n": 14, "edges": _rng_graph(8302, 14, 0.35), "m": 3},
        ],
    },
    # 84
    {
        "slug": "84-n-queens-ii",
        "title": "N-Queens II",
        "difficulty": "Hard",
        "subtopic": "Board Puzzles",
        "leetcode": 52,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple", "Bloomberg"],
        "desc": "The n-queens puzzle asks how many distinct ways `n` queens can be placed on an `n x n` chessboard so that no two queens attack each other (no two queens share the same row, column, or diagonal). Given an integer `n`, return the total number of distinct valid solutions.",
        "cons": [
            "1 <= n <= 10",
        ],
        "hints": [
            "Place exactly one queen per row from row `0` to row `n - 1`.",
            "Encode attacked columns, main diagonals, and anti-diagonals as bitmasks `cols`, `d1`, and `d2`, and iterate directly over available bits `avail = allMask & ~(cols | d1 | d2)` using `bit = avail & -avail`.",
        ],
        "explanations": [
            "There are exactly 2 distinct solutions to the 4-queens puzzle.",
            "A single queen on a 1x1 board has 1 valid placement.",
        ],
        "time": "O(n!)",
        "space": "O(n)",
        "method": "totalNQueens",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        all_mask = (1 << n) - 1

        def dfs(cols: int, d1: int, d2: int) -> int:
            if cols == all_mask:
                return 1
            count = 0
            avail = all_mask & ~(cols | d1 | d2)
            while avail:
                bit = avail & -avail
                avail ^= bit
                count += dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1)
            return count

        return dfs(0, 0, 0)""",
        "java": """        int allMask = (1 << n) - 1;
        return dfs(0, 0, 0, allMask);""",
        "java_extra": """    private int dfs(int cols, int d1, int d2, int allMask) {
        if (cols == allMask) return 1;
        int count = 0;
        int avail = allMask & ~(cols | d1 | d2);
        while (avail != 0) {
            int bit = avail & -avail;
            avail ^= bit;
            count += dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >>> 1, allMask);
        }
        return count;
    }""",
        "brute": """        cols: set[int] = set()
        d1: set[int] = set()
        d2: set[int] = set()

        def bt(r: int) -> int:
            if r == n:
                return 1
            total = 0
            for c in range(n):
                if c not in cols and (r - c) not in d1 and (r + c) not in d2:
                    cols.add(c)
                    d1.add(r - c)
                    d2.add(r + c)
                    total += bt(r + 1)
                    cols.remove(c)
                    d1.remove(r - c)
                    d2.remove(r + c)
            return total

        return bt(0)""",
        "visible": [
            {"n": 4},
            {"n": 1},
        ],
        "hidden": [
            {"n": 2},
            {"n": 3},
            {"n": 5},
            {"n": 6},
            {"n": 7},
            {"n": 8},
            {"n": 9},
            {"n": 10},
        ],
    },
    # 85
    {
        "slug": "85-path-with-maximum-gold",
        "title": "Path with Maximum Gold",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "leetcode": 1219,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": "In a gold mine represented by an `m x n` integer matrix `grid`, each cell holds a non-negative amount of gold (`0` means empty/impassable). Return the maximum total gold you can collect on a simple 4-directional walk (up, down, left, right) starting and ending at any positive cell, never revisiting a cell, and never stepping into a cell with `0` gold. If no cell contains gold, return `0`.",
        "cons": [
            "1 <= grid.length <= 15",
            "1 <= grid[i].length <= 15",
            "0 <= grid[i][j] <= 100",
            "There are at most 20 cells containing gold.",
        ],
        "hints": [
            "Launch DFS backtracking from every cell with `grid[r][c] > 0`, temporarily zeroing out visited cells in-place and restoring them when backtracking.",
            "Precompute the total gold in each connected component of positive cells so you can skip starting in any component whose total gold cannot beat the current best, and stop early if a component's entire gold is collected.",
        ],
        "explanations": [
            "The optimal path 9 -> 8 -> 7 collects 24 gold.",
            "The optimal path 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7 collects 28 gold.",
            "There are no cells with positive gold, so return 0.",
        ],
        "time": "O(G * 3^G)",
        "space": "O(G)",
        "method": "getMaximumGold",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        comp_id = [[-1] * n for _ in range(m)]
        comp_sum: list[int] = []

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0 and comp_id[r][c] == -1:
                    cid = len(comp_sum)
                    q = deque([(r, c)])
                    comp_id[r][c] = cid
                    s = 0
                    while q:
                        x, y = q.popleft()
                        s += grid[x][y]
                        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                            if 0 <= nx < m and 0 <= ny < n and grid[nx][ny] > 0 and comp_id[nx][ny] == -1:
                                comp_id[nx][ny] = cid
                                q.append((nx, ny))
                    comp_sum.append(s)

        if not comp_sum:
            return 0
        max_possible = max(comp_sum)
        best = 0

        def dfs(r: int, c: int, cur: int, cap: int) -> None:
            nonlocal best
            val = grid[r][c]
            cur += val
            if cur > best:
                best = cur
            if best == cap:
                return
            grid[r][c] = 0
            if r > 0 and grid[r - 1][c] > 0:
                dfs(r - 1, c, cur, cap)
            if r + 1 < m and grid[r + 1][c] > 0 and best < cap:
                dfs(r + 1, c, cur, cap)
            if c > 0 and grid[r][c - 1] > 0 and best < cap:
                dfs(r, c - 1, cur, cap)
            if c + 1 < n and grid[r][c + 1] > 0 and best < cap:
                dfs(r, c + 1, cur, cap)
            grid[r][c] = val

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0:
                    cap = comp_sum[comp_id[r][c]]
                    if cap > best:
                        dfs(r, c, 0, cap)
                        if best == max_possible:
                            return best
        return best""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] compId = new int[m][n];
        for (int[] row : compId) Arrays.fill(row, -1);
        List<Integer> compSum = new ArrayList<>();
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > 0 && compId[r][c] == -1) {
                    int cid = compSum.size();
                    ArrayDeque<int[]> q = new ArrayDeque<>();
                    q.add(new int[]{r, c});
                    compId[r][c] = cid;
                    int s = 0;
                    while (!q.isEmpty()) {
                        int[] cur = q.poll();
                        s += grid[cur[0]][cur[1]];
                        for (int d = 0; d < 4; d++) {
                            int nx = cur[0] + dr[d], ny = cur[1] + dc[d];
                            if (nx >= 0 && nx < m && ny >= 0 && ny < n && grid[nx][ny] > 0 && compId[nx][ny] == -1) {
                                compId[nx][ny] = cid;
                                q.add(new int[]{nx, ny});
                            }
                        }
                    }
                    compSum.add(s);
                }
            }
        }
        if (compSum.isEmpty()) return 0;
        int maxPossible = 0;
        for (int s : compSum) maxPossible = Math.max(maxPossible, s);
        int[] best = new int[1];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] > 0) {
                    int cap = compSum.get(compId[r][c]);
                    if (cap > best[0]) {
                        dfs(grid, r, c, 0, cap, m, n, best);
                        if (best[0] == maxPossible) return best[0];
                    }
                }
            }
        }
        return best[0];""",
        "java_extra": """    private void dfs(int[][] grid, int r, int c, int cur, int cap, int m, int n, int[] best) {
        int val = grid[r][c];
        cur += val;
        if (cur > best[0]) best[0] = cur;
        if (best[0] == cap) return;
        grid[r][c] = 0;
        if (r > 0 && grid[r - 1][c] > 0) dfs(grid, r - 1, c, cur, cap, m, n, best);
        if (r + 1 < m && grid[r + 1][c] > 0 && best[0] < cap) dfs(grid, r + 1, c, cur, cap, m, n, best);
        if (c > 0 && grid[r][c - 1] > 0 && best[0] < cap) dfs(grid, r, c - 1, cur, cap, m, n, best);
        if (c + 1 < n && grid[r][c + 1] > 0 && best[0] < cap) dfs(grid, r, c + 1, cur, cap, m, n, best);
        grid[r][c] = val;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        best = 0

        def bt(r: int, c: int, vis: set[tuple[int, int]], acc: int) -> None:
            nonlocal best
            if acc > best:
                best = acc
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0 and (nr, nc) not in vis:
                    vis.add((nr, nc))
                    bt(nr, nc, vis, acc + grid[nr][nc])
                    vis.remove((nr, nc))

        for r in range(m):
            for c in range(n):
                if grid[r][c] > 0:
                    bt(r, c, {(r, c)}, grid[r][c])
        return best""",
        "visible": [
            {"grid": [[0, 6, 0], [5, 8, 7], [0, 9, 0]]},
            {"grid": [[1, 0, 7], [2, 0, 6], [3, 4, 5], [0, 3, 0], [9, 0, 20]]},
            {"grid": [[0, 0], [0, 0]]},
        ],
        "hidden": [
            {"grid": [[42]]},
            {"grid": [[0]]},
            {"grid": [[1, 2, 3, 4, 5]]},
            {"grid": [[10], [0], [25], [15]]},
            {"grid": [[10, 0, 5], [0, 20, 0], [5, 0, 10]]},
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"grid": [[5, 3, 0, 4], [2, 8, 6, 0], [0, 7, 9, 1], [10, 0, 0, 12]]},
            {"grid": _rng_gold_grid(8501, 5, 5, 11)},
            {"grid": _rng_gold_grid(8502, 6, 6, 13)},
        ],
    },
    # 86
    {
        "slug": "86-unique-paths-iii",
        "title": "Unique Paths III",
        "difficulty": "Hard",
        "subtopic": "Board Puzzles",
        "leetcode": 980,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": "You are given an `m x n` integer matrix `grid` where `grid[i][j]` is `1` (the starting square, exactly one), `2` (the ending square, exactly one), `0` (an empty square we can walk over), or `-1` (an obstacle we cannot walk over). Return the number of 4-directional walks from the starting square to the ending square that visit every non-obstacle square (`0`, `1`, and `2`) exactly once.",
        "cons": [
            "1 <= grid.length <= 20",
            "1 <= grid[i].length <= 20",
            "1 <= m * n <= 20",
            "grid[i][j] is -1, 0, 1, or 2.",
            "There is exactly one 1 and exactly one 2 in grid.",
        ],
        "hints": [
            "Count the total number of non-obstacle squares `need` (all `0`s plus the `1` and `2`), and launch DFS backtracking from the starting square `1`.",
            "Only count reaching `2` when every remaining non-obstacle square has already been visited (`rem == 1`); otherwise prune immediately upon hitting `2` early.",
        ],
        "explanations": [
            "There are 2 Hamiltonian walks from (0,0) to (2,2) covering all 11 non-obstacle squares.",
            "There are 4 distinct walks covering every square from (0,0) to (2,3) on this 3x4 board.",
            "On this 2x2 board with 1 at (0,1) and 2 at (1,0), parity prevents visiting all 4 cells and ending at (1,0), so return 0.",
        ],
        "time": "O(3^(m*n))",
        "space": "O(m * n)",
        "method": "uniquePathsIII",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        sr = sc = 0
        need = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    need += 1
                    if grid[r][c] == 1:
                        sr, sc = r, c

        def dfs(r: int, c: int, rem: int) -> int:
            if grid[r][c] == 2:
                return 1 if rem == 1 else 0
            if rem == 1:
                return 0
            saved = grid[r][c]
            grid[r][c] = -1
            ans = 0
            if r > 0 and grid[r - 1][c] != -1:
                ans += dfs(r - 1, c, rem - 1)
            if r + 1 < m and grid[r + 1][c] != -1:
                ans += dfs(r + 1, c, rem - 1)
            if c > 0 and grid[r][c - 1] != -1:
                ans += dfs(r, c - 1, rem - 1)
            if c + 1 < n and grid[r][c + 1] != -1:
                ans += dfs(r, c + 1, rem - 1)
            grid[r][c] = saved
            return ans

        return dfs(sr, sc, need)""",
        "java": """        int m = grid.length, n = grid[0].length;
        int sr = 0, sc = 0, need = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] != -1) {
                    need++;
                    if (grid[r][c] == 1) {
                        sr = r;
                        sc = c;
                    }
                }
            }
        }
        return dfs(grid, sr, sc, need, m, n);""",
        "java_extra": """    private int dfs(int[][] grid, int r, int c, int rem, int m, int n) {
        if (grid[r][c] == 2) return rem == 1 ? 1 : 0;
        if (rem == 1) return 0;
        int saved = grid[r][c];
        grid[r][c] = -1;
        int ans = 0;
        if (r > 0 && grid[r - 1][c] != -1) ans += dfs(grid, r - 1, c, rem - 1, m, n);
        if (r + 1 < m && grid[r + 1][c] != -1) ans += dfs(grid, r + 1, c, rem - 1, m, n);
        if (c > 0 && grid[r][c - 1] != -1) ans += dfs(grid, r, c - 1, rem - 1, m, n);
        if (c + 1 < n && grid[r][c + 1] != -1) ans += dfs(grid, r, c + 1, rem - 1, m, n);
        grid[r][c] = saved;
        return ans;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        cells = []
        idx_map = {}
        start_i = end_i = -1
        for r in range(m):
            for c in range(n):
                if grid[r][c] != -1:
                    idx_map[(r, c)] = len(cells)
                    if grid[r][c] == 1:
                        start_i = len(cells)
                    elif grid[r][c] == 2:
                        end_i = len(cells)
                    cells.append((r, c))
        k = len(cells)
        adj = [[] for _ in range(k)]
        for i, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (nr, nc) in idx_map:
                    adj[i].append(idx_map[(nr, nc)])
        full = (1 << k) - 1
        dp = [defaultdict(int) for _ in range(k)]
        dp[start_i][1 << start_i] = 1
        # Process masks in increasing popcount order
        by_pc: dict[int, list[tuple[int, int]]] = defaultdict(list)
        layers: list[dict[tuple[int, int], int]] = [defaultdict(int) for _ in range(k)]
        layers[0][(start_i, 1 << start_i)] = 1
        for step in range(k - 1):
            cur_layer = layers[step]
            nxt_layer = layers[step + 1]
            for (u, mask), ways in cur_layer.items():
                if u == end_i:
                    continue
                for v in adj[u]:
                    if not (mask & (1 << v)):
                        nxt_layer[(v, mask | (1 << v))] += ways
        return layers[k - 1].get((end_i, full), 0)""",
        "visible": [
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]},
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]},
            {"grid": [[0, 1], [2, 0]]},
        ],
        "hidden": [
            {"grid": [[1, 2]]},
            {"grid": [[1, -1, 2]]},
            {"grid": [[1, 0, 0, 0, 2]]},
            {"grid": [[1], [0], [0], [2]]},
            {"grid": [[1, 0, 0], [0, -1, 0], [0, 0, 2]]},
            {"grid": [[1, 0, 0], [0, 0, 0], [0, 0, 2]]},
            {"grid": [[1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]},
            {"grid": [[1, 0, 0, 0, 0], [0, 0, -1, 0, 0], [0, 0, 0, 0, 2]]},
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 2]]},
        ],
    },
    # 87
    {
        "slug": "87-rat-in-a-maze-all-paths",
        "title": "Rat in a Maze All Paths",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Amazon", "Google", "Microsoft", "Meta", "Adobe"],
        "desc": "Given an `n x n` binary matrix `maze` where `1` represents an open cell and `0` represents a blocked cell, a rat starts at `(0, 0)` and wants to reach `(n - 1, n - 1)`. At each step, the rat can move one cell Down (`'D'`), Left (`'L'`), Right (`'R'`), or Up (`'U'`) into an open cell, and no cell may be visited more than once. Return a list of all distinct valid paths from `(0, 0)` to `(n - 1, n - 1)` sorted in lexicographical order. If `(0, 0)` or `(n - 1, n - 1)` is `0`, or no path exists, return an empty list `[]`. If `n == 1` and `maze[0][0] == 1`, return `[\"\"]`.",
        "cons": [
            "1 <= maze.length <= 5",
            "maze[i].length == maze.length",
            "maze[i][j] is 0 or 1.",
        ],
        "hints": [
            "Explore the four directions in alphabetical order `D, L, R, U` during DFS backtracking so valid paths are naturally emitted in exact lexicographical order.",
            "Mark each visited cell as `0` before recursing and restore it to `1` on backtrack; handle `maze[0][0] == 0` and `maze[n - 1][n - 1] == 0` up front.",
        ],
        "explanations": [
            "On this 4x4 maze, the two simple paths in lexicographical order are \"DDRDRR\" and \"DRDDRR\".",
            "On an open 2x2 maze, the rat can go Down then Right (\"DR\") or Right then Down (\"RD\").",
            "The destination cell (1, 1) is blocked, so no valid path exists.",
        ],
        "time": "O(3^(n^2))",
        "space": "O(n^2)",
        "method": "findMazePaths",
        "params": [("maze", "int[][]")],
        "ret": "List<String>",
        "py": """        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return []
        res: list[str] = []
        path: list[str] = []
        dirs = (("D", 1, 0), ("L", 0, -1), ("R", 0, 1), ("U", -1, 0))

        def dfs(r: int, c: int) -> None:
            if r == n - 1 and c == n - 1:
                res.append("".join(path))
                return
            maze[r][c] = 0
            for ch, dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    path.append(ch)
                    dfs(nr, nc)
                    path.pop()
            maze[r][c] = 1

        dfs(0, 0)
        return res""",
        "java": """        int n = maze.length;
        List<String> res = new ArrayList<>();
        if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return res;
        StringBuilder path = new StringBuilder();
        dfs(maze, 0, 0, n, path, res);
        return res;""",
        "java_extra": """    private static final char[] DCH = {'D', 'L', 'R', 'U'};
    private static final int[] DR = {1, 0, 0, -1};
    private static final int[] DC = {0, -1, 1, 0};

    private void dfs(int[][] maze, int r, int c, int n, StringBuilder path, List<String> res) {
        if (r == n - 1 && c == n - 1) {
            res.add(path.toString());
            return;
        }
        maze[r][c] = 0;
        for (int d = 0; d < 4; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < n && nc >= 0 && nc < n && maze[nr][nc] == 1) {
                path.append(DCH[d]);
                dfs(maze, nr, nc, n, path, res);
                path.deleteCharAt(path.length() - 1);
            }
        }
        maze[r][c] = 1;
    }""",
        "brute": """        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return []
        ans = []
        q = deque([(0, 0, 1, "")])
        while q:
            r, c, mask, p = q.popleft()
            if r == n - 1 and c == n - 1:
                ans.append(p)
                continue
            for ch, dr, dc in (("U", -1, 0), ("R", 0, 1), ("D", 1, 0), ("L", 0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        q.append((nr, nc, mask | bit, p + ch))
        ans.sort()
        return ans""",
        "visible": [
            {"maze": [[1, 0, 0, 0], [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1, 1]]},
            {"maze": [[1, 1], [1, 1]]},
            {"maze": [[1, 1], [1, 0]]},
        ],
        "hidden": [
            {"maze": [[1]]},
            {"maze": [[0]]},
            {"maze": [[0, 1], [1, 1]]},
            {"maze": [[1, 0, 1], [0, 1, 0], [1, 0, 1]]},
            {"maze": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"maze": [[1, 1, 1], [0, 0, 1], [1, 1, 1]]},
            # Requires moving 'L' and 'U' in a snake corridor
            {"maze": [[1, 1, 1, 1], [0, 0, 0, 1], [1, 1, 1, 1], [1, 0, 0, 1]]},
            {"maze": [[1, 1, 0, 1], [0, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 1]]},
            {"maze": [[1, 1, 1, 0, 1], [1, 0, 1, 1, 1], [1, 1, 0, 1, 0], [0, 1, 1, 1, 1], [1, 1, 0, 1, 1]]},
        ],
    },
    # 88
    {
        "slug": "88-count-rat-in-a-maze-paths",
        "title": "Count Rat in a Maze Paths",
        "difficulty": "Easy",
        "subtopic": "Board Puzzles",
        "companies": ["Amazon", "Microsoft", "Google", "Oracle"],
        "desc": "Given an `n x n` binary matrix `maze` where `1` represents an open cell and `0` represents a blocked cell, return the total number of distinct simple 4-directional paths (up, down, left, right) from `(0, 0)` to `(n - 1, n - 1)` that pass only through open (`1`) cells without visiting any cell more than once. If `(0, 0)` or `(n - 1, n - 1)` is `0`, return `0`. If `n == 1` and `maze[0][0] == 1`, return `1`.",
        "cons": [
            "1 <= maze.length <= 6",
            "maze[i].length == maze.length",
            "maze[i][j] is 0 or 1.",
        ],
        "hints": [
            "Return `0` immediately if `maze[0][0] == 0` or `maze[n - 1][n - 1] == 0`.",
            "Use DFS backtracking marking visited cells as `0` in-place before exploring the 4 neighbors, returning `1` when `(r, c) == (n - 1, n - 1)`, and restoring `1` on backtrack.",
        ],
        "explanations": [
            "On an open 2x2 grid there are 2 simple paths: (0,0)->(1,0)->(1,1) and (0,0)->(0,1)->(1,1).",
            "There are 2 valid simple paths from (0,0) to (3,3).",
            "Start cell (0,0) is blocked, so 0 paths exist.",
        ],
        "time": "O(3^(n^2))",
        "space": "O(n^2)",
        "method": "countMazePaths",
        "params": [("maze", "int[][]")],
        "ret": "int",
        "py": """        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return 0

        def dfs(r: int, c: int) -> int:
            if r == n - 1 and c == n - 1:
                return 1
            maze[r][c] = 0
            total = 0
            if r + 1 < n and maze[r + 1][c] == 1:
                total += dfs(r + 1, c)
            if r > 0 and maze[r - 1][c] == 1:
                total += dfs(r - 1, c)
            if c + 1 < n and maze[r][c + 1] == 1:
                total += dfs(r, c + 1)
            if c > 0 and maze[r][c - 1] == 1:
                total += dfs(r, c - 1)
            maze[r][c] = 1
            return total

        return dfs(0, 0)""",
        "java": """        int n = maze.length;
        if (maze[0][0] == 0 || maze[n - 1][n - 1] == 0) return 0;
        return dfs(maze, 0, 0, n);""",
        "java_extra": """    private int dfs(int[][] maze, int r, int c, int n) {
        if (r == n - 1 && c == n - 1) return 1;
        maze[r][c] = 0;
        int total = 0;
        if (r + 1 < n && maze[r + 1][c] == 1) total += dfs(maze, r + 1, c, n);
        if (r > 0 && maze[r - 1][c] == 1) total += dfs(maze, r - 1, c, n);
        if (c + 1 < n && maze[r][c + 1] == 1) total += dfs(maze, r, c + 1, n);
        if (c > 0 && maze[r][c - 1] == 1) total += dfs(maze, r, c - 1, n);
        maze[r][c] = 1;
        return total;
    }""",
        "brute": """        n = len(maze)
        if maze[0][0] == 0 or maze[n - 1][n - 1] == 0:
            return 0
        ans = 0
        stack = [(0, 0, 1)]
        while stack:
            r, c, mask = stack.pop()
            if r == n - 1 and c == n - 1:
                ans += 1
                continue
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        stack.append((nr, nc, mask | bit))
        return ans""",
        "visible": [
            {"maze": [[1, 1], [1, 1]]},
            {"maze": [[1, 0, 0, 0], [1, 1, 0, 1], [1, 1, 0, 0], [0, 1, 1, 1]]},
            {"maze": [[0, 1], [1, 1]]},
        ],
        "hidden": [
            {"maze": [[1]]},
            {"maze": [[0]]},
            {"maze": [[1, 1], [1, 0]]},
            {"maze": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"maze": [[1, 1, 1], [1, 0, 1], [1, 1, 1]]},
            {"maze": [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]},
            {"maze": [[1, 0, 1, 1], [1, 0, 1, 0], [1, 0, 1, 1], [1, 1, 1, 1]]},
            {"maze": [[1, 1, 1, 0, 1], [1, 0, 1, 1, 1], [1, 1, 1, 0, 1], [0, 1, 0, 1, 1], [1, 1, 1, 1, 1]]},
            {"maze": [[1, 1, 0, 1, 1, 1], [1, 1, 1, 1, 0, 1], [0, 1, 0, 1, 1, 1], [1, 1, 1, 0, 1, 0], [1, 0, 1, 1, 1, 1], [1, 1, 1, 0, 1, 1]]},
        ],
    },
    # 89
    {
        "slug": "89-count-word-search-paths",
        "title": "Count Word Search Paths in Grid",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "Given an `m x n` grid of characters `board` and a non-empty string `word`, return the total number of distinct simple 4-directional cell sequences `((r_0, c_0), (r_1, c_1), ..., (r_{L-1}, c_{L-1}))` such that `board[r_k][c_k] == word[k]` for every `0 <= k < word.length`, each consecutive pair of cells is horizontally or vertically adjacent, and no cell appears more than once in the sequence. Two paths are distinct if they differ in any cell coordinate `(r_k, c_k)`. Character matching is case-sensitive.",
        "cons": [
            "1 <= board.length <= 6",
            "1 <= board[i].length <= 6",
            "1 <= word.length <= 10",
            "board and word consist only of English letters.",
        ],
        "hints": [
            "First check whether `board` contains at least as many occurrences of every character as `word`; if not, immediately return `0`.",
            "From every cell matching `word[0]`, run DFS backtracking marking the current cell visited in-place (e.g. with `'#'`) and summing the counts returned from all matching 4-directional neighbors.",
        ],
        "explanations": [
            "\"AB\" can be spelled by (0,0)->(0,1) and (0,0)->(1,0), giving 2 distinct paths.",
            "Starting from either 'A', the word \"ABA\" can be traced along 4 distinct cell sequences without reusing any cell.",
            "\"XYZ\" cannot be formed on the board, so return 0.",
        ],
        "time": "O(m * n * 3^L)",
        "space": "O(L)",
        "method": "countWordPaths",
        "params": [("board", "char[][]"), ("word", "String")],
        "ret": "int",
        "py": """        m, n = len(board), len(board[0])
        L = len(word)
        if L > m * n:
            return 0
        bcnt = Counter(ch for row in board for ch in row)
        wcnt = Counter(word)
        for ch, need in wcnt.items():
            if bcnt[ch] < need:
                return 0
        if L == 1:
            return bcnt[word[0]]

        def dfs(r: int, c: int, idx: int) -> int:
            if idx == L - 1:
                return 1
            saved = board[r][c]
            board[r][c] = "#"
            nxt = word[idx + 1]
            total = 0
            if r > 0 and board[r - 1][c] == nxt:
                total += dfs(r - 1, c, idx + 1)
            if r + 1 < m and board[r + 1][c] == nxt:
                total += dfs(r + 1, c, idx + 1)
            if c > 0 and board[r][c - 1] == nxt:
                total += dfs(r, c - 1, idx + 1)
            if c + 1 < n and board[r][c + 1] == nxt:
                total += dfs(r, c + 1, idx + 1)
            board[r][c] = saved
            return total

        ans = 0
        first = word[0]
        for r in range(m):
            for c in range(n):
                if board[r][c] == first:
                    ans += dfs(r, c, 0)
        return ans""",
        "java": """        int m = board.length, n = board[0].length, L = word.length();
        if (L > m * n) return 0;
        int[] bcnt = new int[128];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) bcnt[board[r][c]]++;
        }
        int[] wcnt = new int[128];
        for (int i = 0; i < L; i++) {
            char ch = word.charAt(i);
            if (++wcnt[ch] > bcnt[ch]) return 0;
        }
        if (L == 1) return bcnt[word.charAt(0)];
        char[] chars = word.toCharArray();
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (board[r][c] == chars[0]) {
                    ans += dfs(board, chars, r, c, 0, m, n);
                }
            }
        }
        return ans;""",
        "java_extra": """    private int dfs(char[][] board, char[] word, int r, int c, int idx, int m, int n) {
        if (idx == word.length - 1) return 1;
        char saved = board[r][c];
        board[r][c] = '#';
        char nxt = word[idx + 1];
        int total = 0;
        if (r > 0 && board[r - 1][c] == nxt) total += dfs(board, word, r - 1, c, idx + 1, m, n);
        if (r + 1 < m && board[r + 1][c] == nxt) total += dfs(board, word, r + 1, c, idx + 1, m, n);
        if (c > 0 && board[r][c - 1] == nxt) total += dfs(board, word, r, c - 1, idx + 1, m, n);
        if (c + 1 < n && board[r][c + 1] == nxt) total += dfs(board, word, r, c + 1, idx + 1, m, n);
        board[r][c] = saved;
        return total;
    }""",
        "brute": """        m, n = len(board), len(board[0])
        L = len(word)
        stack = []
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0]:
                    stack.append((r, c, 0, 1 << (r * n + c)))
        ans = 0
        while stack:
            r, c, idx, mask = stack.pop()
            if idx == L - 1:
                ans += 1
                continue
            nxt = word[idx + 1]
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == nxt:
                    bit = 1 << (nr * n + nc)
                    if not (mask & bit):
                        stack.append((nr, nc, idx + 1, mask | bit))
        return ans""",
        "visible": [
            {"board": [["A", "B"], ["B", "C"]], "word": "AB"},
            {"board": [["A", "B"], ["B", "A"]], "word": "ABA"},
            {"board": [["A", "B"], ["C", "D"]], "word": "XYZ"},
        ],
        "hidden": [
            {"board": [["a"]], "word": "a"},
            {"board": [["a"]], "word": "A"},
            {"board": [["A", "A", "A"]], "word": "A"},
            {"board": [["A", "B", "A"], ["B", "A", "B"], ["A", "B", "A"]], "word": "ABABA"},
            {"board": [["C", "A", "T"], ["A", "T", "A"], ["T", "A", "C"]], "word": "CAT"},
            {"board": [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "word": "SEE"},
            {"board": [["a", "b", "c"], ["b", "c", "d"], ["c", "d", "e"]], "word": "abcde"},
            {"board": [["A", "B", "C", "D"], ["B", "C", "D", "E"], ["C", "D", "E", "F"], ["D", "E", "F", "G"]], "word": "ABCDEFG"},
            {"board": [["P", "Q", "P", "Q", "P"], ["Q", "P", "Q", "P", "Q"], ["P", "Q", "R", "Q", "P"], ["Q", "P", "Q", "P", "Q"], ["P", "Q", "P", "Q", "P"]], "word": "PQRQP"},
        ],
    },
    # 90
    {
        "slug": "90-open-knights-tour-exists",
        "title": "Open Knight Tour Existence",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Microsoft", "Meta", "Goldman Sachs"],
        "desc": "Given board dimensions `rows` and `cols` and a starting square `(startRow, startCol)`, determine whether there exists an open Knight's Tour starting at `(startRow, startCol)` that visits every square of the `rows x cols` chessboard exactly once using standard chess knight moves `(±1, ±2)` and `(±2, ±1)`. Return `true` if such a tour exists, and `false` otherwise.",
        "cons": [
            "1 <= rows <= 5",
            "1 <= cols <= 5",
            "0 <= startRow < rows",
            "0 <= startCol < cols",
        ],
        "hints": [
            "On an odd-sized board (`rows * cols` odd), a knight alternates square colors on every move, so a tour can only start on a majority-color square where `(startRow + startCol) % 2 == 0`.",
            "Order candidate moves by Warnsdorff's heuristic (fewest onward unvisited moves first) and prune immediately whenever `>= 2` unvisited squares remain and any unvisited square has `0` unvisited neighbors.",
        ],
        "explanations": [
            "A 5x5 board starting at corner (0, 0) (even parity) admits an open Knight's Tour.",
            "On a 5x5 board, (0, 1) has odd color parity (minority color), so no Knight's Tour can visit all 25 squares.",
            "No 4x4 board admits an open Knight's Tour from any starting square.",
        ],
        "time": "O(8^(rows*cols)) pruned",
        "space": "O(rows * cols)",
        "method": "hasOpenKnightsTour",
        "params": [("rows", "int"), ("cols", "int"), ("startRow", "int"), ("startCol", "int")],
        "ret": "boolean",
        "py": """        total = rows * cols
        if total == 1:
            return True
        if total % 2 == 1 and (startRow + startCol) % 2 == 1:
            return False

        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        adj: list[list[int]] = [[] for _ in range(total)]
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        adj[u].append(nr * cols + nc)

        deg = [len(adj[u]) for u in range(total)]
        if any(d == 0 for d in deg):
            return False

        start = startRow * cols + startCol
        visited = [False] * total
        visited[start] = True
        for w in adj[start]:
            deg[w] -= 1
        if total >= 3 and any(not visited[u] and deg[u] == 0 for u in range(total)):
            return False

        def dfs(u: int, count: int) -> bool:
            if count == total:
                return True
            cands = [v for v in adj[u] if not visited[v]]
            cands.sort(key=lambda v: deg[v])
            for v in cands:
                visited[v] = True
                dead = False
                for w in adj[v]:
                    if not visited[w]:
                        deg[w] -= 1
                        if deg[w] == 0:
                            dead = True
                if count + 1 == total:
                    return True
                if not (dead and count + 1 <= total - 2):
                    if dfs(v, count + 1):
                        return True
                for w in adj[v]:
                    if not visited[w]:
                        deg[w] += 1
                visited[v] = False
            return False

        return dfs(start, 1)""",
        "java": """        int total = rows * cols;
        if (total == 1) return true;
        if (total % 2 == 1 && (startRow + startCol) % 2 == 1) return false;

        int[][] moves = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        int[][] adj = new int[total][];
        int[] deg = new int[total];
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                int u = r * cols + c;
                int[] tmp = new int[8];
                int k = 0;
                for (int[] mv : moves) {
                    int nr = r + mv[0], nc = c + mv[1];
                    if (nr >= 0 && nr < rows && nc >= 0 && nc < cols) {
                        tmp[k++] = nr * cols + nc;
                    }
                }
                adj[u] = Arrays.copyOf(tmp, k);
                deg[u] = k;
                if (k == 0) return false;
            }
        }
        int start = startRow * cols + startCol;
        boolean[] visited = new boolean[total];
        visited[start] = true;
        for (int w : adj[start]) deg[w]--;
        if (total >= 3) {
            for (int u = 0; u < total; u++) {
                if (!visited[u] && deg[u] == 0) return false;
            }
        }
        return dfs(start, 1, total, adj, deg, visited);""",
        "java_extra": """    private boolean dfs(int u, int count, int total, int[][] adj, int[] deg, boolean[] visited) {
        if (count == total) return true;
        int[] cands = new int[adj[u].length];
        int k = 0;
        for (int v : adj[u]) {
            if (!visited[v]) cands[k++] = v;
        }
        // Insertion sort by deg[v] (Warnsdorff heuristic)
        for (int i = 1; i < k; i++) {
            int cur = cands[i], key = deg[cur], j = i - 1;
            while (j >= 0 && deg[cands[j]] > key) {
                cands[j + 1] = cands[j];
                j--;
            }
            cands[j + 1] = cur;
        }
        for (int i = 0; i < k; i++) {
            int v = cands[i];
            visited[v] = true;
            boolean dead = false;
            for (int w : adj[v]) {
                if (!visited[w]) {
                    deg[w]--;
                    if (deg[w] == 0) dead = true;
                }
            }
            if (count + 1 == total) return true;
            if (!(dead && count + 1 <= total - 2)) {
                if (dfs(v, count + 1, total, adj, deg, visited)) return true;
            }
            for (int w : adj[v]) {
                if (!visited[w]) deg[w]++;
            }
            visited[v] = false;
        }
        return false;
    }""",
        "brute": """        total = rows * cols
        if total == 1:
            return True
        if total % 2 == 1 and (startRow + startCol) % 2 == 1:
            return False
        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        adj_mask = [0] * total
        adj_list = [[] for _ in range(total)]
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        v = nr * cols + nc
                        adj_mask[u] |= 1 << v
                        adj_list[u].append(v)
        if any(m == 0 for m in adj_mask):
            return False
        start = startRow * cols + startCol
        if total <= 16:
            # Independent exact Held-Karp bitmask DP (reachable end-vertex bitmask per visited set)
            full = (1 << total) - 1
            dp = [0] * (1 << total)
            dp[1 << start] = 1 << start
            for mask in range(1, full):
                ends = dp[mask]
                if not ends:
                    continue
                unvis = full ^ mask
                while ends:
                    lsb = ends & -ends
                    ends ^= lsb
                    u = lsb.bit_length() - 1
                    nxt = adj_mask[u] & unvis
                    while nxt:
                        vb = nxt & -nxt
                        nxt ^= vb
                        dp[mask | vb] |= vb
            return dp[full] != 0
        # For 17..25 cells, independent DFS with reverse tie-break + connectivity/dead-end verification
        vis = 1 << start
        full = (1 << total) - 1

        def go(u: int, mask: int) -> bool:
            if mask == full:
                return True
            unvis = full ^ mask
            cands = []
            for v in adj_list[u]:
                if unvis & (1 << v):
                    cands.append(((adj_mask[v] & unvis).bit_count(), -v, v))
            cands.sort()
            for _, _, v in cands:
                nm = mask | (1 << v)
                if nm == full:
                    return True
                nunvis = full ^ nm
                # Check if any unvisited neighbor of v becomes isolated with >=2 cells left
                if nunvis.bit_count() >= 2:
                    bad = False
                    for w in adj_list[v]:
                        if (nunvis & (1 << w)) and (adj_mask[w] & nunvis) == 0:
                            bad = True
                            break
                    if bad:
                        continue
                if go(v, nm):
                    return True
            return False

        return go(start, vis)""",
        "visible": [
            {"rows": 5, "cols": 5, "startRow": 0, "startCol": 0},
            {"rows": 5, "cols": 5, "startRow": 0, "startCol": 1},
            {"rows": 4, "cols": 4, "startRow": 0, "startCol": 0},
        ],
        "hidden": [
            {"rows": 1, "cols": 1, "startRow": 0, "startCol": 0},
            {"rows": 2, "cols": 5, "startRow": 0, "startCol": 0},
            {"rows": 3, "cols": 3, "startRow": 0, "startCol": 0},
            {"rows": 3, "cols": 4, "startRow": 0, "startCol": 0},
            {"rows": 3, "cols": 4, "startRow": 1, "startCol": 1},
            {"rows": 3, "cols": 5, "startRow": 0, "startCol": 0},
            {"rows": 4, "cols": 5, "startRow": 0, "startCol": 0},
            {"rows": 5, "cols": 5, "startRow": 2, "startCol": 2},
            {"rows": 5, "cols": 4, "startRow": 2, "startCol": 1},
        ],
    },
    # 91
    {
        "slug": "91-count-simple-knight-paths",
        "title": "Count Simple Knight Paths of Length K",
        "difficulty": "Easy",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "Given a `rows x cols` chessboard, a starting cell `(startRow, startCol)`, and a non-negative integer `k`, return the number of distinct simple knight paths consisting of exactly `k` standard chess knight moves starting at `(startRow, startCol)`. A path is simple if it visits `k + 1` distinct cells (no cell is visited more than once). If `k == 0`, return `1`.",
        "cons": [
            "1 <= rows <= 8",
            "1 <= cols <= 8",
            "0 <= startRow < rows",
            "0 <= startCol < cols",
            "0 <= k <= 5",
        ],
        "hints": [
            "Use DFS backtracking from `(startRow, startCol)` with remaining move count `k`, marking each visited square in a boolean matrix and unmarking on backtrack.",
            "When `rem == 0`, return `1` (this handles `k == 0` automatically as well).",
        ],
        "explanations": [
            "From corner (0, 0) on a 3x3 board, the knight can jump to (1, 2) or (2, 1), giving 2 paths of length 1.",
            "From (0, 0) on a 3x3 board, each of the 2 first moves has 1 onward unvisited knight move (since jumping back to (0, 0) is forbidden), giving 2 simple paths of length 2.",
            "With k = 0 moves, the single 1-cell path [(2, 2)] gives 1.",
        ],
        "time": "O(8^k)",
        "space": "O(rows * cols + k)",
        "method": "countKnightPaths",
        "params": [("rows", "int"), ("cols", "int"), ("startRow", "int"), ("startCol", "int"), ("k", "int")],
        "ret": "int",
        "py": """        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        visited = [[False] * cols for _ in range(rows)]
        visited[startRow][startCol] = True

        def dfs(r: int, c: int, rem: int) -> int:
            if rem == 0:
                return 1
            total = 0
            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                    visited[nr][nc] = True
                    total += dfs(nr, nc, rem - 1)
                    visited[nr][nc] = False
            return total

        return dfs(startRow, startCol, k)""",
        "java": """        boolean[][] visited = new boolean[rows][cols];
        visited[startRow][startCol] = true;
        return dfs(startRow, startCol, k, rows, cols, visited);""",
        "java_extra": """    private static final int[] DR = {-2, -2, -1, -1, 1, 1, 2, 2};
    private static final int[] DC = {-1, 1, -2, 2, -2, 2, -1, 1};

    private int dfs(int r, int c, int rem, int rows, int cols, boolean[][] visited) {
        if (rem == 0) return 1;
        int total = 0;
        for (int d = 0; d < 8; d++) {
            int nr = r + DR[d], nc = c + DC[d];
            if (nr >= 0 && nr < rows && nc >= 0 && nc < cols && !visited[nr][nc]) {
                visited[nr][nc] = true;
                total += dfs(nr, nc, rem - 1, rows, cols, visited);
                visited[nr][nc] = false;
            }
        }
        return total;
    }""",
        "brute": """        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        layer = [(startRow, startCol, 1 << (startRow * cols + startCol))]
        for _ in range(k):
            nxt = []
            for r, c, mask in layer:
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        bit = 1 << (nr * cols + nc)
                        if not (mask & bit):
                            nxt.append((nr, nc, mask | bit))
            layer = nxt
        return len(layer)""",
        "visible": [
            {"rows": 3, "cols": 3, "startRow": 0, "startCol": 0, "k": 1},
            {"rows": 3, "cols": 3, "startRow": 0, "startCol": 0, "k": 2},
            {"rows": 5, "cols": 5, "startRow": 2, "startCol": 2, "k": 0},
        ],
        "hidden": [
            {"rows": 1, "cols": 1, "startRow": 0, "startCol": 0, "k": 0},
            {"rows": 1, "cols": 1, "startRow": 0, "startCol": 0, "k": 1},
            {"rows": 3, "cols": 3, "startRow": 1, "startCol": 1, "k": 1},
            {"rows": 2, "cols": 3, "startRow": 0, "startCol": 0, "k": 3},
            {"rows": 4, "cols": 4, "startRow": 1, "startCol": 1, "k": 3},
            {"rows": 5, "cols": 5, "startRow": 0, "startCol": 0, "k": 4},
            {"rows": 6, "cols": 6, "startRow": 2, "startCol": 3, "k": 4},
            {"rows": 8, "cols": 8, "startRow": 0, "startCol": 0, "k": 5},
            {"rows": 8, "cols": 8, "startRow": 3, "startCol": 3, "k": 5},
        ],
    },
    # 92
    {
        "slug": "92-count-n-rooks-with-obstacles",
        "title": "Count N-Rooks With Obstacles",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs"],
        "desc": "Given an `n x n` binary matrix `board` where `0` denotes an empty square and `1` denotes a blocked obstacle, return the total number of distinct ways to place `n` identical rooks on empty squares such that no two rooks attack each other (no two rooks share the same row or the same column).",
        "cons": [
            "1 <= board.length <= 9",
            "board[i].length == board.length",
            "board[i][j] is 0 or 1.",
        ],
        "hints": [
            "Exactly one rook must be placed in each row `r = 0..n - 1`, and the set of occupied columns forms a bitmask `colMask`.",
            "Memoize the recursive count `dfs(row, colMask)` (or run bottom-up bitmask DP) to reduce the time complexity from `O(n!)` down to `O(n * 2^n)`.",
        ],
        "explanations": [
            "With (0, 0) blocked on a 2x2 board, the only valid placement puts rooks at (0, 1) and (1, 0).",
            "An empty 3x3 board has 3! = 6 ways to place 3 non-attacking rooks.",
            "Row 1 is completely blocked, so no valid placement of 2 rooks exists.",
        ],
        "time": "O(n * 2^n)",
        "space": "O(2^n)",
        "method": "countNRooks",
        "params": [("board", "int[][]")],
        "ret": "int",
        "py": """        n = len(board)
        avail = [0] * n
        for r in range(n):
            mask = 0
            for c in range(n):
                if board[r][c] == 0:
                    mask |= 1 << c
            if mask == 0:
                return 0
            avail[r] = mask

        dp = [0] * (1 << n)
        dp[0] = 1
        for mask in range(1 << n):
            ways = dp[mask]
            if ways == 0:
                continue
            r = mask.bit_count()
            if r == n:
                continue
            choices = avail[r] & ~mask
            while choices:
                bit = choices & -choices
                choices ^= bit
                dp[mask | bit] += ways
        return dp[(1 << n) - 1]""",
        "java": """        int n = board.length;
        int[] avail = new int[n];
        for (int r = 0; r < n; r++) {
            int mask = 0;
            for (int c = 0; c < n; c++) {
                if (board[r][c] == 0) mask |= (1 << c);
            }
            if (mask == 0) return 0;
            avail[r] = mask;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int mask = 0; mask < size - 1; mask++) {
            int ways = dp[mask];
            if (ways == 0) continue;
            int r = Integer.bitCount(mask);
            int choices = avail[r] & ~mask;
            while (choices != 0) {
                int bit = choices & -choices;
                choices ^= bit;
                dp[mask | bit] += ways;
            }
        }
        return dp[size - 1];""",
        "brute": """        n = len(board)
        avail = [0] * n
        for r in range(n):
            m = 0
            for c in range(n):
                if board[r][c] == 0:
                    m |= 1 << c
            avail[r] = m
        order = sorted(range(n), key=lambda r: avail[r].bit_count())

        def bt(idx: int, used: int) -> int:
            if idx == n:
                return 1
            choices = avail[order[idx]] & ~used
            total = 0
            while choices:
                bit = choices & -choices
                choices ^= bit
                total += bt(idx + 1, used | bit)
            return total

        return bt(0, 0)""",
        "visible": [
            {"board": [[1, 0], [0, 0]]},
            {"board": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"board": [[0, 0], [1, 1]]},
        ],
        "hidden": [
            {"board": [[0]]},
            {"board": [[1]]},
            # Derangements of 4 (diagonal blocked) -> 9
            {"board": [[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]},
            # Only main diagonal open -> 1
            {"board": [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]},
            # Column 2 completely blocked -> 0
            {"board": [[0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0], [0, 0, 1, 0]]},
            # Derangements of 6 -> 265
            {"board": [[1 if i == j else 0 for j in range(6)] for i in range(6)]},
            {"board": _rng_rooks_board(9201, 7, 0.35)},
            {"board": _rng_rooks_board(9202, 8, 0.3)},
            {"board": _rng_rooks_board(9203, 9, 0.25)},
        ],
    },
    # 93
    {
        "slug": "93-count-k-non-attacking-bishops",
        "title": "Count K Non-Attacking Bishops",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Goldman Sachs", "Bloomberg"],
        "desc": "Given two integers `n` and `k`, return the number of distinct ways to place `k` identical bishops on an `n x n` chessboard such that no two bishops attack each other (no two bishops lie on the same main diagonal `r + c` or anti-diagonal `r - c`). Two placements are distinct if their sets of occupied squares differ. If `k == 0`, return `1`.",
        "cons": [
            "1 <= n <= 7",
            "0 <= k <= 2 * n",
        ],
        "hints": [
            "Bishops on black squares `(r + c) % 2 == 0` and white squares `(r + c) % 2 == 1` never attack each other, so solve the two square colors independently and convolve the counts.",
            "Within one color, sort its diagonals (`r + c = const`) by ascending length `L_1 <= L_2 <= ...`. Because every anti-diagonal intersecting a shorter diagonal also intersects every longer diagonal of the same color, placing `j` bishops on the first `i` diagonals obeys `dp[i][j] = dp[i - 1][j] + dp[i - 1][j - 1] * (L_i - (j - 1))`.",
        ],
        "explanations": [
            "There are 4 ways to place 2 non-attacking bishops on a 2x2 board (one on a black square and one on a white square).",
            "On a 3x3 board, there are 26 ways to place 3 non-attacking bishops.",
            "There is always 1 way to place 0 bishops (the empty board).",
        ],
        "time": "O(n * k)",
        "space": "O(k)",
        "method": "countBishops",
        "params": [("n", "int"), ("k", "int")],
        "ret": "int",
        "py": """        if k == 0:
            return 1
        if k > 2 * n - 1:
            return 0

        even_lens = sorted(d + 1 if d < n else 2 * n - 1 - d for d in range(0, 2 * n - 1, 2))
        odd_lens = sorted(d + 1 if d < n else 2 * n - 1 - d for d in range(1, 2 * n - 1, 2))

        def solve_color(lens: list[int]) -> list[int]:
            dp = [0] * (k + 1)
            dp[0] = 1
            for L in lens:
                for j in range(min(k, L), 0, -1):
                    dp[j] += dp[j - 1] * (L - j + 1)
            return dp

        dp_e = solve_color(even_lens)
        dp_o = solve_color(odd_lens)
        return sum(dp_e[j] * dp_o[k - j] for j in range(k + 1))""",
        "java": """        if (k == 0) return 1;
        if (k > 2 * n - 1) return 0;
        List<Integer> evenLens = new ArrayList<>();
        List<Integer> oddLens = new ArrayList<>();
        for (int d = 0; d < 2 * n - 1; d++) {
            int len = d < n ? d + 1 : 2 * n - 1 - d;
            if ((d & 1) == 0) evenLens.add(len);
            else oddLens.add(len);
        }
        Collections.sort(evenLens);
        Collections.sort(oddLens);
        int[] dpE = solveColor(evenLens, k);
        int[] dpO = solveColor(oddLens, k);
        int ans = 0;
        for (int j = 0; j <= k; j++) {
            ans += dpE[j] * dpO[k - j];
        }
        return ans;""",
        "java_extra": """    private int[] solveColor(List<Integer> lens, int k) {
        int[] dp = new int[k + 1];
        dp[0] = 1;
        for (int L : lens) {
            for (int j = Math.min(k, L); j >= 1; j--) {
                dp[j] += dp[j - 1] * (L - j + 1);
            }
        }
        return dp;
    }""",
        "brute": """        if k == 0:
            return 1
        if k > 2 * n - 1:
            return 0

        def count_diags(parity: int, target: int) -> int:
            diags = []
            for d in range(parity, 2 * n - 1, 2):
                sq = []
                for r in range(n):
                    c = d - r
                    if 0 <= c < n:
                        sq.append(r - c + n)
                diags.append(sq)
            m = len(diags)

            def bt(idx: int, left: int, used_anti: int) -> int:
                if left == 0:
                    return 1
                if idx == m or m - idx < left:
                    return 0
                res = bt(idx + 1, left, used_anti)
                for a in diags[idx]:
                    bit = 1 << a
                    if not (used_anti & bit):
                        res += bt(idx + 1, left - 1, used_anti | bit)
                return res

            return bt(0, target, 0)

        ans = 0
        for j in range(k + 1):
            w1 = count_diags(0, j)
            if w1:
                ans += w1 * count_diags(1, k - j)
        return ans""",
        "visible": [
            {"n": 2, "k": 2},
            {"n": 3, "k": 3},
            {"n": 4, "k": 0},
        ],
        "hidden": [
            {"n": 1, "k": 0},
            {"n": 1, "k": 1},
            {"n": 1, "k": 2},
            {"n": 2, "k": 3},
            {"n": 3, "k": 4},
            {"n": 4, "k": 4},
            {"n": 5, "k": 5},
            {"n": 6, "k": 6},
            {"n": 7, "k": 7},
        ],
    },
    # 94
    {
        "slug": "94-count-valid-sudoku-completions",
        "title": "Count Sudoku Completions",
        "difficulty": "Hard",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple", "Uber"],
        "desc": "Given a `9 x 9` integer matrix `board` representing a partially filled Sudoku puzzle where `0` represents an empty cell and integers `1` through `9` represent fixed clues, return the total number of distinct valid `9 x 9` Sudoku solutions that complete `board`. In a valid Sudoku, every row, every column, and every `3 x 3` sub-box contains each digit `1..9` exactly once. The initial filled clues are guaranteed to have no row, column, or box conflicts.",
        "cons": [
            "board.length == 9",
            "board[i].length == 9",
            "0 <= board[i][j] <= 9",
            "Initial non-zero digits satisfy Sudoku row, column, and 3x3 box rules.",
            "There are at most 25 empty cells in board, and the total number of solutions fits in a 32-bit signed integer.",
        ],
        "hints": [
            "Represent the digits already used in each row, column, and `3 x 3` box as 9-bit bitmasks so legal candidates for `(r, c)` are computed in `O(1)` via `0x1FF & ~(row[r] | col[c] | box[b])`.",
            "Use the Minimum Remaining Values (MRV) heuristic: at each recursive step, select the empty cell with the fewest legal digits (pruning immediately if any empty cell has 0 candidates).",
        ],
        "explanations": [
            "The board is already a complete valid Sudoku (0 empty cells), so there is exactly 1 completion.",
            "The 4 empty cells form an interchangeable {1, 2} rectangle across rows 0 and 3, admitting exactly 2 valid completions.",
            "Although the initial clues have no direct conflict, cell (0, 2) must be 5 in row 0 while column 2 already contains 5, leaving 0 valid completions.",
        ],
        "time": "O(9^E) heavily pruned",
        "space": "O(E)",
        "method": "countSudokuSolutions",
        "params": [("board", "int[][]")],
        "ret": "int",
        "py": """        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empties: list[tuple[int, int, int]] = []

        for r in range(9):
            for c in range(9):
                v = board[r][c]
                b = (r // 3) * 3 + (c // 3)
                if v == 0:
                    empties.append((r, c, b))
                else:
                    bit = 1 << (v - 1)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[b] |= bit

        m = len(empties)
        FULL = 0x1FF

        def dfs(idx: int) -> int:
            if idx == m:
                return 1
            best_pos = -1
            best_cnt = 10
            best_cand = 0
            for i in range(idx, m):
                r, c, b = empties[i]
                cand = FULL & ~(rows[r] | cols[c] | boxes[b])
                cnt = cand.bit_count()
                if cnt == 0:
                    return 0
                if cnt < best_cnt:
                    best_cnt = cnt
                    best_pos = i
                    best_cand = cand
                    if cnt == 1:
                        break

            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            r, c, b = empties[idx]
            total = 0
            cand = best_cand
            while cand:
                bit = cand & -cand
                cand ^= bit
                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit
                total += dfs(idx + 1)
                rows[r] ^= bit
                cols[c] ^= bit
                boxes[b] ^= bit
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            return total

        return dfs(0)""",
        "java": """        int[] rows = new int[9], cols = new int[9], boxes = new int[9];
        int[][] empties = new int[81][3];
        int m = 0;
        for (int r = 0; r < 9; r++) {
            for (int c = 0; c < 9; c++) {
                int v = board[r][c];
                int b = (r / 3) * 3 + (c / 3);
                if (v == 0) {
                    empties[m][0] = r;
                    empties[m][1] = c;
                    empties[m][2] = b;
                    m++;
                } else {
                    int bit = 1 << (v - 1);
                    rows[r] |= bit;
                    cols[c] |= bit;
                    boxes[b] |= bit;
                }
            }
        }
        return dfs(0, m, empties, rows, cols, boxes);""",
        "java_extra": """    private int dfs(int idx, int m, int[][] empties, int[] rows, int[] cols, int[] boxes) {
        if (idx == m) return 1;
        int bestPos = -1, bestCnt = 10, bestCand = 0;
        for (int i = idx; i < m; i++) {
            int r = empties[i][0], c = empties[i][1], b = empties[i][2];
            int cand = 0x1FF & ~(rows[r] | cols[c] | boxes[b]);
            int cnt = Integer.bitCount(cand);
            if (cnt == 0) return 0;
            if (cnt < bestCnt) {
                bestCnt = cnt;
                bestPos = i;
                bestCand = cand;
                if (cnt == 1) break;
            }
        }
        int[] tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;

        int r = empties[idx][0], c = empties[idx][1], b = empties[idx][2];
        int total = 0, cand = bestCand;
        while (cand != 0) {
            int bit = cand & -cand;
            cand ^= bit;
            rows[r] |= bit;
            cols[c] |= bit;
            boxes[b] |= bit;
            total += dfs(idx + 1, m, empties, rows, cols, boxes);
            rows[r] ^= bit;
            cols[c] ^= bit;
            boxes[b] ^= bit;
        }
        tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;
        return total;
    }""",
        "brute": """        row_s = [set() for _ in range(9)]
        col_s = [set() for _ in range(9)]
        box_s = [set() for _ in range(9)]
        empties = []
        for r in range(9):
            for c in range(9):
                v = board[r][c]
                b = (r // 3) * 3 + (c // 3)
                if v == 0:
                    empties.append((r, c, b))
                else:
                    row_s[r].add(v)
                    col_s[c].add(v)
                    box_s[b].add(v)

        def bt(i: int) -> int:
            if i == len(empties):
                return 1
            r, c, b = empties[i]
            used = row_s[r] | col_s[c] | box_s[b]
            total = 0
            for d in range(1, 10):
                if d not in used:
                    row_s[r].add(d)
                    col_s[c].add(d)
                    box_s[b].add(d)
                    total += bt(i + 1)
                    row_s[r].remove(d)
                    col_s[c].remove(d)
                    box_s[b].remove(d)
            return total

        return bt(0)""",
        "visible": [
            {"board": _sudoku_base()},
            {"board": _sudoku_two_solutions()},
            {"board": _sudoku_unsolvable()},
        ],
        "hidden": [
            {"board": _sudoku_with_holes([(0, 0)])},
            {"board": _sudoku_with_holes([(0, 0), (4, 4), (8, 8)])},
            {"board": _sudoku_multi_rectangles(2)},
            {"board": _sudoku_multi_rectangles(3)},
            {"board": _sudoku_with_holes([(r, r) for r in range(9)])},
            {"board": _sudoku_rng_holes(9401, 12)},
            {"board": _sudoku_rng_holes(9402, 18)},
            {"board": _sudoku_rng_holes(9403, 22)},
            {"board": _sudoku_rng_holes(9404, 25)},
        ],
    },
    # 95
    {
        "slug": "95-longest-consecutive-increasing-grid-path",
        "title": "Longest Consecutive Increasing Grid Path",
        "difficulty": "Easy",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": "Given an `m x n` integer matrix `grid`, return the length (number of cells) of the longest 4-directional path in `grid` where every step moves to a horizontally or vertically adjacent cell whose value is strictly `prev + 1` (i.e., `grid[nr][nc] == grid[r][c] + 1`). You may start and end at any cell in the grid.",
        "cons": [
            "1 <= grid.length <= 50",
            "1 <= grid[i].length <= 50",
            "-10^6 <= grid[i][j] <= 10^6",
        ],
        "hints": [
            "Because each step strictly increases the cell value by `1`, valid paths can never revisit a cell or form a cycle.",
            "Use top-down memoized DFS where `dp[r][c] = 1 + max(dp[nr][nc])` over all 4-directional neighbors `(nr, nc)` with `grid[nr][nc] == grid[r][c] + 1`, running in `O(m * n)` time.",
        ],
        "explanations": [
            "The longest consecutive path is 6 -> 7 -> 8 -> 9 (length 4).",
            "No two adjacent cells differ by +1, so the longest path has length 1.",
            "The consecutive path -3 -> -2 -> -1 -> 0 has length 4.",
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "method": "longestConsecutivePath",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        memo = [[0] * n for _ in range(m)]

        def dfs(r: int, c: int) -> int:
            if memo[r][c]:
                return memo[r][c]
            target = grid[r][c] + 1
            best = 1
            if r > 0 and grid[r - 1][c] == target:
                best = max(best, 1 + dfs(r - 1, c))
            if r + 1 < m and grid[r + 1][c] == target:
                best = max(best, 1 + dfs(r + 1, c))
            if c > 0 and grid[r][c - 1] == target:
                best = max(best, 1 + dfs(r, c - 1))
            if c + 1 < n and grid[r][c + 1] == target:
                best = max(best, 1 + dfs(r, c + 1))
            memo[r][c] = best
            return best

        ans = 0
        for r in range(m):
            for c in range(n):
                v = dfs(r, c)
                if v > ans:
                    ans = v
        return ans""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] memo = new int[m][n];
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                ans = Math.max(ans, dfs(grid, r, c, m, n, memo));
            }
        }
        return ans;""",
        "java_extra": """    private int dfs(int[][] grid, int r, int c, int m, int n, int[][] memo) {
        if (memo[r][c] != 0) return memo[r][c];
        int target = grid[r][c] + 1;
        int best = 1;
        if (r > 0 && grid[r - 1][c] == target) best = Math.max(best, 1 + dfs(grid, r - 1, c, m, n, memo));
        if (r + 1 < m && grid[r + 1][c] == target) best = Math.max(best, 1 + dfs(grid, r + 1, c, m, n, memo));
        if (c > 0 && grid[r][c - 1] == target) best = Math.max(best, 1 + dfs(grid, r, c - 1, m, n, memo));
        if (c + 1 < n && grid[r][c + 1] == target) best = Math.max(best, 1 + dfs(grid, r, c + 1, m, n, memo));
        memo[r][c] = best;
        return best;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        cells = sorted(((grid[r][c], r, c) for r in range(m) for c in range(n)), reverse=True)
        dp = [[1] * n for _ in range(m)]
        ans = 1
        for val, r, c in cells:
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == val + 1:
                    if dp[nr][nc] + 1 > dp[r][c]:
                        dp[r][c] = dp[nr][nc] + 1
            if dp[r][c] > ans:
                ans = dp[r][c]
        return ans""",
        "visible": [
            {"grid": [[1, 2, 9], [5, 3, 8], [4, 6, 7]]},
            {"grid": [[2, 2], [2, 2]]},
            {"grid": [[-3, -2], [0, -1]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[10, 11, 12, 13, 14]]},
            {"grid": [[5], [4], [3], [2], [1]]},
            {"grid": [[1, 3, 5], [7, 9, 11], [13, 15, 17]]},
            {"grid": [[1, 2, 3], [6, 5, 4], [7, 8, 9]]},
            {"grid": [[-1000000, -999999], [999999, 1000000]]},
            {"grid": [[i + j for j in range(10)] for i in range(10)]},
            {"grid": _rng_consecutive_grid(9501, 20, 20, 0, 8)},
            {"grid": _rng_consecutive_grid(9502, 30, 30, -5, 5)},
        ],
    },
    # 96
    {
        "slug": "96-check-word-placed-in-crossword",
        "title": "Check if Word Can Be Placed In Crossword",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "leetcode": 2018,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "You are given an `m x n` character matrix `board` representing a crossword puzzle where `' '` is an empty cell, `'#'` is a blocked cell, and lowercase English letters `'a'..'z'` are already placed characters, along with a non-empty lowercase string `word`. Return `true` if `word` can be placed horizontally (left-to-right or right-to-left) or vertically (top-to-bottom or bottom-to-top) such that: (1) every cell along the placement is `' '` or already contains the matching letter of `word`, (2) the placement does not pass through any `'#'`, and (3) the cells immediately preceding the start and immediately following the end of the placement are either out of bounds or `'#'`. Otherwise return `false`.",
        "cons": [
            "1 <= board.length <= 200",
            "1 <= board[i].length <= 200",
            "1 <= m * n <= 4000",
            "board[i][j] is ' ', '#', or a lowercase English letter.",
            "1 <= word.length <= max(m, n)",
            "word consists only of lowercase English letters.",
        ],
        "hints": [
            "Every valid placement must occupy a maximal contiguous horizontal or vertical run of non-`'#'` cells whose length equals `word.length`.",
            "Scan each row and each column in `O(m * n)` total time, splitting on `'#'`; whenever a segment has length `word.length`, test whether it matches `word` forward or in reverse.",
        ],
        "explanations": [
            "\"abc\" can be placed vertically top-to-bottom in column 1, whose maximal slot [' ', ' ', 'c'] matches \"abc\".",
            "Every maximal horizontal slot has length 1 and every maximal vertical slot has length 3, so \"ac\" (length 2) cannot fit.",
            "\"ca\" can be placed horizontally right-to-left in row 2's maximal slot [' ', 'c'] of length 2.",
        ],
        "time": "O(m * n)",
        "space": "O(1)",
        "method": "placeWordInCrossword",
        "params": [("board", "char[][]"), ("word", "String")],
        "ret": "boolean",
        "py": """        m, n = len(board), len(board[0])
        L = len(word)

        def match_row(r: int, start: int) -> bool:
            fwd = True
            bwd = True
            for i in range(L):
                ch = board[r][start + i]
                if ch != " ":
                    if ch != word[i]:
                        fwd = False
                    if ch != word[L - 1 - i]:
                        bwd = False
                    if not fwd and not bwd:
                        return False
            return True

        def match_col(c: int, start: int) -> bool:
            fwd = True
            bwd = True
            for i in range(L):
                ch = board[start + i][c]
                if ch != " ":
                    if ch != word[i]:
                        fwd = False
                    if ch != word[L - 1 - i]:
                        bwd = False
                    if not fwd and not bwd:
                        return False
            return True

        for r in range(m):
            c = 0
            while c < n:
                if board[r][c] == "#":
                    c += 1
                    continue
                start = c
                while c < n and board[r][c] != "#":
                    c += 1
                if c - start == L and match_row(r, start):
                    return True

        for c in range(n):
            r = 0
            while r < m:
                if board[r][c] == "#":
                    r += 1
                    continue
                start = r
                while r < m and board[r][c] != "#":
                    r += 1
                if r - start == L and match_col(c, start):
                    return True

        return False""",
        "java": """        int m = board.length, n = board[0].length, L = word.length();
        for (int r = 0; r < m; r++) {
            int c = 0;
            while (c < n) {
                if (board[r][c] == '#') { c++; continue; }
                int start = c;
                while (c < n && board[r][c] != '#') c++;
                if (c - start == L && matchRow(board, r, start, word, L)) return true;
            }
        }
        for (int c = 0; c < n; c++) {
            int r = 0;
            while (r < m) {
                if (board[r][c] == '#') { r++; continue; }
                int start = r;
                while (r < m && board[r][c] != '#') r++;
                if (r - start == L && matchCol(board, c, start, word, L)) return true;
            }
        }
        return false;""",
        "java_extra": """    private boolean matchRow(char[][] board, int r, int start, String word, int L) {
        boolean fwd = true, bwd = true;
        for (int i = 0; i < L; i++) {
            char ch = board[r][start + i];
            if (ch != ' ') {
                if (ch != word.charAt(i)) fwd = false;
                if (ch != word.charAt(L - 1 - i)) bwd = false;
                if (!fwd && !bwd) return false;
            }
        }
        return true;
    }

    private boolean matchCol(char[][] board, int c, int start, String word, int L) {
        boolean fwd = true, bwd = true;
        for (int i = 0; i < L; i++) {
            char ch = board[start + i][c];
            if (ch != ' ') {
                if (ch != word.charAt(i)) fwd = false;
                if (ch != word.charAt(L - 1 - i)) bwd = false;
                if (!fwd && !bwd) return false;
            }
        }
        return true;
    }""",
        "brute": """        m, n = len(board), len(board[0])
        L = len(word)
        dirs = ((0, 1), (0, -1), (1, 0), (-1, 0))
        for r in range(m):
            for c in range(n):
                if board[r][c] == "#":
                    continue
                for dr, dc in dirs:
                    pr, pc = r - dr, c - dc
                    if 0 <= pr < m and 0 <= pc < n and board[pr][pc] != "#":
                        continue
                    er, ec = r + L * dr, c + L * dc
                    if 0 <= er < m and 0 <= ec < n and board[er][ec] != "#":
                        continue
                    ok = True
                    for i in range(L):
                        nr, nc = r + i * dr, c + i * dc
                        if not (0 <= nr < m and 0 <= nc < n):
                            ok = False
                            break
                        ch = board[nr][nc]
                        if ch == "#" or (ch != " " and ch != word[i]):
                            ok = False
                            break
                    if ok:
                        return True
        return False""",
        "visible": [
            {"board": [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "word": "abc"},
            {"board": [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], "word": "ac"},
            {"board": [["#", " ", "#"], ["#", " ", "#"], ["#", " ", "c"]], "word": "ca"},
        ],
        "hidden": [
            {"board": [[" "]], "word": "a"},
            {"board": [["#"]], "word": "a"},
            {"board": [["b"]], "word": "a"},
            {"board": [["a", " ", "c"]], "word": "cba"},
            {"board": [["a"], [" "], ["c"]], "word": "cba"},
            {"board": [[" ", " ", " "]], "word": "ab"},
            {"board": [["#", " ", " ", "#"], ["#", "a", " ", "#"], ["#", "b", " ", "#"], ["#", "#", "#", "#"]], "word": "ba"},
            {"board": _rng_crossword(9601, 25, 25, "backtrack", True), "word": "backtrack"},
            {"board": _rng_crossword(9602, 30, 30, "zzzzzzzz", False), "word": "zzzzzzzz"},
        ],
    },
    # 97
    {
        "slug": "97-grid-hamiltonian-path-exists",
        "title": "Grid Hamiltonian Path Existence",
        "difficulty": "Easy",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": "Given an `m x n` binary matrix `grid` where `0` denotes an empty square and `1` denotes a blocked obstacle, with `grid[0][0] == 0`, return `true` if there exists a simple 4-directional path starting at `(0, 0)` that visits every empty (`0`) cell in `grid` exactly once, and `false` otherwise.",
        "cons": [
            "1 <= grid.length <= 20",
            "1 <= grid[i].length <= 20",
            "1 <= m * n <= 20",
            "grid[i][j] is 0 or 1.",
            "grid[0][0] == 0",
        ],
        "hints": [
            "Check chessboard color parity first: starting at even cell `(0, 0)`, a Hamiltonian path of length `T` must visit `(T + 1) // 2` even-parity empty cells and `T // 2` odd-parity empty cells.",
            "Verify connectivity from `(0, 0)` via BFS, then run DFS backtracking with dead-end pruning (whenever at least 2 unvisited empty cells remain, any unvisited cell with 0 unvisited neighbors makes completion impossible).",
        ],
        "explanations": [
            "A 2x2 open grid is easily traversed from (0,0) -> (0,1) -> (1,1) -> (1,0).",
            "Blocking (0,1) and (1,0) traps (0,0) from reaching (1,1), so no Hamiltonian path exists.",
            "A 1x1 open grid already visits all 1 empty cells starting at (0,0), so return true.",
        ],
        "time": "O(3^(m*n)) pruned",
        "space": "O(m * n)",
        "method": "hasGridHamiltonianPath",
        "params": [("grid", "int[][]")],
        "ret": "boolean",
        "py": """        m, n = len(grid), len(grid[0])
        cells: list[tuple[int, int]] = []
        id_map = [[-1] * n for _ in range(m)]
        even_cnt = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    id_map[r][c] = len(cells)
                    cells.append((r, c))
                    if (r + c) % 2 == 0:
                        even_cnt += 1

        total = len(cells)
        if total == 1:
            return True
        if even_cnt != (total + 1) // 2:
            return False

        adj: list[list[int]] = [[] for _ in range(total)]
        for u, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and id_map[nr][nc] != -1:
                    adj[u].append(id_map[nr][nc])

        # Connectivity check from 0
        seen = [False] * total
        q = deque([0])
        seen[0] = True
        reached = 0
        while q:
            u = q.popleft()
            reached += 1
            for v in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    q.append(v)
        if reached != total:
            return False

        deg = [len(adj[u]) for u in range(total)]
        visited = [False] * total
        visited[0] = True
        for w in adj[0]:
            deg[w] -= 1
        if total >= 3 and any(not visited[u] and deg[u] == 0 for u in range(total)):
            return False

        def dfs(u: int, count: int) -> bool:
            if count == total:
                return True
            for v in adj[u]:
                if not visited[v]:
                    visited[v] = True
                    dead = False
                    for w in adj[v]:
                        if not visited[w]:
                            deg[w] -= 1
                            if deg[w] == 0:
                                dead = True
                    if count + 1 == total:
                        return True
                    if not (dead and count + 1 <= total - 2):
                        if dfs(v, count + 1):
                            return True
                    for w in adj[v]:
                        if not visited[w]:
                            deg[w] += 1
                    visited[v] = False
            return False

        return dfs(0, 1)""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] idMap = new int[m][n];
        for (int[] row : idMap) Arrays.fill(row, -1);
        int total = 0, evenCnt = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    idMap[r][c] = total++;
                    if (((r + c) & 1) == 0) evenCnt++;
                }
            }
        }
        if (total == 1) return true;
        if (evenCnt != (total + 1) / 2) return false;

        int[][] adj = new int[total][];
        int[] deg = new int[total];
        int[] dr = {1, -1, 0, 0}, dc = {0, 0, 1, -1};
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int u = idMap[r][c];
                if (u == -1) continue;
                int[] tmp = new int[4];
                int k = 0;
                for (int d = 0; d < 4; d++) {
                    int nr = r + dr[d], nc = c + dc[d];
                    if (nr >= 0 && nr < m && nc >= 0 && nc < n && idMap[nr][nc] != -1) {
                        tmp[k++] = idMap[nr][nc];
                    }
                }
                adj[u] = Arrays.copyOf(tmp, k);
                deg[u] = k;
            }
        }
        boolean[] seen = new boolean[total];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        seen[0] = true;
        q.add(0);
        int reached = 0;
        while (!q.isEmpty()) {
            int u = q.poll();
            reached++;
            for (int v : adj[u]) {
                if (!seen[v]) {
                    seen[v] = true;
                    q.add(v);
                }
            }
        }
        if (reached != total) return false;

        boolean[] visited = new boolean[total];
        visited[0] = true;
        for (int w : adj[0]) deg[w]--;
        if (total >= 3) {
            for (int u = 0; u < total; u++) {
                if (!visited[u] && deg[u] == 0) return false;
            }
        }
        return dfs(0, 1, total, adj, deg, visited);""",
        "java_extra": """    private boolean dfs(int u, int count, int total, int[][] adj, int[] deg, boolean[] visited) {
        if (count == total) return true;
        for (int v : adj[u]) {
            if (!visited[v]) {
                visited[v] = true;
                boolean dead = false;
                for (int w : adj[v]) {
                    if (!visited[w]) {
                        deg[w]--;
                        if (deg[w] == 0) dead = true;
                    }
                }
                if (count + 1 == total) return true;
                if (!(dead && count + 1 <= total - 2)) {
                    if (dfs(v, count + 1, total, adj, deg, visited)) return true;
                }
                for (int w : adj[v]) {
                    if (!visited[w]) deg[w]++;
                }
                visited[v] = false;
            }
        }
        return false;
    }""",
        "brute": """        m, n = len(grid), len(grid[0])
        cells = [(r, c) for r in range(m) for c in range(n) if grid[r][c] == 0]
        id_map = {pos: i for i, pos in enumerate(cells)}
        k = len(cells)
        if k == 1:
            return True
        adj_mask = [0] * k
        for i, (r, c) in enumerate(cells):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (nr, nc) in id_map:
                    adj_mask[i] |= 1 << id_map[(nr, nc)]
        full = (1 << k) - 1
        dp = [0] * (1 << k)
        dp[1] = 1
        for mask in range(1, full):
            ends = dp[mask]
            if not ends:
                continue
            unvis = full ^ mask
            while ends:
                lsb = ends & -ends
                ends ^= lsb
                u = lsb.bit_length() - 1
                nxt = adj_mask[u] & unvis
                while nxt:
                    vb = nxt & -nxt
                    nxt ^= vb
                    dp[mask | vb] |= vb
        return dp[full] != 0""",
        "visible": [
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[0, 1], [1, 0]]},
            {"grid": [[0]]},
        ],
        "hidden": [
            {"grid": [[0, 0, 0, 0, 0]]},
            {"grid": [[0], [0], [1], [0]]},
            # T-shape (impossible from (0,0))
            {"grid": [[0, 0, 0], [1, 0, 1], [1, 0, 1]]},
            # 3x3 open -> True
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
            # 3x3 with center blocked -> parity 5 even, 3 odd -> False!
            {"grid": [[0, 0, 0], [0, 1, 0], [0, 0, 0]]},
            # 3x4 with 1 obstacle leaving valid snake
            {"grid": [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]},
            # 4x4 with 2 obstacles -> True
            {"grid": [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]},
            # 4x4 with 2 obstacles breaking parity -> False
            {"grid": [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 0, 0]]},
            # 4x5 with 5 obstacles (15 empty cells)
            {"grid": [[0, 0, 0, 0, 0], [1, 1, 0, 1, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 0]]},
        ],
    },
    # 98
    {
        "slug": "98-count-domino-tilings-with-obstacles",
        "title": "Count Domino Tilings With Obstacles",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Goldman Sachs"],
        "desc": "Given an `m x n` binary matrix `grid` where `0` denotes an empty square and `1` denotes a blocked obstacle, return the number of distinct ways to completely tile all empty (`0`) squares with non-overlapping `1 x 2` (horizontal) and `2 x 1` (vertical) dominoes without placing any domino on a blocked (`1`) square. If there are no empty squares, return `1`.",
        "cons": [
            "1 <= grid.length <= 24",
            "1 <= grid[i].length <= 24",
            "1 <= m * n <= 24",
            "grid[i][j] is 0 or 1.",
        ],
        "hints": [
            "Transpose the grid if needed so the width `W = min(m, n)` is at most `4` (since `m * n <= 24`), keeping the broken-profile bitmask state space to at most `2^4 = 16` states.",
            "Process cells in row-major order maintaining a `W`-bit frontier bitmask indicating which cells on the boundary are already covered by vertical dominoes extending from the previous row.",
        ],
        "explanations": [
            "A 2x2 open board can be tiled in 2 ways: two horizontal dominoes or two vertical dominoes.",
            "A 2x3 open board can be tiled in 3 distinct ways.",
            "With 3 empty squares (odd count), no domino tiling is possible, so return 0.",
        ],
        "time": "O(m * n * 2^(min(m, n)))",
        "space": "O(2^(min(m, n)))",
        "method": "countDominoTilings",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(grid), len(grid[0])
        if m < n:
            g = [[grid[r][c] for r in range(m)] for c in range(n)]
            m, n = n, m
        else:
            g = grid

        size = 1 << n
        dp = [0] * size
        dp[0] = 1
        for r in range(m):
            for c in range(n):
                ndp = [0] * size
                bit_c = 1 << c
                bit_next = 1 << (c + 1)
                blocked = g[r][c] == 1
                can_horiz = (c + 1 < n) and (g[r][c + 1] == 0)
                can_vert = (r + 1 < m) and (g[r + 1][c] == 0)
                for mask in range(size):
                    ways = dp[mask]
                    if ways == 0:
                        continue
                    if blocked:
                        if (mask & bit_c) == 0:
                            ndp[mask] += ways
                    elif mask & bit_c:
                        ndp[mask ^ bit_c] += ways
                    else:
                        if can_horiz and (mask & bit_next) == 0:
                            ndp[mask | bit_next] += ways
                        if can_vert:
                            ndp[mask | bit_c] += ways
                dp = ndp
        return dp[0]""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] g;
        if (m < n) {
            g = new int[n][m];
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) g[c][r] = grid[r][c];
            }
            int tmp = m; m = n; n = tmp;
        } else {
            g = grid;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int[] ndp = new int[size];
                int bitC = 1 << c;
                int bitNext = 1 << (c + 1);
                boolean blocked = g[r][c] == 1;
                boolean canHoriz = (c + 1 < n) && (g[r][c + 1] == 0);
                boolean canVert = (r + 1 < m) && (g[r + 1][c] == 0);
                for (int mask = 0; mask < size; mask++) {
                    int ways = dp[mask];
                    if (ways == 0) continue;
                    if (blocked) {
                        if ((mask & bitC) == 0) ndp[mask] += ways;
                    } else if ((mask & bitC) != 0) {
                        ndp[mask ^ bitC] += ways;
                    } else {
                        if (canHoriz && (mask & bitNext) == 0) ndp[mask | bitNext] += ways;
                        if (canVert) ndp[mask | bitC] += ways;
                    }
                }
                dp = ndp;
            }
        }
        return dp[0];""",
        "brute": """        m, n = len(grid), len(grid[0])
        board = [row[:] for row in grid]

        def bt(pos: int) -> int:
            while pos < m * n and board[pos // n][pos % n] == 1:
                pos += 1
            if pos == m * n:
                return 1
            r, c = divmod(pos, n)
            total = 0
            if c + 1 < n and board[r][c + 1] == 0:
                board[r][c] = board[r][c + 1] = 1
                total += bt(pos + 2)
                board[r][c] = board[r][c + 1] = 0
            if r + 1 < m and board[r + 1][c] == 0:
                board[r][c] = board[r + 1][c] = 1
                total += bt(pos + 1)
                board[r][c] = board[r + 1][c] = 0
            return total

        return bt(0)""",
        "visible": [
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[0, 0, 0], [0, 0, 0]]},
            {"grid": [[0, 0], [0, 1]]},
        ],
        "hidden": [
            {"grid": [[1]]},
            {"grid": [[0]]},
            {"grid": [[0, 0, 0, 0, 0, 0]]},
            # 4x4 with opposite corners removed (classic mutilated chessboard -> 0!)
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]},
            # 3x4 open -> 11
            {"grid": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]},
            # 4x4 open -> 36
            {"grid": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]},
            # 4x5 with 2 obstacles
            {"grid": [[0, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 0]]},
            # 3x8 open -> 153
            {"grid": [[0] * 8 for _ in range(3)]},
            # 4x6 open -> 281
            {"grid": [[0] * 6 for _ in range(4)]},
        ],
    },
    # 99
    {
        "slug": "99-minimum-moves-to-spread-stones-over-grid",
        "title": "Minimum Moves to Spread Stones Over Grid",
        "difficulty": "Medium",
        "subtopic": "Board Puzzles",
        "leetcode": 2850,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": "You are given a `3 x 3` integer matrix `grid` representing the number of stones in each cell, where the sum of all 9 cells is exactly `9`. In a single move, you can move one stone from its current cell to any of its 4 horizontally or vertically adjacent cells. Return the minimum number of moves required so that every cell contains exactly `1` stone.",
        "cons": [
            "grid.length == 3",
            "grid[i].length == 3",
            "0 <= grid[i][j] <= 9",
            "The sum of all elements in grid equals 9.",
        ],
        "hints": [
            "Collect all cells with `0` stones (`zeros`) and all cells with `grid[r][c] > 1` (`extras` with surplus `grid[r][c] - 1`).",
            "Backtrack over `zeros`, assigning each zero cell a surplus stone from some `extras` entry at cost `|r1 - r2| + |c1 - c2|`, pruning any partial assignment whose cost already meets or exceeds the best answer found so far.",
        ],
        "explanations": [
            "Move the extra stone from (2,1) to the empty cell (0,2) in |2 - 0| + |1 - 2| = 3 adjacent moves.",
            "Send 2 extra stones from (0,1) to (0,2) and (1,1) (2 moves) and 2 extra stones from (2,2) to (1,2) and (2,1) (2 moves) for 4 moves total.",
            "Every cell already contains exactly 1 stone, requiring 0 moves.",
        ],
        "time": "O(k!)",
        "space": "O(k)",
        "method": "minimumMoves",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        zeros: list[tuple[int, int]] = []
        extras: list[list[int]] = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    extras.append([r, c, grid[r][c] - 1])

        k = len(zeros)
        m = len(extras)
        best = 10**9

        def dfs(idx: int, cost: int) -> None:
            nonlocal best
            if cost >= best:
                return
            if idx == k:
                best = cost
                return
            zr, zc = zeros[idx]
            for j in range(m):
                if extras[j][2] > 0:
                    extras[j][2] -= 1
                    dfs(idx + 1, cost + abs(zr - extras[j][0]) + abs(zc - extras[j][1]))
                    extras[j][2] += 1

        dfs(0, 0)
        return best""",
        "java": """        List<int[]> zeros = new ArrayList<>();
        List<int[]> extras = new ArrayList<>();
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                if (grid[r][c] == 0) zeros.add(new int[]{r, c});
                else if (grid[r][c] > 1) extras.add(new int[]{r, c, grid[r][c] - 1});
            }
        }
        int[][] zArr = zeros.toArray(new int[0][]);
        int[][] eArr = extras.toArray(new int[0][]);
        int[] best = {Integer.MAX_VALUE};
        dfs(0, 0, zArr, eArr, best);
        return best[0];""",
        "java_extra": """    private void dfs(int idx, int cost, int[][] zeros, int[][] extras, int[] best) {
        if (cost >= best[0]) return;
        if (idx == zeros.length) {
            best[0] = cost;
            return;
        }
        int zr = zeros[idx][0], zc = zeros[idx][1];
        for (int[] ex : extras) {
            if (ex[2] > 0) {
                ex[2]--;
                dfs(idx + 1, cost + Math.abs(zr - ex[0]) + Math.abs(zc - ex[1]), zeros, extras, best);
                ex[2]++;
            }
        }
    }""",
        "brute": """        zeros = []
        sources = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    sources.extend([(r, c)] * (grid[r][c] - 1))
        k = len(zeros)
        INF = 10**9
        dp = [INF] * (1 << k)
        dp[0] = 0
        for mask in range(1 << k):
            if dp[mask] == INF:
                continue
            i = mask.bit_count()
            if i == k:
                continue
            zr, zc = zeros[i]
            for j in range(k):
                if not (mask & (1 << j)):
                    sr, sc = sources[j]
                    cand = dp[mask] + abs(zr - sr) + abs(zc - sc)
                    if cand < dp[mask | (1 << j)]:
                        dp[mask | (1 << j)] = cand
        return dp[(1 << k) - 1]""",
        "visible": [
            {"grid": [[1, 1, 0], [1, 1, 1], [1, 2, 1]]},
            {"grid": [[1, 3, 0], [1, 0, 0], [1, 0, 3]]},
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
        ],
        "hidden": [
            {"grid": [[9, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[0, 0, 0], [0, 9, 0], [0, 0, 0]]},
            {"grid": [[0, 0, 9], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[3, 0, 0], [0, 3, 0], [0, 0, 3]]},
            {"grid": [[2, 0, 2], [0, 1, 0], [2, 0, 2]]},
            {"grid": [[4, 0, 0], [0, 0, 0], [0, 0, 5]]},
            {"grid": [[0, 2, 3], [2, 0, 1], [0, 1, 0]]},
            {"grid": [[3, 2, 0], [0, 1, 0], [0, 3, 0]]},
            {"grid": [[0, 0, 2], [3, 0, 0], [0, 4, 0]]},
        ],
    },
    # 100
    {
        "slug": "100-count-latin-square-completions",
        "title": "Count Latin Square Completions",
        "difficulty": "Hard",
        "subtopic": "Board Puzzles",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Goldman Sachs"],
        "desc": "A Latin square of order `n` is an `n x n` grid filled with integers `1` through `n` such that every row and every column contains each integer from `1` to `n` exactly once. Given an `n x n` integer matrix `grid` where `0` denotes an empty cell and `1..n` denote fixed clues, return the total number of distinct valid Latin squares that complete `grid`. If the initial fixed clues already violate the Latin square condition, return `0`.",
        "cons": [
            "1 <= grid.length <= 5",
            "grid[i].length == grid.length",
            "0 <= grid[i][j] <= grid.length",
        ],
        "hints": [
            "First validate that no non-zero digit appears twice in any row or column, while recording bitmasks `rowMask[r]` and `colMask[c]` of used digits.",
            "Run bitmask backtracking with the Minimum Remaining Values (MRV) heuristic, always filling the empty cell with the fewest available digits `fullMask & ~(rowMask[r] | colMask[c])` first.",
        ],
        "explanations": [
            "Fixing (0,0) = 1 on a 2x2 grid uniquely forces [[1, 2], [2, 1]] (1 completion).",
            "An empty 3x3 grid has 12 distinct Latin squares of order 3.",
            "Row 0 contains two 1s, violating the Latin square rule, so return 0.",
        ],
        "time": "O(n!^n) heavily pruned",
        "space": "O(n^2)",
        "method": "countLatinSquares",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        n = len(grid)
        full = (1 << n) - 1
        row_m = [0] * n
        col_m = [0] * n
        empties: list[tuple[int, int]] = []

        for r in range(n):
            for c in range(n):
                v = grid[r][c]
                if v == 0:
                    empties.append((r, c))
                else:
                    bit = 1 << (v - 1)
                    if (row_m[r] & bit) or (col_m[c] & bit):
                        return 0
                    row_m[r] |= bit
                    col_m[c] |= bit

        m = len(empties)

        def dfs(idx: int) -> int:
            if idx == m:
                return 1
            best_pos = -1
            best_cnt = n + 1
            best_cand = 0
            for i in range(idx, m):
                r, c = empties[i]
                cand = full & ~(row_m[r] | col_m[c])
                cnt = cand.bit_count()
                if cnt == 0:
                    return 0
                if cnt < best_cnt:
                    best_cnt = cnt
                    best_pos = i
                    best_cand = cand
                    if cnt == 1:
                        break
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            r, c = empties[idx]
            total = 0
            cand = best_cand
            while cand:
                bit = cand & -cand
                cand ^= bit
                row_m[r] |= bit
                col_m[c] |= bit
                total += dfs(idx + 1)
                row_m[r] ^= bit
                col_m[c] ^= bit
            empties[idx], empties[best_pos] = empties[best_pos], empties[idx]
            return total

        return dfs(0)""",
        "java": """        int n = grid.length;
        int full = (1 << n) - 1;
        int[] rowM = new int[n], colM = new int[n];
        int[][] empties = new int[n * n][2];
        int m = 0;
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                int v = grid[r][c];
                if (v == 0) {
                    empties[m][0] = r;
                    empties[m][1] = c;
                    m++;
                } else {
                    int bit = 1 << (v - 1);
                    if ((rowM[r] & bit) != 0 || (colM[c] & bit) != 0) return 0;
                    rowM[r] |= bit;
                    colM[c] |= bit;
                }
            }
        }
        return dfs(0, m, n, full, empties, rowM, colM);""",
        "java_extra": """    private int dfs(int idx, int m, int n, int full, int[][] empties, int[] rowM, int[] colM) {
        if (idx == m) return 1;
        int bestPos = -1, bestCnt = n + 1, bestCand = 0;
        for (int i = idx; i < m; i++) {
            int r = empties[i][0], c = empties[i][1];
            int cand = full & ~(rowM[r] | colM[c]);
            int cnt = Integer.bitCount(cand);
            if (cnt == 0) return 0;
            if (cnt < bestCnt) {
                bestCnt = cnt;
                bestPos = i;
                bestCand = cand;
                if (cnt == 1) break;
            }
        }
        int[] tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;

        int r = empties[idx][0], c = empties[idx][1];
        int total = 0, cand = bestCand;
        while (cand != 0) {
            int bit = cand & -cand;
            cand ^= bit;
            rowM[r] |= bit;
            colM[c] |= bit;
            total += dfs(idx + 1, m, n, full, empties, rowM, colM);
            rowM[r] ^= bit;
            colM[c] ^= bit;
        }
        tmp = empties[idx];
        empties[idx] = empties[bestPos];
        empties[bestPos] = tmp;
        return total;
    }""",
        "brute": """        n = len(grid)
        rows = [set() for _ in range(n)]
        cols = [set() for _ in range(n)]
        empties = []
        for r in range(n):
            for c in range(n):
                v = grid[r][c]
                if v == 0:
                    empties.append((r, c))
                else:
                    if v in rows[r] or v in cols[c]:
                        return 0
                    rows[r].add(v)
                    cols[c].add(v)

        def bt(i: int) -> int:
            if i == len(empties):
                return 1
            r, c = empties[i]
            total = 0
            for d in range(1, n + 1):
                if d not in rows[r] and d not in cols[c]:
                    rows[r].add(d)
                    cols[c].add(d)
                    total += bt(i + 1)
                    rows[r].remove(d)
                    cols[c].remove(d)
            return total

        return bt(0)""",
        "visible": [
            {"grid": [[1, 0], [0, 0]]},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[1, 1], [0, 0]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[1, 2, 3], [2, 3, 1], [3, 1, 2]]},
            # Valid initial clues, unsolvable 3x3 (row 0 has 1,2 -> (0,2)=3, col 2 has 3 -> impossible)
            {"grid": [[1, 2, 0], [0, 0, 3], [0, 0, 0]]},
            # Empty 4x4 -> 576
            {"grid": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]},
            # 4x4 with first row fixed -> 24
            {"grid": [[1, 2, 3, 4], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]},
            # 5x5 with first row fixed -> 1344
            {"grid": [[1, 2, 3, 4, 5], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]},
            # 5x5 with sparse diagonal clues
            {"grid": [[1, 0, 0, 0, 0], [0, 2, 0, 0, 0], [0, 0, 3, 0, 0], [0, 0, 0, 4, 0], [0, 0, 0, 0, 5]]},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(73, 101))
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
        assert 2 <= len(p["visible"]) <= 3, f"Expected 2-3 visible tests: {p['slug']}"
        assert 8 <= len(p["hidden"]) <= 12, f"Expected 8-12 hidden tests: {p['slug']}"
        assert len(p["explanations"]) == len(p["visible"]), f"Explanation count mismatch: {p['slug']}"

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
        meta: dict = {
            "title": p["title"],
            "difficulty": p["difficulty"],
            "subtopic": p["subtopic"],
            "companies": p["companies"],
        }
        if "leetcode" in p:
            meta["leetcode"] = p["leetcode"]
        meta.update(
            {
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
        )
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

    print(f"Generated {len(TASKS)} recursion-backtracking problems (73-100) cleanly.")


if __name__ == "__main__":
    main()
