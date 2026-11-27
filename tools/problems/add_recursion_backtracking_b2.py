#!/usr/bin/env python3
"""Generate recursion-backtracking problems 45-72 (Batch 2) for AlgoPlay."""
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


def _rng_str(seed: int, n: int, alphabet: str) -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


def _rng_distinct(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return r.sample(range(lo, hi + 1), n)


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_binary_matrix(seed: int, n: int, prob_one: float) -> list[list[int]]:
    r = random.Random(seed)
    mat = [[1 if r.random() < prob_one else 0 for _ in range(n)] for _ in range(n)]
    # Guarantee at least one valid permutation by planting a random permutation
    perm = list(range(n))
    r.shuffle(perm)
    for i, c in enumerate(perm):
        mat[i][c] = 1
    return mat


def _rng_points(seed: int, n: int, hi: int = 999) -> list[list[int]]:
    r = random.Random(seed)
    pts: set[tuple[int, int]] = set()
    res: list[list[int]] = []
    while len(res) < n:
        p = (r.randint(0, hi), r.randint(0, hi))
        if p not in pts:
            pts.add(p)
            res.append([p[0], p[1]])
    return res


TASKS = [
    # 45
    {
        "slug": "45-distinct-string-permutations",
        "title": "All Distinct Permutations of a String",
        "difficulty": "Easy",
        "subtopic": "Permutations",
        "companies": ["Amazon", "Microsoft", "Google", "Meta", "Adobe"],
        "desc": (
            "Given a string `s` consisting of lowercase English letters (which may contain duplicate characters), "
            "return a list of all distinct permutations of `s` sorted in strictly ascending lexicographical order."
        ),
        "cons": [
            "1 <= s.length <= 6",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "Sort the characters of `s` first so backtracking naturally visits permutations in lexicographical order.",
            "Track which indices are currently used, and skip placing `chars[i]` if `chars[i] == chars[i - 1]` and index `i - 1` is not currently used.",
        ],
        "explanations": [
            "The three unique rearrangements of 'aab' in lexicographical order are 'aab', 'aba', and 'baa'.",
            "All 3! = 6 permutations of 'abc' are distinct and returned in sorted order.",
            "Because all characters are identical, 'aa' has only one distinct permutation: ['aa'].",
        ],
        "time": "O(n * n!)",
        "space": "O(n)",
        "compare": "exact",
        "method": "distinctPermutations",
        "params": [("s", "String")],
        "ret": "List<String>",
        "py": """        chars = sorted(s)
        n = len(chars)
        used = [False] * n
        path: List[str] = []
        res: List[str] = []

        def dfs() -> None:
            if len(path) == n:
                res.append("".join(path))
                return
            for i in range(n):
                if used[i]:
                    continue
                if i > 0 and chars[i] == chars[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(chars[i])
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res""",
        "java": """        char[] chars = s.toCharArray();
        Arrays.sort(chars);
        boolean[] used = new boolean[chars.length];
        StringBuilder path = new StringBuilder(chars.length);
        List<String> res = new ArrayList<>();
        dfs(chars, used, path, res);
        return res;""",
        "java_helpers": """    private void dfs(char[] chars, boolean[] used, StringBuilder path, List<String> res) {
        if (path.length() == chars.length) {
            res.add(path.toString());
            return;
        }
        for (int i = 0; i < chars.length; i++) {
            if (used[i]) {
                continue;
            }
            if (i > 0 && chars[i] == chars[i - 1] && !used[i - 1]) {
                continue;
            }
            used[i] = true;
            path.append(chars[i]);
            dfs(chars, used, path, res);
            path.deleteCharAt(path.length() - 1);
            used[i] = false;
        }
    }""",
        "brute": """        return sorted(set("".join(p) for p in itertools.permutations(s)))""",
        "visible": [
            {"s": "aab"},
            {"s": "abc"},
            {"s": "aa"},
        ],
        "hidden": [
            {"s": "z"},
            {"s": "ba"},
            {"s": "aaaa"},
            {"s": "dcba"},
            {"s": "abbc"},
            {"s": "aabbcc"},
            {"s": "zzzaa"},
            {"s": _rng_str(4501, 6, "abcd")},
            {"s": _rng_str(4502, 6, "abcdefgh")},
        ],
    },
    # 46
    {
        "slug": "46-count-permutations-bounded-adjacent-diff",
        "title": "Count Permutations With Bounded Adjacent Difference",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg", "Uber"],
        "desc": (
            "Given an integer array `nums` of distinct integers and a non-negative integer `k`, return the "
            "number of permutations `p` of `nums` such that `|p[i] - p[i - 1]| <= k` for every index "
            "`1 <= i < nums.length`. A single-element array has `1` valid permutation."
        ),
        "cons": [
            "1 <= nums.length <= 10",
            "-10^4 <= nums[i] <= 10^4",
            "All elements of nums are distinct.",
            "0 <= k <= 2 * 10^4",
        ],
        "hints": [
            "Precompute which pairs of indices `(i, j)` satisfy `|nums[i] - nums[j]| <= k` to avoid rechecking differences during search.",
            "Use bitmask DP (or memoized backtracking) over `(usedMask, lastIndex)` so each subset-endpoint state is computed only once in `O(n^2 * 2^n)` time.",
        ],
        "explanations": [
            "With k = 1, only [1, 2, 3] and [3, 2, 1] have all adjacent differences <= 1, giving 2.",
            "With k = 2, all 3! = 6 permutations of [1, 2, 3] satisfy |p[i] - p[i-1]| <= 2.",
            "Elements 1 and 10 differ by 9 > 2, so no valid permutation exists; return 0.",
        ],
        "time": "O(n^2 * 2^n)",
        "space": "O(n * 2^n)",
        "compare": "exact",
        "method": "countBoundedPermutations",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        if n <= 1:
            return 1
        adj = [
            [j for j in range(n) if j != i and abs(nums[i] - nums[j]) <= k]
            for i in range(n)
        ]
        full = (1 << n) - 1
        dp = [[0] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = 1
        for mask in range(1, full):
            row = dp[mask]
            for last in range(n):
                ways = row[last]
                if ways == 0:
                    continue
                for nxt in adj[last]:
                    if not (mask & (1 << nxt)):
                        dp[mask | (1 << nxt)][nxt] += ways
        return sum(dp[full])""",
        "java": """        int n = nums.length;
        if (n <= 1) {
            return 1;
        }
        int[][] adj = new int[n][];
        for (int i = 0; i < n; i++) {
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && Math.abs(nums[i] - nums[j]) <= k) {
                    cnt++;
                }
            }
            adj[i] = new int[cnt];
            int p = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && Math.abs(nums[i] - nums[j]) <= k) {
                    adj[i][p++] = j;
                }
            }
        }
        int full = (1 << n) - 1;
        int[][] dp = new int[1 << n][n];
        for (int i = 0; i < n; i++) {
            dp[1 << i][i] = 1;
        }
        for (int mask = 1; mask < full; mask++) {
            for (int last = 0; last < n; last++) {
                int ways = dp[mask][last];
                if (ways == 0) {
                    continue;
                }
                for (int nxt : adj[last]) {
                    if ((mask & (1 << nxt)) == 0) {
                        dp[mask | (1 << nxt)][nxt] += ways;
                    }
                }
            }
        }
        int ans = 0;
        for (int i = 0; i < n; i++) {
            ans += dp[full][i];
        }
        return ans;""",
        "brute": """        n = len(nums)
        if n <= 1:
            return 1
        adj = [
            [j for j in range(n) if j != i and abs(nums[i] - nums[j]) <= k]
            for i in range(n)
        ]
        used = [False] * n

        def dfs(last: int, count: int) -> int:
            if count == n:
                return 1
            total = 0
            for nxt in adj[last]:
                if not used[nxt]:
                    used[nxt] = True
                    total += dfs(nxt, count + 1)
                    used[nxt] = False
            return total

        ans = 0
        for i in range(n):
            used[i] = True
            ans += dfs(i, 1)
            used[i] = False
        return ans""",
        "visible": [
            {"nums": [1, 2, 3], "k": 1},
            {"nums": [1, 2, 3], "k": 2},
            {"nums": [1, 10, 2], "k": 2},
        ],
        "hidden": [
            {"nums": [42], "k": 0},
            {"nums": [-5, 5], "k": 9},
            {"nums": [-5, 5], "k": 10},
            {"nums": [1, 2, 3, 4], "k": 0},
            {"nums": [1, 2, 3, 4, 5, 6, 7], "k": 10},
            {"nums": [-10, -8, -6, -4, -2, 0], "k": 3},
            {"nums": [10, 20, 15, 25, 30, 5, 35, 40], "k": 10},
            {"nums": _rng_distinct(4601, 9, -20, 20), "k": 8},
            {"nums": _rng_distinct(4602, 10, 0, 40), "k": 9},
        ],
    },
    # 47
    {
        "slug": "47-largest-number-in-k-swaps",
        "title": "Largest Number in K Swaps",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "companies": ["Amazon", "Google", "Microsoft", "Goldman Sachs", "Oracle"],
        "desc": (
            "Given a string `s` of decimal digits (`'0'`-`'9'`) and a non-negative integer `k`, return the "
            "lexicographically largest string that can be obtained by performing at most `k` swaps of any two "
            "character positions in `s`. Leading zeros are treated as ordinary digit characters and preserved."
        ),
        "cons": [
            "1 <= s.length <= 12",
            "s consists only of digits '0'-'9'.",
            "0 <= k <= 6",
        ],
        "hints": [
            "Process positions `idx` from left to right; if `s[idx]` is already the maximum digit in `s[idx..]`, advance without spending a swap.",
            "When a strictly larger maximum digit `maxDigit` exists in `s[idx + 1..]`, try swapping `s[idx]` with EVERY occurrence of `maxDigit` in `s[idx + 1..]` because tie-breaking among duplicate max digits matters for subsequent swaps.",
        ],
        "explanations": [
            "Reversing '1234567' into '7654321' takes 3 swaps (1<->7, 2<->6, 3<->5), which is within k = 4.",
            "With k = 2 on '4577', swapping index 0 ('4') with index 3 ('7') gives '7574', then swapping index 1 ('5') with index 2 ('7') yields '7754' (better than '7745').",
            "With k = 0 swaps allowed, the string '901' remains unchanged.",
        ],
        "time": "O(n^k)",
        "space": "O(n)",
        "compare": "exact",
        "method": "largestNumberInKSwaps",
        "params": [("s", "String"), ("k", "int")],
        "ret": "String",
        "py": """        arr = list(s)
        n = len(arr)
        best = [s]

        def dfs(idx: int, rem: int) -> None:
            if rem == 0 or idx >= n - 1:
                return
            max_ch = max(arr[idx:])
            if max_ch == arr[idx]:
                dfs(idx + 1, rem)
                return
            for j in range(n - 1, idx, -1):
                if arr[j] == max_ch:
                    arr[idx], arr[j] = arr[j], arr[idx]
                    cand = "".join(arr)
                    if cand > best[0]:
                        best[0] = cand
                    dfs(idx + 1, rem - 1)
                    arr[idx], arr[j] = arr[j], arr[idx]

        dfs(0, k)
        return best[0]""",
        "java": """        char[] arr = s.toCharArray();
        String[] best = new String[]{s};
        dfs(arr, 0, k, best);
        return best[0];""",
        "java_helpers": """    private void dfs(char[] arr, int idx, int rem, String[] best) {
        int n = arr.length;
        if (rem == 0 || idx >= n - 1) {
            return;
        }
        char maxCh = arr[idx];
        for (int j = idx + 1; j < n; j++) {
            if (arr[j] > maxCh) {
                maxCh = arr[j];
            }
        }
        if (maxCh == arr[idx]) {
            dfs(arr, idx + 1, rem, best);
            return;
        }
        for (int j = n - 1; j > idx; j--) {
            if (arr[j] == maxCh) {
                char tmp = arr[idx];
                arr[idx] = arr[j];
                arr[j] = tmp;
                String cand = new String(arr);
                if (cand.compareTo(best[0]) > 0) {
                    best[0] = cand;
                }
                dfs(arr, idx + 1, rem - 1, best);
                arr[j] = arr[idx];
                arr[idx] = tmp;
            }
        }
    }""",
        "brute": """        n = len(s)
        frontier = {s}
        seen = {s}
        best = s
        for _ in range(k):
            nxt_frontier = set()
            for cur in frontier:
                a = list(cur)
                for i in range(n):
                    for j in range(i + 1, n):
                        if a[i] != a[j]:
                            a[i], a[j] = a[j], a[i]
                            cand = "".join(a)
                            if cand not in seen:
                                seen.add(cand)
                                nxt_frontier.add(cand)
                                if cand > best:
                                    best = cand
                            a[i], a[j] = a[j], a[i]
            if not nxt_frontier:
                break
            frontier = nxt_frontier
        return best""",
        "visible": [
            {"s": "1234567", "k": 4},
            {"s": "4577", "k": 2},
            {"s": "901", "k": 0},
        ],
        "hidden": [
            {"s": "5", "k": 3},
            {"s": "9999", "k": 4},
            {"s": "0019", "k": 1},
            {"s": "0019", "k": 2},
            {"s": "987654", "k": 6},
            {"s": "12981499", "k": 6},
            {"s": "3435335", "k": 3},
            {"s": _rng_str(4701, 10, "0123456789"), "k": 2},
            {"s": _rng_str(4702, 12, "0123456789"), "k": 2},
        ],
    },
    # 48
    {
        "slug": "48-palindrome-permutation-ii",
        "title": "Palindrome Permutation II",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "companies": ["Meta", "Google", "Amazon", "Uber", "Bloomberg"],
        "desc": (
            "Given a string `s` of lowercase English letters, return all distinct palindromic permutations "
            "of `s` sorted in strictly ascending lexicographical order. If no permutation of `s` is a "
            "palindrome, return an empty list."
        ),
        "cons": [
            "1 <= s.length <= 12",
            "s consists of lowercase English letters.",
        ],
        "hints": [
            "A string can form a palindrome if and only if at most one character has an odd frequency.",
            "Build the sorted first half of length `len(s) // 2` using half the count of each character, generate all distinct permutations of the first half in lexicographical order, and mirror each around the optional odd middle character.",
        ],
        "explanations": [
            "Both 'abba' and 'baab' are palindromic permutations of 'aabb', returned in sorted order.",
            "'abc' has three characters with odd counts, so no palindromic permutation exists.",
            "With one 'c' in the middle and half 'ab', the palindromes are 'abcba' and 'bacab'.",
        ],
        "time": "O(n * (n/2)!)",
        "space": "O(n)",
        "compare": "exact",
        "method": "generatePalindromes",
        "params": [("s", "String")],
        "ret": "List<String>",
        "py": """        cnt = Counter(s)
        odds = [ch for ch, c in cnt.items() if c % 2 == 1]
        if len(odds) > 1:
            return []
        mid = odds[0] if odds else ""
        half: List[str] = []
        for ch in sorted(cnt):
            half.extend([ch] * (cnt[ch] // 2))
        m = len(half)
        used = [False] * m
        path: List[str] = []
        res: List[str] = []

        def dfs() -> None:
            if len(path) == m:
                left = "".join(path)
                res.append(left + mid + left[::-1])
                return
            for i in range(m):
                if used[i]:
                    continue
                if i > 0 and half[i] == half[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(half[i])
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res""",
        "java": """        int[] cnt = new int[26];
        for (int i = 0; i < s.length(); i++) {
            cnt[s.charAt(i) - 'a']++;
        }
        String mid = "";
        int oddCount = 0;
        StringBuilder halfSb = new StringBuilder();
        for (int c = 0; c < 26; c++) {
            if ((cnt[c] & 1) == 1) {
                oddCount++;
                mid = String.valueOf((char) ('a' + c));
            }
            for (int k = 0; k < cnt[c] / 2; k++) {
                halfSb.append((char) ('a' + c));
            }
        }
        List<String> res = new ArrayList<>();
        if (oddCount > 1) {
            return res;
        }
        char[] half = halfSb.toString().toCharArray();
        boolean[] used = new boolean[half.length];
        StringBuilder path = new StringBuilder(half.length);
        dfs(half, used, path, mid, res);
        return res;""",
        "java_helpers": """    private void dfs(char[] half, boolean[] used, StringBuilder path, String mid, List<String> res) {
        if (path.length() == half.length) {
            String left = path.toString();
            String right = new StringBuilder(left).reverse().toString();
            res.add(left + mid + right);
            return;
        }
        for (int i = 0; i < half.length; i++) {
            if (used[i]) {
                continue;
            }
            if (i > 0 && half[i] == half[i - 1] && !used[i - 1]) {
                continue;
            }
            used[i] = true;
            path.append(half[i]);
            dfs(half, used, path, mid, res);
            path.deleteCharAt(path.length() - 1);
            used[i] = false;
        }
    }""",
        "brute": """        if len(s) <= 7:
            return sorted(
                set("".join(p) for p in itertools.permutations(s) if p == p[::-1])
            )
        cnt = Counter(s)
        odds = [ch for ch, c in cnt.items() if c % 2 == 1]
        if len(odds) > 1:
            return []
        mid = odds[0] if odds else ""
        half = "".join(ch * (c // 2) for ch, c in sorted(cnt.items()))
        return sorted(
            set("".join(p) + mid + "".join(p)[::-1] for p in itertools.permutations(half))
        )""",
        "visible": [
            {"s": "aabb"},
            {"s": "abc"},
            {"s": "aabbc"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "aa"},
            {"s": "ab"},
            {"s": "aaaaaa"},
            {"s": "carerac"},
            {"s": "aabbcc"},
            {"s": "aabbccddee"},
            {"s": "aabbccddeeff"},
            {"s": "aabbccddeefg"},
        ],
    },
    # 49
    {
        "slug": "49-generalized-abbreviation",
        "title": "Generalized Abbreviation",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "LinkedIn"],
        "desc": (
            "A word's generalized abbreviation is constructed by replacing any number of non-overlapping and "
            "non-adjacent substrings of `word` with their respective lengths (written in decimal). Because "
            "replaced substrings cannot be adjacent, two numbers may never appear next to each other (for "
            "example, `'11'` is not a valid abbreviation of `'ab'`; `'2'` is). Given a string `word` of "
            "lowercase English letters, return all valid generalized abbreviations of `word` in any order."
        ),
        "cons": [
            "1 <= word.length <= 10",
            "word consists of lowercase English letters.",
        ],
        "hints": [
            "Each character position independently has two choices: either keep the character as-is or abbreviate it.",
            "During backtracking, carry an integer `count` of consecutive abbreviated characters; flush `count` as digits right before appending a kept character or at the end of the word.",
        ],
        "explanations": [
            "Every subset of positions in 'word' yields one of 2^4 = 16 abbreviations such as 'word', '1ord', 'w1rd', ..., '4'.",
            "For a single letter 'a', we either keep it ('a') or abbreviate it ('1').",
            "For 'ab', the four subsets of abbreviated positions give 'ab', 'a1', '1b', and '2'.",
        ],
        "time": "O(n * 2^n)",
        "space": "O(n)",
        "compare": "sorted",
        "method": "generateAbbreviations",
        "params": [("word", "String")],
        "ret": "List<String>",
        "py": """        n = len(word)
        res: List[str] = []
        parts: List[str] = []

        def dfs(idx: int, abbr: int) -> None:
            if idx == n:
                if abbr > 0:
                    parts.append(str(abbr))
                    res.append("".join(parts))
                    parts.pop()
                else:
                    res.append("".join(parts))
                return
            # Choice 1: abbreviate word[idx]
            dfs(idx + 1, abbr + 1)
            # Choice 2: keep word[idx]
            added = 0
            if abbr > 0:
                parts.append(str(abbr))
                added += 1
            parts.append(word[idx])
            added += 1
            dfs(idx + 1, 0)
            for _ in range(added):
                parts.pop()

        dfs(0, 0)
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        StringBuilder sb = new StringBuilder();
        dfs(word, 0, 0, sb, res);
        return res;""",
        "java_helpers": """    private void dfs(String word, int idx, int abbr, StringBuilder sb, List<String> res) {
        int len = sb.length();
        if (idx == word.length()) {
            if (abbr > 0) {
                sb.append(abbr);
            }
            res.add(sb.toString());
            sb.setLength(len);
            return;
        }
        dfs(word, idx + 1, abbr + 1, sb, res);
        if (abbr > 0) {
            sb.append(abbr);
        }
        sb.append(word.charAt(idx));
        dfs(word, idx + 1, 0, sb, res);
        sb.setLength(len);
    }""",
        "brute": """        n = len(word)
        res = []
        for mask in range(1 << n):
            out = []
            run = 0
            for i in range(n):
                if mask & (1 << i):
                    run += 1
                else:
                    if run:
                        out.append(str(run))
                        run = 0
                    out.append(word[i])
            if run:
                out.append(str(run))
            res.append("".join(out))
        return res""",
        "visible": [
            {"word": "word"},
            {"word": "a"},
            {"word": "ab"},
        ],
        "hidden": [
            {"word": "xyz"},
            {"word": "aa"},
            {"word": "code"},
            {"word": "apple"},
            {"word": "hello"},
            {"word": "abcdef"},
            {"word": "zzzzzzz"},
            {"word": _rng_str(4901, 9, "abcdefghijklmnopqrstuvwxyz")},
            {"word": _rng_str(4902, 10, "abcdefghijklmnopqrstuvwxyz")},
        ],
    },
    # 50
    {
        "slug": "50-advance-k-permutations",
        "title": "Advance K Lexicographical Permutations",
        "difficulty": "Easy",
        "subtopic": "Permutations",
        "companies": ["Microsoft", "Amazon", "Google", "Meta", "Adobe"],
        "desc": (
            "Given an integer array `nums` (which may contain duplicate values) and a non-negative integer `k`, "
            "apply the standard `nextPermutation` operation `k` times and return the resulting array. Each "
            "`nextPermutation` step rearranges the array into the lexicographically next greater permutation "
            "of its elements; if the array is currently at its lexicographically largest (non-increasing) "
            "permutation, `nextPermutation` wraps around to the lexicographically smallest (non-decreasing) "
            "permutation."
        ),
        "cons": [
            "1 <= nums.length <= 9",
            "0 <= nums[i] <= 100",
            "0 <= k <= 100",
        ],
        "hints": [
            "To compute one `nextPermutation` step in `O(n)`: find the rightmost index `i` with `a[i] < a[i + 1]`, swap `a[i]` with the rightmost `a[j] > a[i]`, and reverse the suffix `a[i + 1..]`.",
            "If no such `i` exists, the array is already at its largest permutation, so reversing the entire array wraps cleanly back to the smallest permutation.",
        ],
        "explanations": [
            "Starting at [1, 2, 3], step 1 -> [1, 3, 2], step 2 -> [2, 1, 3].",
            "Starting at [3, 2, 1] (the largest permutation), step 1 wraps to [1, 2, 3].",
            "With k = 0, no steps are applied so [1, 1, 5] is returned unchanged.",
        ],
        "time": "O(k * n)",
        "space": "O(n)",
        "compare": "exact",
        "method": "advancePermutations",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        a = list(nums)
        n = len(a)
        if n <= 1:
            return a
        for _ in range(k):
            i = n - 2
            while i >= 0 and a[i] >= a[i + 1]:
                i -= 1
            if i >= 0:
                j = n - 1
                while a[j] <= a[i]:
                    j -= 1
                a[i], a[j] = a[j], a[i]
            left, right = i + 1, n - 1
            while left < right:
                a[left], a[right] = a[right], a[left]
                left += 1
                right -= 1
        return a""",
        "java": """        int n = nums.length;
        int[] a = Arrays.copyOf(nums, n);
        if (n <= 1) {
            return a;
        }
        for (int step = 0; step < k; step++) {
            int i = n - 2;
            while (i >= 0 && a[i] >= a[i + 1]) {
                i--;
            }
            if (i >= 0) {
                int j = n - 1;
                while (a[j] <= a[i]) {
                    j--;
                }
                int tmp = a[i];
                a[i] = a[j];
                a[j] = tmp;
            }
            int l = i + 1, r = n - 1;
            while (l < r) {
                int tmp = a[l];
                a[l] = a[r];
                a[r] = tmp;
                l++;
                r--;
            }
        }
        return a;""",
        "brute": """        def count_perms(cnt: dict) -> int:
            rem = sum(cnt.values())
            ways = math.factorial(rem)
            for v in cnt.values():
                ways //= math.factorial(v)
            return ways

        cnt = Counter(nums)
        total = count_perms(cnt)
        # Compute 0-indexed rank of nums among distinct permutations
        rem_cnt = Counter(nums)
        rank = 0
        for x in nums:
            for v in sorted(rem_cnt):
                if v < x and rem_cnt[v] > 0:
                    rem_cnt[v] -= 1
                    rank += count_perms(rem_cnt)
                    rem_cnt[v] += 1
            rem_cnt[x] -= 1
        target_rank = (rank + k) % total
        # Unrank target_rank
        rem_cnt = Counter(nums)
        res = []
        vals = sorted(rem_cnt)
        for _ in range(len(nums)):
            for v in vals:
                if rem_cnt[v] == 0:
                    continue
                rem_cnt[v] -= 1
                ways = count_perms(rem_cnt)
                if target_rank < ways:
                    res.append(v)
                    break
                target_rank -= ways
                rem_cnt[v] += 1
        return res""",
        "visible": [
            {"nums": [1, 2, 3], "k": 2},
            {"nums": [3, 2, 1], "k": 1},
            {"nums": [1, 1, 5], "k": 0},
        ],
        "hidden": [
            {"nums": [7], "k": 10},
            {"nums": [5, 5, 5, 5], "k": 100},
            {"nums": [1, 1, 2], "k": 5},
            {"nums": [2, 3, 1], "k": 6},
            {"nums": [1, 2, 2, 3], "k": 13},
            {"nums": [4, 3, 2, 1], "k": 25},
            {"nums": [1, 5, 8, 4, 7, 6, 5, 3, 1], "k": 1},
            {"nums": _rng_ints(5001, 8, 1, 5), "k": 75},
            {"nums": _rng_distinct(5002, 9, 0, 100), "k": 100},
        ],
    },
    # 51
    {
        "slug": "51-count-valid-rook-permutations",
        "title": "Count Permutations With Allowed Positions",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "companies": ["Google", "Amazon", "Bloomberg", "Goldman Sachs", "Meta"],
        "desc": (
            "Given an `n x n` binary matrix `allowed` where `allowed[i][j]` is `1` if value `j` is permitted "
            "at index `i` and `0` otherwise, return the number of permutations `p` of `[0, 1, ..., n - 1]` "
            "such that `allowed[i][p[i]] == 1` for every `0 <= i < n`."
        ),
        "cons": [
            "1 <= n <= 10",
            "allowed.length == n",
            "allowed[i].length == n",
            "allowed[i][j] is either 0 or 1.",
        ],
        "hints": [
            "Think of assigning rows `0, 1, ..., n - 1` in order, remembering only the bitmask of columns already taken.",
            "Because the number of set bits in `mask` uniquely determines the current row `i = popcount(mask)`, a 1D bitmask DP table `dp[mask]` solves the problem in `O(n * 2^n)` time.",
        ],
        "explanations": [
            "All positions are allowed on a 2x2 grid, so both permutations [0, 1] and [1, 0] are valid (2).",
            "With diagonal forbidden (derangements of 3 elements), only [1, 2, 0] and [2, 0, 1] are valid (2).",
            "Row 1 has no allowed columns, so 0 valid permutations exist.",
        ],
        "time": "O(n * 2^n)",
        "space": "O(2^n)",
        "compare": "exact",
        "method": "countAllowedPermutations",
        "params": [("allowed", "int[][]")],
        "ret": "int",
        "py": """        n = len(allowed)
        row_masks = [0] * n
        for i in range(n):
            m = 0
            for j in range(n):
                if allowed[i][j] == 1:
                    m |= 1 << j
            row_masks[i] = m
        size = 1 << n
        dp = [0] * size
        dp[0] = 1
        for mask in range(size - 1):
            ways = dp[mask]
            if ways == 0:
                continue
            row = mask.bit_count()
            avail = row_masks[row] & ~mask
            while avail:
                lsb = avail & -avail
                dp[mask | lsb] += ways
                avail ^= lsb
        return dp[size - 1]""",
        "java": """        int n = allowed.length;
        int[] rowMasks = new int[n];
        for (int i = 0; i < n; i++) {
            int m = 0;
            for (int j = 0; j < n; j++) {
                if (allowed[i][j] == 1) {
                    m |= (1 << j);
                }
            }
            rowMasks[i] = m;
        }
        int size = 1 << n;
        int[] dp = new int[size];
        dp[0] = 1;
        for (int mask = 0; mask < size - 1; mask++) {
            int ways = dp[mask];
            if (ways == 0) {
                continue;
            }
            int row = Integer.bitCount(mask);
            int avail = rowMasks[row] & ~mask;
            while (avail != 0) {
                int lsb = avail & -avail;
                dp[mask | lsb] += ways;
                avail ^= lsb;
            }
        }
        return dp[size - 1];""",
        "brute": """        # Ryser's formula for the permanent of a 0/1 matrix (completely independent of bitmask DP)
        n = len(allowed)
        total = 0
        for mask in range(1, 1 << n):
            prod = 1
            for i in range(n):
                s = 0
                for j in range(n):
                    if (mask >> j) & 1:
                        s += allowed[i][j]
                prod *= s
                if prod == 0:
                    break
            if mask.bit_count() % 2 == 1:
                total -= prod
            else:
                total += prod
        return -total if n % 2 == 1 else total""",
        "visible": [
            {"allowed": [[1, 1], [1, 1]]},
            {"allowed": [[0, 1, 1], [1, 0, 1], [1, 1, 0]]},
            {"allowed": [[1, 1], [0, 0]]},
        ],
        "hidden": [
            {"allowed": [[1]]},
            {"allowed": [[0]]},
            {"allowed": [[1, 0, 0], [0, 1, 0], [0, 0, 1]]},
            {"allowed": [[1, 1, 0, 0], [1, 1, 0, 0], [0, 0, 1, 1], [0, 0, 1, 1]]},
            {"allowed": [[1 if i != j else 0 for j in range(6)] for i in range(6)]},
            {"allowed": [[1 if i <= j else 0 for j in range(5)] for i in range(5)]},
            {"allowed": [[1] * 10 for _ in range(10)]},
            {"allowed": _rng_binary_matrix(5101, 9, 0.55)},
            {"allowed": _rng_binary_matrix(5102, 10, 0.65)},
        ],
    },
    # 52
    {
        "slug": "52-combinations",
        "title": "Combinations",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": (
            "Given two integers `n` and `k`, return all possible combinations of `k` distinct numbers chosen "
            "from the range `[1, n]`. You may return the combinations in any order, and the numbers within "
            "each combination may be in any order."
        ),
        "cons": [
            "1 <= n <= 12",
            "1 <= k <= n",
        ],
        "hints": [
            "Build combinations in strictly increasing order by passing a `start` value to your recursive helper so duplicates like `[1, 2]` and `[2, 1]` are never generated.",
            "Prune branches early: if you still need `need = k - len(path)` numbers, `start` cannot exceed `n - need + 1`.",
        ],
        "explanations": [
            "There are C(4, 2) = 6 combinations of 2 numbers from 1..4: [1,2], [1,3], [1,4], [2,3], [2,4], [3,4].",
            "With n = 1 and k = 1, the only combination is [[1]].",
            "With n = 4 and k = 4, all four elements must be chosen: [[1, 2, 3, 4]].",
        ],
        "time": "O(k * C(n, k))",
        "space": "O(k)",
        "compare": "sortedDeep",
        "method": "combine",
        "params": [("n", "int"), ("k", "int")],
        "ret": "List<List<Integer>>",
        "py": """        res: List[List[int]] = []
        path: List[int] = []

        def dfs(start: int) -> None:
            need = k - len(path)
            if need == 0:
                res.append(path.copy())
                return
            limit = n - need + 1
            for num in range(start, limit + 1):
                path.append(num)
                dfs(num + 1)
                path.pop()

        dfs(1)
        return res""",
        "java": """        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>(k);
        dfs(1, n, k, path, res);
        return res;""",
        "java_helpers": """    private void dfs(int start, int n, int k, List<Integer> path, List<List<Integer>> res) {
        int need = k - path.size();
        if (need == 0) {
            res.add(new ArrayList<>(path));
            return;
        }
        int limit = n - need + 1;
        for (int num = start; num <= limit; num++) {
            path.add(num);
            dfs(num + 1, n, k, path, res);
            path.remove(path.size() - 1);
        }
    }""",
        "brute": """        return [list(c) for c in itertools.combinations(range(1, n + 1), k)]""",
        "visible": [
            {"n": 4, "k": 2},
            {"n": 1, "k": 1},
            {"n": 4, "k": 4},
        ],
        "hidden": [
            {"n": 5, "k": 1},
            {"n": 5, "k": 3},
            {"n": 6, "k": 2},
            {"n": 6, "k": 5},
            {"n": 8, "k": 4},
            {"n": 10, "k": 3},
            {"n": 10, "k": 8},
            {"n": 12, "k": 5},
            {"n": 12, "k": 6},
        ],
    },
    # 53
    {
        "slug": "53-factor-combinations",
        "title": "Factor Combinations",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["LinkedIn", "Uber", "Amazon", "Google", "Microsoft"],
        "desc": (
            "Numbers can be written as a product of their factors greater than `1`. Given a positive integer "
            "`n`, return all unique combinations of factors strictly greater than `1` whose product equals "
            "`n`, excluding the trivial single-element factorization `[n]`. If `n` is `1` or prime, return "
            "an empty list. Combinations and factors within each combination may be returned in any order."
        ),
        "cons": [
            "1 <= n <= 10000",
        ],
        "hints": [
            "Generate factorizations in non-decreasing order by passing a minimum factor `start` to avoid duplicate permutations of the same factors.",
            "At any remaining product `rem`, you only need to test candidate factors `f` up to `floor(sqrt(rem))`: whenever `f` divides `rem`, emit `path + [f, rem // f]` and recurse on `(f, rem // f)`.",
        ],
        "explanations": [
            "12 factors into [2, 6], [3, 4], and [2, 2, 3].",
            "37 is prime, so it has no non-trivial factor combinations; return [].",
            "32 = 2^5 has six factor combinations: [2, 16], [4, 8], [2, 2, 8], [2, 4, 4], [2, 2, 2, 4], [2, 2, 2, 2, 2].",
        ],
        "time": "O(n^(1/2) * F(n))",
        "space": "O(log n)",
        "compare": "sortedDeep",
        "method": "getFactors",
        "params": [("n", "int")],
        "ret": "List<List<Integer>>",
        "py": """        res: List[List[int]] = []
        path: List[int] = []

        def dfs(start: int, rem: int) -> None:
            f = start
            while f * f <= rem:
                if rem % f == 0:
                    path.append(f)
                    res.append(path + [rem // f])
                    dfs(f, rem // f)
                    path.pop()
                f += 1

        dfs(2, n)
        return res""",
        "java": """        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        dfs(2, n, path, res);
        return res;""",
        "java_helpers": """    private void dfs(int start, int rem, List<Integer> path, List<List<Integer>> res) {
        for (int f = start; f * f <= rem; f++) {
            if (rem % f == 0) {
                path.add(f);
                List<Integer> leaf = new ArrayList<>(path);
                leaf.add(rem / f);
                res.add(leaf);
                dfs(f, rem / f, path, res);
                path.remove(path.size() - 1);
            }
        }
    }""",
        "brute": """        res = []

        def dfs(start: int, rem: int, path: List[int]) -> None:
            if rem == 1:
                if len(path) >= 2:
                    res.append(path.copy())
                return
            for d in range(start, rem + 1):
                if rem % d == 0 and d < n:
                    path.append(d)
                    dfs(d, rem // d, path)
                    path.pop()

        dfs(2, n, [])
        return res""",
        "visible": [
            {"n": 12},
            {"n": 37},
            {"n": 32},
        ],
        "hidden": [
            {"n": 1},
            {"n": 2},
            {"n": 4},
            {"n": 6},
            {"n": 24},
            {"n": 100},
            {"n": 210},
            {"n": 1024},
            {"n": 7560},
        ],
    },
    # 54
    {
        "slug": "54-count-combinations-at-most-k-elements",
        "title": "Count Combinations With at Most K Elements",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Amazon", "Google", "Microsoft", "Meta", "Adobe"],
        "desc": (
            "Given an array `candidates` of distinct positive integers, a non-negative integer `target`, and "
            "a non-negative integer `k`, return the number of unique combinations of elements from "
            "`candidates` that sum to `target` while using at most `k` elements in total. Each element in "
            "`candidates` may be reused an unlimited number of times. Two combinations are considered distinct "
            "if the frequency of at least one chosen number differs. When `target == 0`, the empty combination "
            "of `0` elements counts as `1` valid combination."
        ),
        "cons": [
            "1 <= candidates.length <= 20",
            "1 <= candidates[i] <= 50",
            "All elements of candidates are distinct.",
            "0 <= target <= 100",
            "0 <= k <= 15",
        ],
        "hints": [
            "To count unordered combinations rather than permutations, iterate over `candidates` in the outer loop (or advance candidate index monotonically in recursion).",
            "Maintain `dp[c][s]`, the number of ways to reach sum `s` using exactly `c` elements from the candidates processed so far, and sum `dp[c][target]` for `0 <= c <= k`.",
        ],
        "explanations": [
            "Combinations summing to 7 with <= 3 elements from [2, 3, 6, 7] are [7] (1 elem) and [2, 2, 3] (3 elems), giving 2.",
            "With k = 2, only [7] uses <= 2 elements ([2, 2, 3] uses 3), giving 1.",
            "When target = 0, only the empty combination (0 elements <= k) sums to 0, giving 1.",
        ],
        "time": "O(n * k * target)",
        "space": "O(k * target)",
        "compare": "exact",
        "method": "countCombinationsAtMostK",
        "params": [("candidates", "int[]"), ("target", "int"), ("k", "int")],
        "ret": "int",
        "py": """        dp = [[0] * (target + 1) for _ in range(k + 1)]
        dp[0][0] = 1
        for num in candidates:
            if num > target:
                continue
            for c in range(1, k + 1):
                prev = dp[c - 1]
                cur = dp[c]
                for s in range(num, target + 1):
                    cur[s] += prev[s - num]
        return sum(dp[c][target] for c in range(k + 1))""",
        "java": """        int[][] dp = new int[k + 1][target + 1];
        dp[0][0] = 1;
        for (int num : candidates) {
            if (num > target) {
                continue;
            }
            for (int c = 1; c <= k; c++) {
                for (int s = num; s <= target; s++) {
                    dp[c][s] += dp[c - 1][s - num];
                }
            }
        }
        int total = 0;
        for (int c = 0; c <= k; c++) {
            total += dp[c][target];
        }
        return total;""",
        "brute": """        cands = sorted(candidates)
        n = len(cands)

        def dfs(idx: int, rem: int, left: int) -> int:
            if rem == 0:
                return 1
            if left == 0 or idx == n or cands[idx] > rem:
                return 0
            ways = 0
            for i in range(idx, n):
                v = cands[i]
                if v > rem:
                    break
                if v * left < rem and i == n - 1:
                    break
                ways += dfs(i, rem - v, left - 1)
            return ways

        return dfs(0, target, k)""",
        "visible": [
            {"candidates": [2, 3, 6, 7], "target": 7, "k": 3},
            {"candidates": [2, 3, 6, 7], "target": 7, "k": 2},
            {"candidates": [1, 2, 3], "target": 0, "k": 0},
        ],
        "hidden": [
            {"candidates": [5], "target": 5, "k": 0},
            {"candidates": [5], "target": 15, "k": 3},
            {"candidates": [5], "target": 15, "k": 2},
            {"candidates": [2, 4, 6], "target": 7, "k": 10},
            {"candidates": [1, 2, 3, 4], "target": 6, "k": 6},
            {"candidates": [3, 5, 8, 11], "target": 24, "k": 5},
            {"candidates": [1, 2, 5, 10], "target": 20, "k": 4},
            {"candidates": _rng_distinct(5401, 10, 2, 20), "target": 35, "k": 6},
            {"candidates": _rng_distinct(5402, 12, 3, 25), "target": 45, "k": 6},
        ],
    },
    # 55
    {
        "slug": "55-brace-expansion",
        "title": "Brace Expansion",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": (
            "You are given a string `s` representing a list of words in brace-expansion notation. Each "
            "position is either a single lowercase letter or a brace group `{c1,c2,...}` containing distinct "
            "comma-separated lowercase letters (with no nested braces). Expanding `s` chooses one character "
            "from each position/group in left-to-right order. Return all words that can be formed in this "
            "manner as a string array sorted in strictly ascending lexicographical order."
        ),
        "cons": [
            "1 <= s.length <= 50",
            "s consists of '{', '}', ',', and lowercase English letters.",
            "All curly braces are properly matched and never nested.",
            "Every option inside a brace group is a single distinct lowercase letter.",
            "The total number of expanded words is at most 1000.",
        ],
        "hints": [
            "Parse `s` into a sequence of character groups, sorting the characters inside each group in ascending order.",
            "Run backtracking over the parsed groups from left to right; because every group is sorted, the generated words are automatically in lexicographical order.",
        ],
        "explanations": [
            "Choosing from {a,b}, 'c', {d,e}, 'f' yields 'acdf', 'acef', 'bcdf', 'bcef' in sorted order.",
            "With no braces, 'abcd' expands to the single word ['abcd'].",
            "Sorting options inside '{z,a}' gives 'a' before 'z', producing ['ax', 'ay', 'zx', 'zy'].",
        ],
        "time": "O(m * L)",
        "space": "O(L)",
        "compare": "exact",
        "method": "expand",
        "params": [("s", "String")],
        "ret": "String[]",
        "py": """        groups: List[List[str]] = []
        i = 0
        n = len(s)
        while i < n:
            if s[i] == "{":
                j = s.index("}", i)
                opts = sorted(s[i + 1 : j].split(","))
                groups.append(opts)
                i = j + 1
            else:
                groups.append([s[i]])
                i += 1
        res: List[str] = []
        path: List[str] = []

        def dfs(idx: int) -> None:
            if idx == len(groups):
                res.append("".join(path))
                return
            for ch in groups[idx]:
                path.append(ch)
                dfs(idx + 1)
                path.pop()

        dfs(0)
        return res""",
        "java": """        List<List<Character>> groups = new ArrayList<>();
        int i = 0, n = s.length();
        while (i < n) {
            if (s.charAt(i) == '{') {
                int j = s.indexOf('}', i);
                List<Character> opts = new ArrayList<>();
                for (int k = i + 1; k < j; k++) {
                    char ch = s.charAt(k);
                    if (ch != ',') {
                        opts.add(ch);
                    }
                }
                Collections.sort(opts);
                groups.add(opts);
                i = j + 1;
            } else {
                groups.add(List.of(s.charAt(i)));
                i++;
            }
        }
        List<String> res = new ArrayList<>();
        StringBuilder path = new StringBuilder(groups.size());
        dfs(groups, 0, path, res);
        return res.toArray(new String[0]);""",
        "java_helpers": """    private void dfs(List<List<Character>> groups, int idx, StringBuilder path, List<String> res) {
        if (idx == groups.size()) {
            res.add(path.toString());
            return;
        }
        for (char ch : groups.get(idx)) {
            path.append(ch);
            dfs(groups, idx + 1, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }""",
        "brute": """        tokens = re.findall(r"\\{[^}]+\\}|[a-z]", s)
        groups = [t[1:-1].split(",") if t.startswith("{") else [t] for t in tokens]
        return sorted("".join(p) for p in itertools.product(*groups))""",
        "visible": [
            {"s": "{a,b}c{d,e}f"},
            {"s": "abcd"},
            {"s": "{z,a}{y,x}"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "{a}"},
            {"s": "{c,b,a}"},
            {"s": "pre{b,a}mid{d,c}suf"},
            {"s": "{a,b}{c,d}{e,f}"},
            {"s": "{a,b,c}{d,e,f}{g,h,i}"},
            {"s": "{z,y,x,w,v}k{a,b,c,d}"},
            {"s": "{a,b}{c,d}{e,f}{g,h}{i,j}{k,l}{m,n}"},
            {"s": "{c,a,b}x{f,d,e}y{i,g,h}z{k,j}{m,l}{o,n}"},
        ],
    },
    # 56
    {
        "slug": "56-binary-watch",
        "title": "Binary Watch",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Microsoft", "Apple", "Bloomberg"],
        "desc": (
            "A binary watch has 4 LEDs on the top representing hours (`8, 4, 2, 1`, valid range `0` to `11`) "
            "and 6 LEDs on the bottom representing minutes (`32, 16, 8, 4, 2, 1`, valid range `0` to `59`). "
            "Given a non-negative integer `turnedOn` representing the number of LEDs currently lit, return "
            "all possible valid times the watch could represent in any order. Format each time as `'H:MM'`, "
            "where the hour has no leading zero (e.g., `'0:01'` is valid, `'00:01'` is not) and the minute "
            "always has two digits with a leading zero if less than `10` (e.g., `'10:02'`)."
        ),
        "cons": [
            "0 <= turnedOn <= 12",
        ],
        "hints": [
            "Treat all 10 LEDs as a single array of weights `[8, 4, 2, 1]` for hours and `[32, 16, 8, 4, 2, 1]` for minutes, and choose `turnedOn` of them via backtracking.",
            "Prune any branch where `hours >= 12` or `minutes >= 60`, or whenever `turnedOn > 8` (at most 3 hour LEDs and 5 minute LEDs can be on in a valid time).",
        ],
        "explanations": [
            "With 1 LED lit, each of the 10 individual LEDs produces a valid time: 4 hour times and 6 minute times.",
            "With 9 LEDs lit, no valid time exists (maximum valid lit LEDs is 3 for hours + 5 for minutes = 8), so return [].",
            "With 0 LEDs lit, the only time is ['0:00'].",
        ],
        "time": "O(1)",
        "space": "O(1)",
        "compare": "sorted",
        "method": "readBinaryWatch",
        "params": [("turnedOn", "int")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        if turnedOn > 8:
            return res
        leds = [8, 4, 2, 1, 32, 16, 8, 4, 2, 1]

        def dfs(idx: int, rem: int, h: int, m: int) -> None:
            if h >= 12 or m >= 60:
                return
            if rem == 0:
                res.append(f"{h}:{m:02d}")
                return
            if 10 - idx < rem:
                return
            if idx < 4:
                dfs(idx + 1, rem - 1, h + leds[idx], m)
            else:
                dfs(idx + 1, rem - 1, h, m + leds[idx])
            dfs(idx + 1, rem, h, m)

        dfs(0, turnedOn, 0, 0)
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        if (turnedOn > 8) {
            return res;
        }
        int[] leds = {8, 4, 2, 1, 32, 16, 8, 4, 2, 1};
        dfs(0, turnedOn, 0, 0, leds, res);
        return res;""",
        "java_helpers": """    private void dfs(int idx, int rem, int h, int m, int[] leds, List<String> res) {
        if (h >= 12 || m >= 60) {
            return;
        }
        if (rem == 0) {
            res.add(m < 10 ? h + ":0" + m : h + ":" + m);
            return;
        }
        if (10 - idx < rem) {
            return;
        }
        if (idx < 4) {
            dfs(idx + 1, rem - 1, h + leds[idx], m, leds, res);
        } else {
            dfs(idx + 1, rem - 1, h, m + leds[idx], leds, res);
        }
        dfs(idx + 1, rem, h, m, leds, res);
    }""",
        "brute": """        res = []
        for h in range(12):
            for m in range(60):
                if h.bit_count() + m.bit_count() == turnedOn:
                    res.append(f"{h}:{m:02d}")
        return res""",
        "visible": [
            {"turnedOn": 1},
            {"turnedOn": 9},
            {"turnedOn": 0},
        ],
        "hidden": [
            {"turnedOn": 2},
            {"turnedOn": 3},
            {"turnedOn": 4},
            {"turnedOn": 5},
            {"turnedOn": 6},
            {"turnedOn": 7},
            {"turnedOn": 8},
            {"turnedOn": 10},
            {"turnedOn": 12},
        ],
    },
    # 57
    {
        "slug": "57-count-sorted-vowel-strings",
        "title": "Count Sorted Vowel Strings",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg", "Adobe"],
        "desc": (
            "Given a positive integer `n`, return the number of strings of length `n` consisting only of "
            "lowercase vowels (`'a'`, `'e'`, `'i'`, `'o'`, `'u'`) that are lexicographically sorted — meaning "
            "for every valid index `i`, `s[i] <= s[i + 1]` in alphabetical order."
        ),
        "cons": [
            "1 <= n <= 50",
        ],
        "hints": [
            "Every sorted vowel string of length `n` is uniquely determined by how many times each of the 5 vowels appears (a combination with repetition).",
            "By stars-and-bars, the number of non-negative integer solutions to `c_a + c_e + c_i + c_o + c_u = n` is `C(n + 4, 4)`.",
        ],
        "explanations": [
            "For n = 1, the 5 sorted strings are 'a', 'e', 'i', 'o', 'u'.",
            "For n = 2, there are C(6, 4) = 15 sorted strings: 'aa', 'ae', ..., 'uu'.",
            "For n = 33, C(37, 4) = 66045.",
        ],
        "time": "O(1)",
        "space": "O(1)",
        "compare": "exact",
        "method": "countVowelStrings",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        return (n + 4) * (n + 3) * (n + 2) * (n + 1) // 24""",
        "java": """        long m = n;
        return (int) ((m + 4) * (m + 3) * (m + 2) * (m + 1) / 24);""",
        "brute": """        @lru_cache(maxsize=None)
        def dfs(rem: int, vowel: int) -> int:
            if rem == 0:
                return 1
            if vowel == 4:
                return 1
            return dfs(rem - 1, vowel) + dfs(rem, vowel + 1)

        return dfs(n, 0)""",
        "visible": [
            {"n": 1},
            {"n": 2},
            {"n": 33},
        ],
        "hidden": [
            {"n": 3},
            {"n": 4},
            {"n": 5},
            {"n": 10},
            {"n": 15},
            {"n": 20},
            {"n": 30},
            {"n": 45},
            {"n": 50},
        ],
    },
    # 58
    {
        "slug": "58-sequential-digits",
        "title": "Sequential Digits",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Salesforce"],
        "desc": (
            "An integer has sequential digits if and only if each digit in the number is exactly `1` more "
            "than the previous digit (for example, `123` and `4567`). Given two integers `low` and `high`, "
            "return a list of all integers in the inclusive range `[low, high]` that have sequential digits, "
            "sorted in strictly ascending order."
        ),
        "cons": [
            "10 <= low <= high <= 10^9",
        ],
        "hints": [
            "Every sequential-digit number is a contiguous substring of `'123456789'`, so there are only 36 such numbers of length 2 to 9.",
            "Iterate over lengths `2..9` in ascending order and starting digits `1..(10 - length)` to generate all candidates already in sorted order.",
        ],
        "explanations": [
            "In [100, 300], the sequential-digit integers are 123 and 234.",
            "In [1000, 13000], the valid numbers are 1234, 2345, 3456, 4567, 5678, 6789, and 12345.",
            "No sequential-digit integer lies in [900, 1000], so return [].",
        ],
        "time": "O(1)",
        "space": "O(1)",
        "compare": "exact",
        "method": "sequentialDigits",
        "params": [("low", "int"), ("high", "int")],
        "ret": "List<Integer>",
        "py": """        digits = "123456789"
        res: List[int] = []
        for length in range(2, 10):
            for start in range(0, 10 - length):
                val = int(digits[start : start + length])
                if low <= val <= high:
                    res.append(val)
        return res""",
        "java": """        String digits = "123456789";
        List<Integer> res = new ArrayList<>();
        for (int len = 2; len <= 9; len++) {
            for (int start = 0; start <= 9 - len; start++) {
                int val = Integer.parseInt(digits.substring(start, start + len));
                if (val >= low && val <= high) {
                    res.add(val);
                }
            }
        }
        return res;""",
        "brute": """        res = []

        def dfs(cur: int, last_digit: int) -> None:
            if cur > high:
                return
            if cur >= low:
                res.append(cur)
            if last_digit < 9:
                dfs(cur * 10 + last_digit + 1, last_digit + 1)

        for d in range(1, 10):
            dfs(d, d)
        res.sort()
        return res""",
        "visible": [
            {"low": 100, "high": 300},
            {"low": 1000, "high": 13000},
            {"low": 900, "high": 1000},
        ],
        "hidden": [
            {"low": 10, "high": 12},
            {"low": 10, "high": 11},
            {"low": 123, "high": 123},
            {"low": 58, "high": 155},
            {"low": 10, "high": 1000000000},
            {"low": 123456789, "high": 1000000000},
            {"low": 123456790, "high": 1000000000},
            {"low": 23456, "high": 789000},
            {"low": 10000000, "high": 100000000},
        ],
    },
    # 59
    {
        "slug": "59-numbers-with-same-consecutive-differences",
        "title": "Numbers With Same Consecutive Differences",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given two integers `n` and `k`, return an array of all `n`-digit non-negative integers such that "
            "the absolute difference between every two consecutive digits is equal to `k`. Numbers must not "
            "have leading zeros (so the first digit is between `1` and `9`). You may return the answer in "
            "any order."
        ),
        "cons": [
            "2 <= n <= 9",
            "0 <= k <= 9",
        ],
        "hints": [
            "Build each number digit by digit using DFS or BFS starting from digits `1..9`.",
            "From current last digit `d`, try `d + k` (if `<= 9`) and `d - k` (if `k > 0` and `d - k >= 0`); guard `k > 0` to avoid generating duplicates when `k == 0`.",
        ],
        "explanations": [
            "The 3-digit numbers with adjacent digit difference 7 are 181, 292, 707, 818, and 929.",
            "The 2-digit numbers with adjacent digit difference 1 are 10, 12, 21, 23, ..., 89, 98.",
            "When k = 0, all digits must be equal: 11, 22, 33, 44, 55, 66, 77, 88, 99.",
        ],
        "time": "O(2^n)",
        "space": "O(2^n)",
        "compare": "sorted",
        "method": "numsSameConsecDiff",
        "params": [("n", "int"), ("k", "int")],
        "ret": "int[]",
        "py": """        res: List[int] = []

        def dfs(rem: int, num: int) -> None:
            if rem == 0:
                res.append(num)
                return
            last = num % 10
            if last + k <= 9:
                dfs(rem - 1, num * 10 + last + k)
            if k > 0 and last - k >= 0:
                dfs(rem - 1, num * 10 + last - k)

        for d in range(1, 10):
            dfs(n - 1, d)
        return res""",
        "java": """        List<Integer> res = new ArrayList<>();
        for (int d = 1; d <= 9; d++) {
            dfs(n - 1, d, k, res);
        }
        int[] out = new int[res.size()];
        for (int i = 0; i < res.size(); i++) {
            out[i] = res.get(i);
        }
        return out;""",
        "java_helpers": """    private void dfs(int rem, int num, int k, List<Integer> res) {
        if (rem == 0) {
            res.add(num);
            return;
        }
        int last = num % 10;
        if (last + k <= 9) {
            dfs(rem - 1, num * 10 + last + k, k, res);
        }
        if (k > 0 && last - k >= 0) {
            dfs(rem - 1, num * 10 + last - k, k, res);
        }
    }""",
        "brute": """        cur = list(range(1, 10))
        for _ in range(n - 1):
            nxt = set()
            for num in cur:
                last = num % 10
                for d in range(10):
                    if abs(d - last) == k:
                        nxt.add(num * 10 + d)
            cur = sorted(nxt)
        return cur""",
        "visible": [
            {"n": 3, "k": 7},
            {"n": 2, "k": 1},
            {"n": 2, "k": 0},
        ],
        "hidden": [
            {"n": 2, "k": 9},
            {"n": 3, "k": 9},
            {"n": 4, "k": 0},
            {"n": 5, "k": 5},
            {"n": 6, "k": 4},
            {"n": 7, "k": 3},
            {"n": 8, "k": 2},
            {"n": 9, "k": 0},
            {"n": 9, "k": 1},
        ],
    },
    # 60
    {
        "slug": "60-kth-lexicographical-combination",
        "title": "Kth Lexicographical Combination",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Atlassian"],
        "desc": (
            "Given a string `characters` of distinct lowercase English letters sorted in strictly ascending "
            "order, a positive integer `combLength`, and a 1-indexed integer `k`, return the `k`-th "
            "lexicographically smallest combination (subsequence) of length `combLength` formed from "
            "`characters`. It is guaranteed that `1 <= k <= C(characters.length, combLength)`."
        ),
        "cons": [
            "1 <= combLength <= characters.length <= 26",
            "characters consists of distinct lowercase English letters in strictly ascending order.",
            "1 <= k <= C(characters.length, combLength)",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "If you fix the next chosen character at index `i`, there are `C(n - 1 - i, remaining - 1)` valid combinations that start with that choice.",
            "Walk `i` forward from the previous chosen index + 1: if `k <= count`, append `characters[i]` and move to the next position; otherwise subtract `count` from `k`.",
        ],
        "explanations": [
            "Length-2 combinations of 'abc' are 'ab', 'ac', 'bc'; the 2nd is 'ac'.",
            "Length-3 combinations of 'abcd' are 'abc', 'abd', 'acd', 'bcd'; the 4th is 'bcd'.",
            "Length-1 combinations of 'abcdef' are 'a'..'f'; the 1st is 'a'.",
        ],
        "time": "O(n * combLength)",
        "space": "O(n * combLength)",
        "compare": "exact",
        "method": "kthCombination",
        "params": [("characters", "String"), ("combLength", "int"), ("k", "int")],
        "ret": "String",
        "py": """        n = len(characters)
        res: List[str] = []
        start = 0
        rem = combLength
        while rem > 0:
            for i in range(start, n - rem + 1):
                cnt = math.comb(n - 1 - i, rem - 1)
                if k <= cnt:
                    res.append(characters[i])
                    start = i + 1
                    rem -= 1
                    break
                k -= cnt
        return "".join(res)""",
        "java": """        int n = characters.length();
        long[][] comb = new long[n + 1][combLength + 1];
        for (int i = 0; i <= n; i++) {
            comb[i][0] = 1;
            for (int j = 1; j <= Math.min(i, combLength); j++) {
                comb[i][j] = comb[i - 1][j - 1] + comb[i - 1][j];
            }
        }
        StringBuilder sb = new StringBuilder(combLength);
        int start = 0;
        int rem = combLength;
        long kk = k;
        while (rem > 0) {
            for (int i = start; i <= n - rem; i++) {
                long cnt = comb[n - 1 - i][rem - 1];
                if (kk <= cnt) {
                    sb.append(characters.charAt(i));
                    start = i + 1;
                    rem--;
                    break;
                }
                kk -= cnt;
            }
        }
        return sb.toString();""",
        "brute": """        return "".join(next(itertools.islice(itertools.combinations(characters, combLength), k - 1, None)))""",
        "visible": [
            {"characters": "abc", "combLength": 2, "k": 2},
            {"characters": "abcd", "combLength": 3, "k": 4},
            {"characters": "abcdef", "combLength": 1, "k": 1},
        ],
        "hidden": [
            {"characters": "z", "combLength": 1, "k": 1},
            {"characters": "abcde", "combLength": 5, "k": 1},
            {"characters": "abcde", "combLength": 3, "k": 1},
            {"characters": "abcde", "combLength": 3, "k": 10},
            {"characters": "abcdefgh", "combLength": 4, "k": 35},
            {"characters": "abcdefghij", "combLength": 5, "k": 252},
            {"characters": "abcdefghijklmno", "combLength": 6, "k": 3210},
            {"characters": "abcdefghijklmnopqrst", "combLength": 8, "k": 50000},
            {"characters": "abcdefghijklmnopqrstuvwxyz", "combLength": 10, "k": 123456},
        ],
    },
    # 61
    {
        "slug": "61-k-length-strings-with-repetition",
        "title": "Generate K-Length Strings With Repetition",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Amazon", "Microsoft", "Google", "Adobe", "Oracle"],
        "desc": (
            "Given a string `chars` of distinct lowercase English letters sorted in strictly ascending order "
            "and a non-negative integer `k`, return a list of all `chars.length ^ k` strings of length `k` "
            "that can be formed using characters from `chars` (characters may be repeated), sorted in "
            "strictly ascending lexicographical order. When `k == 0`, return `[\"\"]`."
        ),
        "cons": [
            "1 <= chars.length <= 16",
            "chars consists of distinct lowercase English letters in strictly ascending order.",
            "0 <= k <= 8",
            "chars.length ^ k <= 256",
        ],
        "hints": [
            "At each recursion depth from `0` to `k - 1`, iterate over `chars` from left to right and append each character to the current buffer.",
            "Because `chars` is already sorted ascending, standard depth-first backtracking emits all strings in exact lexicographical order.",
        ],
        "explanations": [
            "All 2^2 = 4 length-2 strings from 'ab' in sorted order are 'aa', 'ab', 'ba', 'bb'.",
            "For k = 0, there is 1 empty string: [''].",
            "With a single letter 'z' and k = 3, only ['zzz'] can be formed.",
        ],
        "time": "O(k * |chars|^k)",
        "space": "O(k)",
        "compare": "exact",
        "method": "kLengthStrings",
        "params": [("chars", "String"), ("k", "int")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        path: List[str] = []

        def dfs() -> None:
            if len(path) == k:
                res.append("".join(path))
                return
            for ch in chars:
                path.append(ch)
                dfs()
                path.pop()

        dfs()
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        StringBuilder path = new StringBuilder(k);
        dfs(chars, k, path, res);
        return res;""",
        "java_helpers": """    private void dfs(String chars, int k, StringBuilder path, List<String> res) {
        if (path.length() == k) {
            res.add(path.toString());
            return;
        }
        for (int i = 0; i < chars.length(); i++) {
            path.append(chars.charAt(i));
            dfs(chars, k, path, res);
            path.deleteCharAt(path.length() - 1);
        }
    }""",
        "brute": """        return ["".join(p) for p in itertools.product(chars, repeat=k)]""",
        "visible": [
            {"chars": "ab", "k": 2},
            {"chars": "abc", "k": 0},
            {"chars": "z", "k": 3},
        ],
        "hidden": [
            {"chars": "a", "k": 1},
            {"chars": "a", "k": 8},
            {"chars": "abc", "k": 1},
            {"chars": "ab", "k": 3},
            {"chars": "abc", "k": 3},
            {"chars": "abcd", "k": 3},
            {"chars": "abcdef", "k": 2},
            {"chars": "ab", "k": 8},
            {"chars": "abcdefghijklmnop", "k": 2},
        ],
    },
    # 62
    {
        "slug": "62-additive-number",
        "title": "Additive Number",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg", "Adobe"],
        "desc": (
            "An additive number is a string whose digits can be partitioned into an additive sequence of at "
            "least `3` non-negative integers where, except for the first two numbers, each subsequent number "
            "equals the sum of the two immediately preceding numbers. Numbers in the sequence cannot have "
            "leading zeros, except for the number `0` itself (so `'0'` is valid, while `'02'` is not). Given "
            "a string `num` containing only digits `'0'`-`'9'`, return `true` if it is an additive number, "
            "and `false` otherwise."
        ),
        "cons": [
            "1 <= num.length <= 35",
            "num consists only of digits '0'-'9'.",
        ],
        "hints": [
            "Once the first two numbers `num[0..i-1]` and `num[i..j-1]` are chosen, the entire remainder of the sequence is uniquely determined.",
            "Use arbitrary-precision integers (e.g., `BigInteger` in Java or native `int` in Python) so sums up to 35 digits never overflow, and stop early whenever `max(len1, len2) > remaining length`.",
        ],
        "explanations": [
            "'112358' splits as 1, 1, 2, 3, 5, 8 where every term after the first two is the sum of the previous two.",
            "'199100199' splits as 1, 99, 100, 199 (1 + 99 = 100, 99 + 100 = 199), so return true.",
            "'1023' cannot form a valid additive sequence without leading zeros (1 + 0 != 23 and 10 + 2 != 3), so return false.",
        ],
        "time": "O(n^3)",
        "space": "O(n)",
        "compare": "exact",
        "method": "isAdditiveNumber",
        "params": [("num", "String")],
        "ret": "boolean",
        "py": """        n = len(num)
        for i in range(1, n):
            if num[0] == "0" and i > 1:
                break
            a0 = int(num[:i])
            for j in range(i + 1, n):
                if num[i] == "0" and j - i > 1:
                    break
                if max(i, j - i) > n - j:
                    break
                a, b = a0, int(num[i:j])
                k = j
                while k < n:
                    nxt = str(a + b)
                    if not num.startswith(nxt, k):
                        break
                    k += len(nxt)
                    a, b = b, a + b
                if k == n:
                    return True
        return False""",
        "java": """        int n = num.length();
        for (int i = 1; i < n; i++) {
            if (num.charAt(0) == '0' && i > 1) {
                break;
            }
            BigInteger a0 = new BigInteger(num.substring(0, i));
            for (int j = i + 1; j < n; j++) {
                if (num.charAt(i) == '0' && j - i > 1) {
                    break;
                }
                if (Math.max(i, j - i) > n - j) {
                    break;
                }
                BigInteger a = a0;
                BigInteger b = new BigInteger(num.substring(i, j));
                int k = j;
                while (k < n) {
                    BigInteger sum = a.add(b);
                    String nxt = sum.toString();
                    if (!num.startsWith(nxt, k)) {
                        break;
                    }
                    k += nxt.length();
                    a = b;
                    b = sum;
                }
                if (k == n) {
                    return true;
                }
            }
        }
        return false;""",
        "brute": """        n = len(num)

        def dfs(idx: int, prev2: int, prev1: int, count: int) -> bool:
            if idx == n:
                return count >= 3
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                val = int(num[idx:end])
                if count < 2:
                    if dfs(end, prev1, val, count + 1):
                        return True
                else:
                    target = prev2 + prev1
                    if val == target:
                        if dfs(end, prev1, val, count + 1):
                            return True
                    elif val > target:
                        break
            return False

        return dfs(0, 0, 0, 0)""",
        "visible": [
            {"num": "112358"},
            {"num": "199100199"},
            {"num": "1023"},
        ],
        "hidden": [
            {"num": "0"},
            {"num": "12"},
            {"num": "000"},
            {"num": "011235"},
            {"num": "101"},
            {"num": "1203"},
            {"num": "199001200"},
            {"num": "11111111111011111111111"},
            {"num": "9999999999999999110000000000000000"},
        ],
    },
    # 63
    {
        "slug": "63-split-array-into-fibonacci-sequence",
        "title": "Split Array into Fibonacci Sequence",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Apple"],
        "desc": (
            "Given a string `num` consisting only of digits `'0'`-`'9'`, split `num` into a Fibonacci-like "
            "sequence of at least `3` non-negative 32-bit signed integers (`0 <= f[i] <= 2^31 - 1`) such "
            "that `f[i] + f[i + 1] == f[i + 2]` for every `0 <= i < f.length - 2`. Leading zeros are "
            "disallowed except for the single digit `'0'`. If multiple valid splits exist, return the "
            "lexicographically smallest sequence (comparing the first element, then the second element, and "
            "so on). If no valid split exists, return an empty list."
        ),
        "cons": [
            "1 <= num.length <= 200",
            "num consists only of digits '0'-'9'.",
        ],
        "hints": [
            "Because each integer is bounded by `2^31 - 1` (at most 10 digits) and has no leading zeros, trying first-element length `i` ascending and second-element length `j` ascending naturally explores candidate `(f[0], f[1])` pairs in strictly increasing lexicographical order.",
            "Once `(f[0], f[1])` are chosen, deterministically match `str(a + b)` across the remainder of `num`, rejecting any sum exceeding `2^31 - 1`; the first full match is guaranteed to be lexicographically smallest.",
        ],
        "explanations": [
            "'1101111' has two valid splits ([11, 0, 11, 11] and [110, 1, 111]); the lexicographically smallest is [11, 0, 11, 11].",
            "'112358130' cannot be split into a valid Fibonacci sequence ending in 0, so return [].",
            "'0123' cannot start with '01' due to the leading-zero rule, and 0 + 1 != 23, so return [].",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "compare": "exact",
        "method": "splitIntoFibonacci",
        "params": [("num", "String")],
        "ret": "List<Integer>",
        "py": """        n = len(num)
        MAX_INT = (1 << 31) - 1
        for i in range(1, min(11, n)):
            if num[0] == "0" and i > 1:
                break
            first = int(num[:i])
            if first > MAX_INT:
                break
            for j in range(i + 1, min(i + 11, n)):
                if num[i] == "0" and j - i > 1:
                    break
                second = int(num[i:j])
                if second > MAX_INT:
                    break
                seq = [first, second]
                k = j
                ok = True
                while k < n:
                    nxt_val = seq[-2] + seq[-1]
                    if nxt_val > MAX_INT:
                        ok = False
                        break
                    nxt_str = str(nxt_val)
                    if not num.startswith(nxt_str, k):
                        ok = False
                        break
                    seq.append(nxt_val)
                    k += len(nxt_str)
                if ok and len(seq) >= 3:
                    return seq
        return []""",
        "java": """        int n = num.length();
        for (int i = 1; i <= Math.min(10, n - 2); i++) {
            if (num.charAt(0) == '0' && i > 1) {
                break;
            }
            long first = Long.parseLong(num.substring(0, i));
            if (first > Integer.MAX_VALUE) {
                break;
            }
            for (int j = i + 1; j <= Math.min(i + 10, n - 1); j++) {
                if (num.charAt(i) == '0' && j - i > 1) {
                    break;
                }
                long second = Long.parseLong(num.substring(i, j));
                if (second > Integer.MAX_VALUE) {
                    break;
                }
                List<Integer> seq = new ArrayList<>();
                seq.add((int) first);
                seq.add((int) second);
                int k = j;
                boolean ok = true;
                while (k < n) {
                    long nxtVal = (long) seq.get(seq.size() - 2) + (long) seq.get(seq.size() - 1);
                    if (nxtVal > Integer.MAX_VALUE) {
                        ok = false;
                        break;
                    }
                    String nxtStr = Long.toString(nxtVal);
                    if (!num.startsWith(nxtStr, k)) {
                        ok = false;
                        break;
                    }
                    seq.add((int) nxtVal);
                    k += nxtStr.length();
                }
                if (ok && seq.size() >= 3) {
                    return seq;
                }
            }
        }
        return new ArrayList<>();""",
        "brute": """        n = len(num)
        MAX_INT = (1 << 31) - 1
        all_valid: List[List[int]] = []

        def dfs(idx: int, path: List[int]) -> None:
            if idx == n:
                if len(path) >= 3:
                    all_valid.append(path.copy())
                return
            for end in range(idx + 1, min(idx + 11, n + 1)):
                if num[idx] == "0" and end - idx > 1:
                    break
                val = int(num[idx:end])
                if val > MAX_INT:
                    break
                if len(path) < 2:
                    path.append(val)
                    dfs(end, path)
                    path.pop()
                else:
                    target = path[-2] + path[-1]
                    if val == target:
                        path.append(val)
                        dfs(end, path)
                        path.pop()
                    elif val > target:
                        break

        dfs(0, [])
        return min(all_valid) if all_valid else []""",
        "visible": [
            {"num": "1101111"},
            {"num": "112358130"},
            {"num": "0123"},
        ],
        "hidden": [
            {"num": "1"},
            {"num": "12"},
            {"num": "000"},
            {"num": "00000"},
            {"num": "123456579"},
            {"num": "214748364721474836422147483649"},
            {"num": "100000000011474836472147483647"},
            {"num": "112358132134558914423337761098715972584418167651094617711286574636875025121393196418317811514229832040"},
            {"num": "539834657215398346785398346991079669377161950407626991734534318677529701785098211336528511"},
        ],
    },
    # 64
    {
        "slug": "64-different-ways-to-add-parentheses",
        "title": "Different Ways to Add Parentheses",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given a string `expression` of non-negative integers and binary operators (`'+'`, `'-'`, `'*'`), "
            "return all possible results from computing every valid full parenthesization of `expression` "
            "(including duplicates if multiple parenthesizations yield the same value). You may return the "
            "results in any order."
        ),
        "cons": [
            "1 <= expression.length <= 20",
            "expression consists of digits and the operators '+', '-', and '*'.",
            "All integer values in the input expression are in the range [0, 99].",
            "expression contains at most 7 operators.",
        ],
        "hints": [
            "Splitting the expression at any operator `op` partitions it into a left sub-expression and a right sub-expression whose results combine pairwise via `op`.",
            "Memoize the list of results for each sub-expression slice `(l, r)` so overlapping sub-expressions are evaluated only once.",
        ],
        "explanations": [
            "For '2-1-1', ((2-1)-1) = 0 and (2-(1-1)) = 2, so return [0, 2].",
            "For '2*3-4*5', the 5 parenthesizations produce [-34, -14, -10, -10, 10].",
            "With no operators, '42' evaluates solely to [42].",
        ],
        "time": "O(n * C_m)",
        "space": "O(n * C_m)",
        "compare": "sorted",
        "method": "diffWaysToCompute",
        "params": [("expression", "String")],
        "ret": "List<Integer>",
        "py": """        memo: dict[str, List[int]] = {}

        def solve(expr: str) -> List[int]:
            if expr in memo:
                return memo[expr]
            res: List[int] = []
            for i, ch in enumerate(expr):
                if ch in "+-*":
                    left = solve(expr[:i])
                    right = solve(expr[i + 1 :])
                    for a in left:
                        for b in right:
                            if ch == "+":
                                res.append(a + b)
                            elif ch == "-":
                                res.append(a - b)
                            else:
                                res.append(a * b)
            if not res:
                res.append(int(expr))
            memo[expr] = res
            return res

        return solve(expression)""",
        "java": """        Map<String, List<Integer>> memo = new HashMap<>();
        return solve(expression, memo);""",
        "java_helpers": """    private List<Integer> solve(String expr, Map<String, List<Integer>> memo) {
        if (memo.containsKey(expr)) {
            return memo.get(expr);
        }
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < expr.length(); i++) {
            char ch = expr.charAt(i);
            if (ch == '+' || ch == '-' || ch == '*') {
                List<Integer> left = solve(expr.substring(0, i), memo);
                List<Integer> right = solve(expr.substring(i + 1), memo);
                for (int a : left) {
                    for (int b : right) {
                        if (ch == '+') {
                            res.add(a + b);
                        } else if (ch == '-') {
                            res.add(a - b);
                        } else {
                            res.add(a * b);
                        }
                    }
                }
            }
        }
        if (res.isEmpty()) {
            res.add(Integer.parseInt(expr));
        }
        memo.put(expr, res);
        return res;
    }""",
        "brute": """        nums = [int(x) for x in re.split(r"[+\\-*]", expression)]
        ops = [ch for ch in expression if ch in "+-*"]

        def dfs(l: int, r: int) -> List[int]:
            if l == r:
                return [nums[l]]
            out = []
            for mid in range(l, r):
                op = ops[mid]
                for a in dfs(l, mid):
                    for b in dfs(mid + 1, r):
                        if op == "+":
                            out.append(a + b)
                        elif op == "-":
                            out.append(a - b)
                        else:
                            out.append(a * b)
            return out

        return dfs(0, len(nums) - 1)""",
        "visible": [
            {"expression": "2-1-1"},
            {"expression": "2*3-4*5"},
            {"expression": "42"},
        ],
        "hidden": [
            {"expression": "0"},
            {"expression": "11+22"},
            {"expression": "1+1+1+1"},
            {"expression": "10-5-3-2"},
            {"expression": "0*5+3-1"},
            {"expression": "99-99*99"},
            {"expression": "1+2*3-4*5+6"},
            {"expression": "2-1*3+4-2*5-1"},
            {"expression": "3*2-1+4*2-3+5-2"},
        ],
    },
    # 65
    {
        "slug": "65-expression-add-operators",
        "title": "Expression Add Operators",
        "difficulty": "Hard",
        "subtopic": "Combinations",
        "companies": ["Meta", "Google", "Amazon", "Microsoft", "Uber"],
        "desc": (
            "Given a string `num` containing only digits `'0'`-`'9'` and an integer `target`, return all "
            "possible expressions obtained by inserting the binary operators `'+'`, `'-'`, and/or `'*'` "
            "between the digits of `num` so that the expression evaluates to `target` under standard "
            "operator precedence (`'*'` binds tighter than `'+'` and `'-'`). Operands in the returned "
            "expressions must not contain leading zeros (except the single digit `'0'`). Return the list "
            "of valid expressions in any order."
        ),
        "cons": [
            "1 <= num.length <= 9",
            "num consists only of digits '0'-'9'.",
            "-2^31 <= target <= 2^31 - 1",
        ],
        "hints": [
            "To handle multiplication precedence without re-parsing the expression, pass both the running `curVal` and the `lastTerm` (the signed product term added most recently).",
            "When applying `* val`, update the running value to `curVal - lastTerm + lastTerm * val` and set the new `lastTerm` to `lastTerm * val`; use 64-bit integers in Java to prevent intermediate overflow.",
        ],
        "explanations": [
            "Both '1+2+3' and '1*2*3' evaluate to 6.",
            "Both '2*3+2' and '2+3*2' evaluate to 8.",
            "No insertion of +, -, * into '345623749' produces 9191, so return [].",
        ],
        "time": "O(n * 4^n)",
        "space": "O(n)",
        "compare": "sorted",
        "method": "addOperators",
        "params": [("num", "String"), ("target", "int")],
        "ret": "List<String>",
        "py": """        n = len(num)
        res: List[str] = []

        def dfs(idx: int, cur_val: int, last_term: int, expr: List[str]) -> None:
            if idx == n:
                if cur_val == target:
                    res.append("".join(expr))
                return
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                piece = num[idx:end]
                val = int(piece)
                if idx == 0:
                    expr.append(piece)
                    dfs(end, val, val, expr)
                    expr.pop()
                else:
                    expr.append("+")
                    expr.append(piece)
                    dfs(end, cur_val + val, val, expr)
                    expr.pop()
                    expr.pop()

                    expr.append("-")
                    expr.append(piece)
                    dfs(end, cur_val - val, -val, expr)
                    expr.pop()
                    expr.pop()

                    expr.append("*")
                    expr.append(piece)
                    dfs(end, cur_val - last_term + last_term * val, last_term * val, expr)
                    expr.pop()
                    expr.pop()

        dfs(0, 0, 0, [])
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        StringBuilder expr = new StringBuilder();
        dfs(num, target, 0, 0L, 0L, expr, res);
        return res;""",
        "java_helpers": """    private void dfs(String num, int target, int idx, long curVal, long lastTerm, StringBuilder expr, List<String> res) {
        int n = num.length();
        if (idx == n) {
            if (curVal == target) {
                res.add(expr.toString());
            }
            return;
        }
        int baseLen = expr.length();
        long val = 0;
        for (int end = idx; end < n; end++) {
            if (end > idx && num.charAt(idx) == '0') {
                break;
            }
            val = val * 10 + (num.charAt(end) - '0');
            if (idx == 0) {
                expr.append(num, idx, end + 1);
                dfs(num, target, end + 1, val, val, expr, res);
                expr.setLength(baseLen);
            } else {
                expr.append('+').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal + val, val, expr, res);
                expr.setLength(baseLen);

                expr.append('-').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal - val, -val, expr, res);
                expr.setLength(baseLen);

                expr.append('*').append(num, idx, end + 1);
                dfs(num, target, end + 1, curVal - lastTerm + lastTerm * val, lastTerm * val, expr, res);
                expr.setLength(baseLen);
            }
        }
    }""",
        "brute": """        n = len(num)
        res = []

        def eval_tokens(nums: List[int], ops: List[str]) -> int:
            # Independent two-pass evaluator: collapse '*' first, then '+' and '-'
            vals = [nums[0]]
            add_ops = []
            for op, v in zip(ops, nums[1:]):
                if op == "*":
                    vals[-1] *= v
                else:
                    add_ops.append(op)
                    vals.append(v)
            total = vals[0]
            for op, v in zip(add_ops, vals[1:]):
                total = total + v if op == "+" else total - v
            return total

        def dfs(idx: int, nums: List[int], ops: List[str], parts: List[str]) -> None:
            if idx == n:
                if eval_tokens(nums, ops) == target:
                    res.append("".join(parts))
                return
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                piece = num[idx:end]
                v = int(piece)
                if idx == 0:
                    nums.append(v)
                    parts.append(piece)
                    dfs(end, nums, ops, parts)
                    nums.pop()
                    parts.pop()
                else:
                    for op in ("+", "-", "*"):
                        ops.append(op)
                        nums.append(v)
                        parts.append(op)
                        parts.append(piece)
                        dfs(end, nums, ops, parts)
                        ops.pop()
                        nums.pop()
                        parts.pop()
                        parts.pop()

        dfs(0, [], [], [])
        return res""",
        "visible": [
            {"num": "123", "target": 6},
            {"num": "232", "target": 8},
            {"num": "345623749", "target": 9191},
        ],
        "hidden": [
            {"num": "5", "target": 5},
            {"num": "5", "target": 4},
            {"num": "00", "target": 0},
            {"num": "105", "target": 5},
            {"num": "000", "target": 0},
            {"num": "1234", "target": 10},
            {"num": "214748364", "target": 214748364},
            {"num": "1234567", "target": 100},
            {"num": "12345678", "target": 50},
        ],
    },
    # 66
    {
        "slug": "66-count-integer-partitions-into-k-parts",
        "title": "Count Integer Partitions Into K Parts",
        "difficulty": "Easy",
        "subtopic": "Combinations",
        "companies": ["Google", "Amazon", "Goldman Sachs", "Microsoft", "Bloomberg"],
        "desc": (
            "Given two positive integers `n` and `k` (`1 <= k <= n`), return the number of ways to partition "
            "`n` into a sum of exactly `k` positive integers in non-decreasing order (`1 <= a_1 <= a_2 <= ... "
            "<= a_k` with `a_1 + a_2 + ... + a_k == n`)."
        ),
        "cons": [
            "1 <= k <= n <= 40",
        ],
        "hints": [
            "Every partition of `n` into `k` positive parts falls into one of two disjoint cases: either the smallest part is `1`, or every part is at least `2`.",
            "Removing one `1` gives `P(n - 1, k - 1)`, and subtracting `1` from all `k` parts gives `P(n - k, k)`, yielding the recurrence `P(n, k) = P(n - 1, k - 1) + P(n - k, k)`.",
        ],
        "explanations": [
            "7 into 3 parts: [1, 1, 5], [1, 2, 4], [1, 3, 3], and [2, 2, 3], giving 4 partitions.",
            "5 into 2 parts: [1, 4] and [2, 3], giving 2 partitions.",
            "Any n partitioned into n positive parts has only one way: [1, 1, ..., 1].",
        ],
        "time": "O(n * k)",
        "space": "O(n * k)",
        "compare": "exact",
        "method": "countPartitions",
        "params": [("n", "int"), ("k", "int")],
        "ret": "int",
        "py": """        dp = [[0] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 1
        for s in range(1, n + 1):
            for parts in range(1, min(s, k) + 1):
                dp[s][parts] = dp[s - 1][parts - 1] + dp[s - parts][parts]
        return dp[n][k]""",
        "java": """        int[][] dp = new int[n + 1][k + 1];
        dp[0][0] = 1;
        for (int s = 1; s <= n; s++) {
            int maxParts = Math.min(s, k);
            for (int parts = 1; parts <= maxParts; parts++) {
                dp[s][parts] = dp[s - 1][parts - 1] + dp[s - parts][parts];
            }
        }
        return dp[n][k];""",
        "brute": """        @lru_cache(maxsize=None)
        def dfs(rem: int, parts: int, min_val: int) -> int:
            if parts == 1:
                return 1 if rem >= min_val else 0
            ways = 0
            limit = rem // parts
            for v in range(min_val, limit + 1):
                ways += dfs(rem - v, parts - 1, v)
            return ways

        return dfs(n, k, 1)""",
        "visible": [
            {"n": 7, "k": 3},
            {"n": 5, "k": 2},
            {"n": 6, "k": 6},
        ],
        "hidden": [
            {"n": 1, "k": 1},
            {"n": 10, "k": 1},
            {"n": 10, "k": 4},
            {"n": 15, "k": 5},
            {"n": 20, "k": 6},
            {"n": 25, "k": 10},
            {"n": 30, "k": 8},
            {"n": 40, "k": 10},
            {"n": 40, "k": 20},
        ],
    },
    # 67
    {
        "slug": "67-gray-code",
        "title": "Gray Code",
        "difficulty": "Medium",
        "subtopic": "Combinations",
        "companies": ["Amazon", "Google", "Meta", "Microsoft", "Apple"],
        "desc": (
            "An `n`-bit Gray code sequence is a permutation of `0..2^n - 1` starting at `0` where every "
            "pair of adjacent integers (as well as the first and last integers) differs in exactly one bit. "
            "Given a positive integer `n`, return the standard binary-reflected `n`-bit Gray code `G(n)`, "
            "defined recursively by `G(1) = [0, 1]` and, for `n >= 2`, `G(n)` consists of `G(n - 1)` followed "
            "by `[x | (1 << (n - 1)) for x in reversed(G(n - 1))]`."
        ),
        "cons": [
            "1 <= n <= 12",
        ],
        "hints": [
            "Notice that reflecting `G(n - 1)` and setting bit `n - 1` preserves the single-bit difference at the seam and between the first and last entries.",
            "Equivalently, the `i`-th entry of the standard binary-reflected Gray code has the closed-form bitwise formula `i ^ (i >> 1)` for `0 <= i < 2^n`.",
        ],
        "explanations": [
            "For n = 1, G(1) = [0, 1].",
            "For n = 2, G(1) = [0, 1] followed by reversed [1, 0] with bit 1 set ([3, 2]) gives [0, 1, 3, 2].",
            "For n = 3, reflecting G(2) = [0, 1, 3, 2] with bit 2 set gives [0, 1, 3, 2, 6, 7, 5, 4].",
        ],
        "time": "O(2^n)",
        "space": "O(2^n)",
        "compare": "exact",
        "method": "grayCode",
        "params": [("n", "int")],
        "ret": "List<Integer>",
        "py": """        return [i ^ (i >> 1) for i in range(1 << n)]""",
        "java": """        int size = 1 << n;
        List<Integer> res = new ArrayList<>(size);
        for (int i = 0; i < size; i++) {
            res.add(i ^ (i >> 1));
        }
        return res;""",
        "brute": """        def build(bits: int) -> List[int]:
            if bits == 1:
                return [0, 1]
            prev = build(bits - 1)
            high = 1 << (bits - 1)
            return prev + [x | high for x in reversed(prev)]

        return build(n)""",
        "visible": [
            {"n": 1},
            {"n": 2},
            {"n": 3},
        ],
        "hidden": [
            {"n": 4},
            {"n": 5},
            {"n": 6},
            {"n": 7},
            {"n": 8},
            {"n": 9},
            {"n": 10},
            {"n": 11},
            {"n": 12},
        ],
    },
    # 68
    {
        "slug": "68-campus-bikes-assignment",
        "title": "Minimum Manhattan Distance Bike Assignment",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Uber", "Meta", "Microsoft"],
        "desc": (
            "On a 2D campus grid, you are given `workers` and `bikes`, where `workers[i] = [x_i, y_i]` is "
            "the position of the `i`-th worker and `bikes[j] = [bx_j, by_j]` is the position of the `j`-th "
            "bike (`workers.length <= bikes.length`). Assign one distinct bike to each worker so that the "
            "sum of Manhattan distances `|x_i - bx_j| + |y_i - by_j|` across all workers is minimized. Return "
            "that minimum total Manhattan distance."
        ),
        "cons": [
            "1 <= workers.length <= bikes.length <= 10",
            "workers[i].length == bikes[j].length == 2",
            "0 <= workers[i][0], workers[i][1], bikes[j][0], bikes[j][1] < 1000",
        ],
        "hints": [
            "Assign workers in index order `0, 1, ..., n - 1` and represent the set of already-assigned bikes as a bitmask of length `m`.",
            "Memoize `(workerIdx, bikeMask)` — or use bottom-up bitmask DP since `workerIdx == popcount(bikeMask)` — to solve in `O(m * 2^m)` time.",
        ],
        "explanations": [
            "Assign worker 0 (0,0) -> bike 0 (1,2) (dist 3) and worker 1 (2,1) -> bike 1 (3,3) (dist 3) for minimum total distance 6.",
            "Assign worker 0 (0,0) -> bike 0 (1,0) (dist 1), worker 1 (1,1) -> bike 1 (2,2) (dist 2), and worker 2 (2,0) -> bike 2 (2,1) (dist 1); total = 4.",
            "With 1 worker at (0,0) and 3 bikes, the closest bike at (2,1) has Manhattan distance 3.",
        ],
        "time": "O(m * 2^m)",
        "space": "O(2^m)",
        "compare": "exact",
        "method": "assignBikes",
        "params": [("workers", "int[][]"), ("bikes", "int[][]")],
        "ret": "int",
        "py": """        n = len(workers)
        m = len(bikes)
        dist = [
            [abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1]) for j in range(m)]
            for i in range(n)
        ]
        INF = 10**9
        dp = [INF] * (1 << m)
        dp[0] = 0
        ans = INF
        for mask in range(1 << m):
            w = mask.bit_count()
            if w > n or dp[mask] == INF:
                continue
            if w == n:
                if dp[mask] < ans:
                    ans = dp[mask]
                continue
            base = dp[mask]
            row = dist[w]
            for b in range(m):
                if not (mask & (1 << b)):
                    nmask = mask | (1 << b)
                    cand = base + row[b]
                    if cand < dp[nmask]:
                        dp[nmask] = cand
        return ans""",
        "java": """        int n = workers.length;
        int m = bikes.length;
        int[][] dist = new int[n][m];
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                dist[i][j] = Math.abs(workers[i][0] - bikes[j][0]) + Math.abs(workers[i][1] - bikes[j][1]);
            }
        }
        int size = 1 << m;
        int INF = 1_000_000_000;
        int[] dp = new int[size];
        Arrays.fill(dp, INF);
        dp[0] = 0;
        int ans = INF;
        for (int mask = 0; mask < size; mask++) {
            int w = Integer.bitCount(mask);
            if (w > n || dp[mask] == INF) {
                continue;
            }
            if (w == n) {
                if (dp[mask] < ans) {
                    ans = dp[mask];
                }
                continue;
            }
            int base = dp[mask];
            for (int b = 0; b < m; b++) {
                if ((mask & (1 << b)) == 0) {
                    int nmask = mask | (1 << b);
                    int cand = base + dist[w][b];
                    if (cand < dp[nmask]) {
                        dp[nmask] = cand;
                    }
                }
            }
        }
        return ans;""",
        "brute": """        n = len(workers)
        m = len(bikes)
        dist = [
            [abs(workers[i][0] - bikes[j][0]) + abs(workers[i][1] - bikes[j][1]) for j in range(m)]
            for i in range(n)
        ]
        # Branch-and-bound backtracking with optimistic suffix lower bound
        suffix_lb = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix_lb[i] = suffix_lb[i + 1] + min(dist[i])
        order = [sorted(range(m), key=lambda b, i=i: dist[i][b]) for i in range(n)]
        used = [False] * m
        best = [10**9]

        def dfs(w: int, cur: int) -> None:
            if cur + suffix_lb[w] >= best[0]:
                return
            if w == n:
                best[0] = cur
                return
            for b in order[w]:
                if not used[b]:
                    used[b] = True
                    dfs(w + 1, cur + dist[w][b])
                    used[b] = False

        dfs(0, 0)
        return best[0]""",
        "visible": [
            {"workers": [[0, 0], [2, 1]], "bikes": [[1, 2], [3, 3]]},
            {"workers": [[0, 0], [1, 1], [2, 0]], "bikes": [[1, 0], [2, 2], [2, 1]]},
            {"workers": [[0, 0]], "bikes": [[5, 5], [2, 1], [4, 0]]},
        ],
        "hidden": [
            {"workers": [[10, 20]], "bikes": [[10, 20]]},
            {"workers": [[0, 0], [0, 0]], "bikes": [[1, 0], [0, 1]]},
            {"workers": [[0, 0], [1, 0], [2, 0], [3, 0]], "bikes": [[3, 0], [2, 0], [1, 0], [0, 0]]},
            {"workers": [[0, 0], [999, 999]], "bikes": [[999, 0], [0, 999], [500, 500]]},
            {"workers": [[1, 1], [2, 2], [3, 3], [4, 4]], "bikes": [[5, 5], [6, 6], [1, 2], [2, 1], [3, 4], [4, 3]]},
            {"workers": _rng_points(6801, 5, 50), "bikes": _rng_points(6802, 7, 50)},
            {"workers": _rng_points(6803, 7, 200), "bikes": _rng_points(6804, 8, 200)},
            {"workers": _rng_points(6805, 8, 500), "bikes": _rng_points(6806, 10, 500)},
            {"workers": _rng_points(6807, 10, 999), "bikes": _rng_points(6808, 10, 999)},
        ],
    },
    # 69
    {
        "slug": "69-fair-distribution-of-cookies",
        "title": "Fair Distribution of Cookies",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Uber"],
        "desc": (
            "You are given an integer array `cookies`, where `cookies[i]` denotes the number of cookies in "
            "the `i`-th bag, and an integer `k` denoting the number of children to distribute all bags to. "
            "Every bag must be given intact to a single child (bags cannot be split). The unfairness of a "
            "distribution is the maximum total cookies received by any single child. Return the minimum "
            "possible unfairness across all distributions."
        ),
        "cons": [
            "2 <= cookies.length <= 8",
            "1 <= cookies[i] <= 10^5",
            "2 <= k <= cookies.length",
        ],
        "hints": [
            "Sort `cookies` in descending order so large bags prune high-load branches early.",
            "During backtracking, prune whenever `load[c] + cookies[i] >= best`, skip symmetric children with identical current loads, and ensure enough bags remain to give every currently empty child at least one bag.",
        ],
        "explanations": [
            "Give [8, 15, 8] (31) to child 1 and [10, 20] (30) to child 2 -> max is 31.",
            "With 3 children, [6, 1] = 7, [3, 2, 2] = 7, [4, 1, 2] = 7 gives minimum unfairness 7.",
            "When k equals cookies.length, each child takes one bag so the answer is max(cookies) = 100.",
        ],
        "time": "O(k^n)",
        "space": "O(n + k)",
        "compare": "exact",
        "method": "distributeCookies",
        "params": [("cookies", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        bags = sorted(cookies, reverse=True)
        n = len(bags)
        if k == n:
            return bags[0]
        loads = [0] * k
        best = [sum(bags)]

        def dfs(idx: int, zero_cnt: int) -> None:
            if n - idx < zero_cnt:
                return
            if idx == n:
                cur_max = max(loads)
                if cur_max < best[0]:
                    best[0] = cur_max
                return
            bag = bags[idx]
            seen = set()
            for c in range(k):
                if loads[c] in seen:
                    continue
                if loads[c] + bag >= best[0]:
                    continue
                seen.add(loads[c])
                was_zero = loads[c] == 0
                loads[c] += bag
                dfs(idx + 1, zero_cnt - (1 if was_zero else 0))
                loads[c] -= bag

        dfs(0, k)
        return best[0]""",
        "java": """        int n = cookies.length;
        int[] bags = Arrays.copyOf(cookies, n);
        Arrays.sort(bags);
        for (int l = 0, r = n - 1; l < r; l++, r--) {
            int tmp = bags[l];
            bags[l] = bags[r];
            bags[r] = tmp;
        }
        if (k == n) {
            return bags[0];
        }
        int total = 0;
        for (int b : bags) {
            total += b;
        }
        int[] loads = new int[k];
        int[] best = new int[]{total};
        dfs(bags, 0, k, loads, best);
        return best[0];""",
        "java_helpers": """    private void dfs(int[] bags, int idx, int zeroCnt, int[] loads, int[] best) {
        int n = bags.length;
        if (n - idx < zeroCnt) {
            return;
        }
        if (idx == n) {
            int curMax = 0;
            for (int l : loads) {
                if (l > curMax) {
                    curMax = l;
                }
            }
            if (curMax < best[0]) {
                best[0] = curMax;
            }
            return;
        }
        int bag = bags[idx];
        for (int c = 0; c < loads.length; c++) {
            boolean dup = false;
            for (int prev = 0; prev < c; prev++) {
                if (loads[prev] == loads[c]) {
                    dup = true;
                    break;
                }
            }
            if (dup || loads[c] + bag >= best[0]) {
                continue;
            }
            boolean wasZero = loads[c] == 0;
            loads[c] += bag;
            dfs(bags, idx + 1, zeroCnt - (wasZero ? 1 : 0), loads, best);
            loads[c] -= bag;
        }
    }""",
        "brute": """        n = len(cookies)
        size = 1 << n
        subset_sum = [0] * size
        for mask in range(1, size):
            lsb = mask & -mask
            subset_sum[mask] = subset_sum[mask ^ lsb] + cookies[lsb.bit_length() - 1]
        INF = 10**18
        dp = list(subset_sum)
        for _ in range(2, k + 1):
            ndp = [INF] * size
            for mask in range(size):
                sub = mask
                best = dp[mask]
                while sub:
                    cand = dp[mask ^ sub]
                    if subset_sum[sub] > cand:
                        cand = subset_sum[sub]
                    if cand < best:
                        best = cand
                    sub = (sub - 1) & mask
                ndp[mask] = best
            dp = ndp
        return dp[size - 1]""",
        "visible": [
            {"cookies": [8, 15, 10, 20, 8], "k": 2},
            {"cookies": [6, 1, 3, 2, 2, 4, 1, 2], "k": 3},
            {"cookies": [10, 100, 50], "k": 3},
        ],
        "hidden": [
            {"cookies": [5, 5], "k": 2},
            {"cookies": [1, 100000], "k": 2},
            {"cookies": [10, 10, 10, 10, 10], "k": 2},
            {"cookies": [100000, 100000, 100000, 100000, 100000, 100000, 100000, 100000], "k": 3},
            {"cookies": [15, 18, 19, 5, 6, 13, 15, 20], "k": 4},
            {"cookies": [1, 2, 4, 8, 16, 32, 64, 128], "k": 2},
            {"cookies": [7, 7, 7, 7, 7, 7, 7, 7], "k": 5},
            {"cookies": _rng_ints(6901, 8, 1, 50000), "k": 3},
            {"cookies": _rng_ints(6902, 8, 1000, 100000), "k": 4},
        ],
    },
    # 70
    {
        "slug": "70-find-minimum-time-to-finish-all-jobs",
        "title": "Find Minimum Time to Finish All Jobs",
        "difficulty": "Hard",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "You are given an integer array `jobs`, where `jobs[i]` is the amount of time required to "
            "complete the `i`-th job, and an integer `k` representing the number of workers. Each job must "
            "be assigned to exactly one worker, and a worker's working time is the sum of the durations of "
            "all jobs assigned to them. Return the minimum possible maximum working time of any worker "
            "across all valid assignments."
        ),
        "cons": [
            "1 <= k <= jobs.length <= 12",
            "1 <= jobs[i] <= 10^7",
        ],
        "hints": [
            "Binary search the answer `limit` in `[max(jobs), sum(jobs)]` and test whether all jobs can be packed into `k` workers with each worker's load `<= limit`.",
            "In the feasibility check, sort `jobs` descending and break symmetry: skip duplicate worker loads, and stop trying additional empty workers after placing the current job in one empty worker.",
        ],
        "explanations": [
            "Assign [3] to worker 1, [2] to worker 2, and [3] to worker 3 -> maximum working time is 3.",
            "Assign [1, 2, 8] (11) to worker 1 and [4, 7] (11) to worker 2 -> minimum max working time is 11.",
            "With 1 worker, all jobs go to that worker for total time 15.",
        ],
        "time": "O(log(sum) * k^n)",
        "space": "O(n + k)",
        "compare": "exact",
        "method": "minimumTimeRequired",
        "params": [("jobs", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        arr = sorted(jobs, reverse=True)
        n = len(arr)
        if k == 1:
            return sum(arr)
        if k == n:
            return arr[0]

        def can_finish(limit: int) -> bool:
            loads = [0] * k

            def dfs(idx: int) -> bool:
                if idx == n:
                    return True
                cur = arr[idx]
                for w in range(k):
                    if loads[w] + cur <= limit:
                        loads[w] += cur
                        if dfs(idx + 1):
                            return True
                        loads[w] -= cur
                    if loads[w] == 0 or loads[w] + cur == limit:
                        break
                return False

            return dfs(0)

        lo, hi = arr[0], sum(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_finish(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo""",
        "java": """        int n = jobs.length;
        int[] arr = Arrays.copyOf(jobs, n);
        Arrays.sort(arr);
        for (int l = 0, r = n - 1; l < r; l++, r--) {
            int tmp = arr[l];
            arr[l] = arr[r];
            arr[r] = tmp;
        }
        int sum = 0;
        for (int x : arr) {
            sum += x;
        }
        if (k == 1) {
            return sum;
        }
        if (k == n) {
            return arr[0];
        }
        int lo = arr[0], hi = sum;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            int[] loads = new int[k];
            if (canFinish(arr, 0, loads, mid)) {
                hi = mid;
            } else {
                lo = mid + 1;
            }
        }
        return lo;""",
        "java_helpers": """    private boolean canFinish(int[] arr, int idx, int[] loads, int limit) {
        if (idx == arr.length) {
            return true;
        }
        int cur = arr[idx];
        for (int w = 0; w < loads.length; w++) {
            if (loads[w] + cur <= limit) {
                loads[w] += cur;
                if (canFinish(arr, idx + 1, loads, limit)) {
                    return true;
                }
                loads[w] -= cur;
            }
            if (loads[w] == 0 || loads[w] + cur == limit) {
                break;
            }
        }
        return false;
    }""",
        "brute": """        n = len(jobs)
        if n <= 10:
            size = 1 << n
            subset_sum = [0] * size
            for mask in range(1, size):
                lsb = mask & -mask
                subset_sum[mask] = subset_sum[mask ^ lsb] + jobs[lsb.bit_length() - 1]
            INF = 10**18
            dp = list(subset_sum)
            for _ in range(2, k + 1):
                ndp = [INF] * size
                for mask in range(size):
                    sub = mask
                    best = dp[mask]
                    while sub:
                        cand = dp[mask ^ sub]
                        if subset_sum[sub] > cand:
                            cand = subset_sum[sub]
                        if cand < best:
                            best = cand
                        sub = (sub - 1) & mask
                    ndp[mask] = best
                dp = ndp
            return dp[size - 1]
        # Independent direct branch-and-bound DFS (no binary search) for n = 11..12
        arr = sorted(jobs, reverse=True)
        # Seed upper bound with greedy LPT assignment
        init_loads = [0] * k
        for x in arr:
            w = min(range(k), key=lambda i: init_loads[i])
            init_loads[w] += x
        best = [max(init_loads)]
        loads = [0] * k

        def dfs(idx: int, cur_max: int) -> None:
            if cur_max >= best[0]:
                return
            if idx == n:
                best[0] = cur_max
                return
            seen = set()
            x = arr[idx]
            for w in range(k):
                if loads[w] in seen:
                    continue
                seen.add(loads[w])
                if loads[w] + x >= best[0]:
                    continue
                loads[w] += x
                dfs(idx + 1, cur_max if cur_max >= loads[w] else loads[w])
                loads[w] -= x
                if loads[w] == 0:
                    break

        dfs(0, 0)
        return best[0]""",
        "visible": [
            {"jobs": [3, 2, 3], "k": 3},
            {"jobs": [1, 2, 4, 7, 8], "k": 2},
            {"jobs": [5, 4, 6], "k": 1},
        ],
        "hidden": [
            {"jobs": [10], "k": 1},
            {"jobs": [10000000, 10000000, 10000000], "k": 2},
            {"jobs": [5, 5, 4, 4, 4], "k": 2},
            {"jobs": [9899456, 8291115, 9477657, 9288480, 5146275, 7697968, 8573153, 3582365, 3758448, 9881935], "k": 4},
            {"jobs": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], "k": 5},
            {"jobs": [12, 13, 14, 17, 25], "k": 3},
            {"jobs": [254, 256, 256, 254, 251, 256, 254, 253, 255, 251, 251, 255], "k": 10},
            {"jobs": _rng_ints(7001, 11, 100, 10000), "k": 4},
            {"jobs": _rng_ints(7002, 12, 1000, 10000000), "k": 4},
        ],
    },
    # 71
    {
        "slug": "71-splitting-string-into-descending-consecutive-values",
        "title": "Splitting a String Into Descending Consecutive Values",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Apple"],
        "desc": (
            "Given a string `s` consisting only of digits `'0'`-`'9'`, determine whether `s` can be split "
            "into two or more non-empty contiguous substrings such that the numerical values of the "
            "substrings are strictly descending and every consecutive pair differs by exactly `1` "
            "(`val[i] - val[i + 1] == 1`). Leading zeros are allowed in substrings when computing their "
            "numerical values (for example, `'004'` has numerical value `4` and `'00'` has value `0`). "
            "Return `true` if such a split exists, and `false` otherwise."
        ),
        "cons": [
            "1 <= s.length <= 20",
            "s consists only of digits '0'-'9'.",
        ],
        "hints": [
            "Try every non-empty proper prefix `s[0..i-1]` as the first number, then recursively match `target = prev - 1` starting at index `i`.",
            "Because `s` can have up to 20 digits, use arbitrary-precision integers (such as `BigInteger` in Java) and break out of the inner loop as soon as the parsed substring value exceeds `target`.",
        ],
        "explanations": [
            "'1234' cannot be split into descending consecutive numbers, so return false.",
            "'050043' splits into '05' (5), '004' (4), '3' (3), which descend by 1 each step, so return true.",
            "'9080701' cannot be partitioned into consecutive descending numbers, so return false.",
        ],
        "time": "O(n^2)",
        "space": "O(n)",
        "compare": "exact",
        "method": "splitString",
        "params": [("s", "String")],
        "ret": "boolean",
        "py": """        n = len(s)

        def dfs(idx: int, target: int) -> bool:
            if idx == n:
                return True
            if target < 0:
                return False
            val = 0
            for j in range(idx, n):
                val = val * 10 + (ord(s[j]) - 48)
                if val == target and dfs(j + 1, target - 1):
                    return True
                if val > target:
                    break
            return False

        first = 0
        for i in range(n - 1):
            first = first * 10 + (ord(s[i]) - 48)
            if dfs(i + 1, first - 1):
                return True
        return False""",
        "java": """        int n = s.length();
        for (int i = 1; i < n; i++) {
            BigInteger first = new BigInteger(s.substring(0, i));
            if (dfs(s, i, first.subtract(BigInteger.ONE))) {
                return true;
            }
        }
        return false;""",
        "java_helpers": """    private boolean dfs(String s, int idx, BigInteger target) {
        int n = s.length();
        if (idx == n) {
            return true;
        }
        if (target.signum() < 0) {
            return false;
        }
        BigInteger val = BigInteger.ZERO;
        for (int j = idx; j < n; j++) {
            val = val.multiply(BigInteger.TEN).add(BigInteger.valueOf(s.charAt(j) - '0'));
            int cmp = val.compareTo(target);
            if (cmp == 0 && dfs(s, j + 1, target.subtract(BigInteger.ONE))) {
                return true;
            }
            if (cmp > 0) {
                break;
            }
        }
        return false;
    }""",
        "brute": """        # Independent deterministic prefix matcher after choosing the first number
        n = len(s)
        for i in range(1, n):
            cur = int(s[:i])
            pos = i
            while pos < n:
                target = cur - 1
                if target < 0:
                    break
                if target == 0:
                    if all(ch == "0" for ch in s[pos:]):
                        pos = n
                    break
                while pos < n and s[pos] == "0":
                    pos += 1
                t_str = str(target)
                if not s.startswith(t_str, pos):
                    break
                pos += len(t_str)
                cur = target
            if pos == n:
                return True
        return False""",
        "visible": [
            {"s": "1234"},
            {"s": "050043"},
            {"s": "9080701"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "00"},
            {"s": "10"},
            {"s": "1000"},
            {"s": "00000000000000000010"},
            {"s": "10009998"},
            {"s": "200100"},
            {"s": "99999999999999999999"},
            {"s": "1000000000999999999"},
        ],
    },
    # 72
    {
        "slug": "72-find-the-punishment-number-of-an-integer",
        "title": "Find the Punishment Number of an Integer",
        "difficulty": "Medium",
        "subtopic": "Constraint Pruning",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Goldman Sachs"],
        "desc": (
            "Given a positive integer `n`, return the punishment number of `n`, defined as the sum of "
            "`i * i` over all integers `1 <= i <= n` such that the decimal string representation of `i * i` "
            "can be partitioned into one or more contiguous substrings whose integer values sum to `i` "
            "(leading zeros in substrings are allowed, e.g. `'100'` -> `'10' + '0' = 10`)."
        ),
        "cons": [
            "1 <= n <= 1000",
        ],
        "hints": [
            "For each `i` from `1` to `n`, check recursively whether `str(i * i)` can be partitioned into pieces summing to `i`, pruning any branch once the running sum exceeds `i`.",
            "As a fast number-theoretic filter, any decimal partition preserves the value modulo `9`, so `i * i ≡ i (mod 9)`, meaning only `i % 9 == 0` or `i % 9 == 1` need to be tested.",
        ],
        "explanations": [
            "In 1..10, valid integers are 1 (1), 9 (81 -> 8+1=9), and 10 (100 -> 10+0=10); sum = 1 + 81 + 100 = 182.",
            "In 1..37, valid integers are 1, 9, 10, and 36 (1296 -> 1+29+6=36); sum = 1 + 81 + 100 + 1296 = 1478.",
            "For n = 1, only i = 1 is valid, giving 1 * 1 = 1.",
        ],
        "time": "O(n * 2^(log10(n^2)))",
        "space": "O(log10(n))",
        "compare": "exact",
        "method": "punishmentNumber",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        def can_partition(sq: int, target: int) -> bool:
            if sq < target or target < 0:
                return False
            if sq == target:
                return True
            p = 10
            while p <= sq:
                rem = sq % p
                if rem <= target and can_partition(sq // p, target - rem):
                    return True
                p *= 10
            return False

        total = 0
        for i in range(1, n + 1):
            r = i % 9
            if (r == 0 or r == 1) and can_partition(i * i, i):
                total += i * i
        return total""",
        "java": """        int total = 0;
        for (int i = 1; i <= n; i++) {
            int r = i % 9;
            if ((r == 0 || r == 1) && canPartition(i * i, i)) {
                total += i * i;
            }
        }
        return total;""",
        "java_helpers": """    private boolean canPartition(int sq, int target) {
        if (sq < target || target < 0) {
            return false;
        }
        if (sq == target) {
            return true;
        }
        for (int p = 10; p <= sq; p *= 10) {
            int rem = sq % p;
            if (rem <= target && canPartition(sq / p, target - rem)) {
                return true;
            }
        }
        return false;
    }""",
        "brute": """        total = 0
        for i in range(1, n + 1):
            s = str(i * i)
            L = len(s)
            ok = False
            for mask in range(1 << (L - 1)):
                part_sum = 0
                cur = int(s[0])
                for b in range(L - 1):
                    if (mask >> b) & 1:
                        part_sum += cur
                        cur = int(s[b + 1])
                    else:
                        cur = cur * 10 + int(s[b + 1])
                part_sum += cur
                if part_sum == i:
                    ok = True
                    break
            if ok:
                total += i * i
        return total""",
        "visible": [
            {"n": 10},
            {"n": 37},
            {"n": 1},
        ],
        "hidden": [
            {"n": 8},
            {"n": 9},
            {"n": 36},
            {"n": 45},
            {"n": 100},
            {"n": 250},
            {"n": 500},
            {"n": 750},
            {"n": 1000},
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

    print(f"Generated {len(TASKS)} recursion-backtracking problems (45-72) cleanly.")


if __name__ == "__main__":
    main()
