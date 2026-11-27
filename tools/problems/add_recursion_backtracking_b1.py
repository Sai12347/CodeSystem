#!/usr/bin/env python3
"""Generate recursion-backtracking problems 17-44 (Batch 1: Subsets & Permutations) for AlgoPlay."""
from __future__ import annotations

import json
import math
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


def _rng_ints(seed: int, n: int, lo: int, hi: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(lo, hi) for _ in range(n)]


def _rng_bin_matrix(seed: int, m: int, n: int, p_one: float = 0.45) -> list[list[int]]:
    r = random.Random(seed)
    return [[1 if r.random() < p_one else 0 for _ in range(n)] for _ in range(m)]


def _rng_archery(seed: int, num_arrows: int) -> dict:
    r = random.Random(seed)
    weights = [r.randint(0, 20) for _ in range(12)]
    if sum(weights) == 0:
        weights[0] = 1
    total_w = sum(weights)
    alice = [int(num_arrows * w / total_w) for w in weights]
    rem = num_arrows - sum(alice)
    for _ in range(rem):
        alice[r.randrange(12)] += 1
    return {"numArrows": num_arrows, "aliceArrows": alice}


def _rng_str(seed: int, n: int, alphabet: str) -> str:
    r = random.Random(seed)
    return "".join(r.choice(alphabet) for _ in range(n))


TASKS: list[dict] = [
    # 17
    {
        "slug": "17-all-subset-sums-sorted",
        "title": "All Subset Sums Sorted",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Google", "Microsoft", "Adobe"],
        "desc": "Given an integer array `nums` of length `n` (elements may be positive, negative, zero, or duplicated), return an integer array containing the sums of all `2^n` index-subsets of `nums` (including the empty subset with sum `0`), sorted in non-decreasing order. Duplicate sums arising from distinct subsets must be preserved according to their multiplicity.",
        "cons": [
            "1 <= nums.length <= 12",
            "-10^4 <= nums[i] <= 10^4",
        ],
        "hints": [
            "Each element in `nums` can either be excluded (leaving existing subset sums unchanged) or included (shifting every existing subset sum by `nums[i]`).",
            "If the current list of subset sums is already sorted, adding `nums[i]` to every element produces a second sorted list; merging the two sorted lists takes linear time in their size, giving `O(2^n)` overall without an extra sorting factor.",
        ],
        "explanations": [
            "The 4 subsets of [2, 3] are [], [2], [3], and [2, 3], with sorted sums [0, 2, 3, 5].",
            "The 8 subsets of [1, -1, 2] have sums -1, 0, 0, 1, 1, 2, 2, 3 in non-decreasing order.",
            "All 4 subsets of [0, 0] sum to 0, so return [0, 0, 0, 0].",
        ],
        "time": "O(2^n)",
        "space": "O(2^n)",
        "method": "subsetSumsSorted",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        res = [0]
        for x in nums:
            merged: List[int] = []
            i = j = 0
            m = len(res)
            while i < m and j < m:
                a = res[i]
                b = res[j] + x
                if a <= b:
                    merged.append(a)
                    i += 1
                else:
                    merged.append(b)
                    j += 1
            while i < m:
                merged.append(res[i])
                i += 1
            while j < m:
                merged.append(res[j] + x)
                j += 1
            res = merged
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[1 << n];
        int[] tmp = new int[1 << n];
        int size = 1;
        res[0] = 0;
        for (int x : nums) {
            int i = 0, j = 0, k = 0;
            while (i < size && j < size) {
                int a = res[i];
                int b = res[j] + x;
                if (a <= b) {
                    tmp[k++] = a;
                    i++;
                } else {
                    tmp[k++] = b;
                    j++;
                }
            }
            while (i < size) tmp[k++] = res[i++];
            while (j < size) tmp[k++] = res[j++] + x;
            int[] swap = res;
            res = tmp;
            tmp = swap;
            size <<= 1;
        }
        return res;""",
        "brute": """        sums: List[int] = []

        def dfs(idx: int, cur: int) -> None:
            if idx == len(nums):
                sums.append(cur)
                return
            dfs(idx + 1, cur)
            dfs(idx + 1, cur + nums[idx])

        dfs(0, 0)
        sums.sort()
        return sums""",
        "visible": [
            {"nums": [2, 3]},
            {"nums": [1, -1, 2]},
            {"nums": [0, 0]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [-7]},
            {"nums": [0]},
            {"nums": [1, 2, 4, 8]},
            {"nums": [-3, -3, -3]},
            {"nums": [-10000, 10000, -10000, 10000]},
            {"nums": [3, 1, 2, -2, -1]},
            {"nums": _rng_ints(1701, 9, -100, 100)},
            {"nums": _rng_ints(1702, 11, -10000, 10000)},
        ],
    },
    # 18
    {
        "slug": "18-count-size-k-subsets-with-target-sum",
        "title": "Count Size-K Subsets With Target Sum",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Microsoft", "Bloomberg", "Uber"],
        "desc": "Given an integer array `nums` (which may contain negative numbers, zeros, or duplicates), an integer `k`, and an integer `target`, return the number of index-subsets of `nums` of exact size `k` whose elements sum to `target`. Two subsets are counted separately if they choose different sets of indices, even when their element values are equal. When `k == 0`, the empty subset has sum `0`.",
        "cons": [
            "1 <= nums.length <= 18",
            "0 <= k <= nums.length",
            "-10^4 <= nums[i] <= 10^4",
            "-2 * 10^5 <= target <= 2 * 10^5",
        ],
        "hints": [
            "Sort `nums` in non-decreasing order and precompute prefix sums so you can find the minimum and maximum possible sums of any `need` remaining elements in `O(1)` time.",
            "Prune any recursive branch where fewer than `need` elements remain or where `target - currentSum` falls outside `[minPossible, maxPossible]`.",
        ],
        "explanations": [
            "The size-2 subsets of [1, 2, 3, 4] summing to 5 are [1, 4] and [2, 3], giving 2.",
            "With [2, 2, 2], all C(3, 2) = 3 pairs of distinct indices sum to 4.",
            "With k = 0 and target = 0, only the empty subset qualifies, returning 1.",
        ],
        "time": "O(C(n, k))",
        "space": "O(n)",
        "method": "countSizeKSubsets",
        "params": [("nums", "int[]"), ("k", "int"), ("target", "int")],
        "ret": "int",
        "py": """        arr = sorted(nums)
        n = len(arr)
        pref = [0] * (n + 1)
        for i, v in enumerate(arr):
            pref[i + 1] = pref[i] + v

        def dfs(idx: int, need: int, rem: int) -> int:
            if need == 0:
                return 1 if rem == 0 else 0
            if n - idx < need:
                return 0
            lo = pref[idx + need] - pref[idx]
            hi = pref[n] - pref[n - need]
            if rem < lo or rem > hi:
                return 0
            return dfs(idx + 1, need - 1, rem - arr[idx]) + dfs(idx + 1, need, rem)

        return dfs(0, k, target)""",
        "java": """        int n = nums.length;
        int[] arr = Arrays.copyOf(nums, n);
        Arrays.sort(arr);
        int[] pref = new int[n + 1];
        for (int i = 0; i < n; i++) pref[i + 1] = pref[i] + arr[i];
        return dfs(arr, pref, 0, k, target);""",
        "java_helpers": """    private int dfs(int[] arr, int[] pref, int idx, int need, int rem) {
        if (need == 0) return rem == 0 ? 1 : 0;
        int n = arr.length;
        if (n - idx < need) return 0;
        int lo = pref[idx + need] - pref[idx];
        int hi = pref[n] - pref[n - need];
        if (rem < lo || rem > hi) return 0;
        return dfs(arr, pref, idx + 1, need - 1, rem - arr[idx])
             + dfs(arr, pref, idx + 1, need, rem);
    }""",
        "brute": """        return sum(1 for comb in itertools.combinations(nums, k) if sum(comb) == target)""",
        "visible": [
            {"nums": [1, 2, 3, 4], "k": 2, "target": 5},
            {"nums": [2, 2, 2], "k": 2, "target": 4},
            {"nums": [5, -2, 3], "k": 0, "target": 0},
        ],
        "hidden": [
            {"nums": [5], "k": 1, "target": 5},
            {"nums": [5], "k": 1, "target": 4},
            {"nums": [5, 1, 2], "k": 0, "target": 1},
            {"nums": [-3, -1, 0, 1, 3], "k": 3, "target": 0},
            {"nums": [0, 0, 0, 0, 0, 0], "k": 3, "target": 0},
            {"nums": [10, 20, 30, 40], "k": 4, "target": 100},
            {"nums": [1, 2, 3, 4, 5], "k": 3, "target": 100},
            {"nums": _rng_ints(1801, 15, -5, 5), "k": 6, "target": 0},
            {"nums": _rng_ints(1802, 18, -10, 10), "k": 9, "target": 5},
        ],
    },
    # 19
    {
        "slug": "19-maximum-length-concatenated-string-unique-chars",
        "title": "Maximum Length of a Concatenated String with Unique Characters",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 1239,
        "companies": ["Microsoft", "Amazon", "Google", "Meta"],
        "desc": "You are given an array of strings `arr`. A string `s` is formed by the concatenation of a subsequence of `arr` that has all unique lowercase English characters. Return the maximum possible length of `s`. A subsequence is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements. If no non-empty string with all unique characters can be formed, return `0`.",
        "cons": [
            "1 <= arr.length <= 16",
            "1 <= arr[i].length <= 26",
            "arr[i] contains only lowercase English letters.",
        ],
        "hints": [
            "Discard any string in `arr` that already contains duplicate characters, and represent each remaining string as a 26-bit integer bitmask.",
            "Backtrack over the valid masks: you can combine two masks if `(curMask & nextMask) == 0`, and you can prune whenever `curLen + remainingSuffixLen <= best`.",
        ],
        "explanations": [
            "Valid unique-character concatenations include \"un\"+\"iq\" = \"uniq\" and \"iq\"+\"ue\" = \"ique\", both of length 4.",
            "\"cha\"+\"ers\" = \"chaers\" and \"r\"+\"act\"+\"ers\" = \"racters\" each have length 6.",
            "The single string already contains all 26 distinct lowercase letters, so the maximum length is 26.",
        ],
        "time": "O(2^n)",
        "space": "O(n)",
        "method": "maxLength",
        "params": [("arr", "List<String>")],
        "ret": "int",
        "py": """        masks: List[int] = []
        lens: List[int] = []
        for s in arr:
            m = 0
            ok = True
            for ch in s:
                bit = 1 << (ord(ch) - 97)
                if m & bit:
                    ok = False
                    break
                m |= bit
            if ok:
                masks.append(m)
                lens.append(len(s))

        k = len(masks)
        suf = [0] * (k + 1)
        for i in range(k - 1, -1, -1):
            suf[i] = suf[i + 1] + lens[i]

        best = 0

        def dfs(idx: int, cur_mask: int, cur_len: int) -> None:
            nonlocal best
            if cur_len > best:
                best = cur_len
            if idx == k or cur_len + suf[idx] <= best or best == 26:
                return
            if (cur_mask & masks[idx]) == 0:
                dfs(idx + 1, cur_mask | masks[idx], cur_len + lens[idx])
            dfs(idx + 1, cur_mask, cur_len)

        dfs(0, 0, 0)
        return best""",
        "java": """        int[] masks = new int[arr.size()];
        int[] lens = new int[arr.size()];
        int k = 0;
        for (String s : arr) {
            int m = 0;
            boolean ok = true;
            for (int i = 0; i < s.length(); i++) {
                int bit = 1 << (s.charAt(i) - 'a');
                if ((m & bit) != 0) {
                    ok = false;
                    break;
                }
                m |= bit;
            }
            if (ok) {
                masks[k] = m;
                lens[k] = s.length();
                k++;
            }
        }
        int[] suf = new int[k + 1];
        for (int i = k - 1; i >= 0; i--) suf[i] = suf[i + 1] + lens[i];
        int[] best = new int[1];
        dfs(masks, lens, suf, k, 0, 0, 0, best);
        return best[0];""",
        "java_helpers": """    private void dfs(int[] masks, int[] lens, int[] suf, int k, int idx, int curMask, int curLen, int[] best) {
        if (curLen > best[0]) best[0] = curLen;
        if (idx == k || curLen + suf[idx] <= best[0] || best[0] == 26) return;
        if ((curMask & masks[idx]) == 0) {
            dfs(masks, lens, suf, k, idx + 1, curMask | masks[idx], curLen + lens[idx], best);
        }
        dfs(masks, lens, suf, k, idx + 1, curMask, curLen, best);
    }""",
        "brute": """        n = len(arr)
        best = 0
        for mask in range(1, 1 << n):
            parts = [arr[i] for i in range(n) if (mask >> i) & 1]
            s = "".join(parts)
            if len(s) == len(set(s)) and len(s) > best:
                best = len(s)
        return best""",
        "visible": [
            {"arr": ["un", "iq", "ue"]},
            {"arr": ["cha", "r", "act", "ers"]},
            {"arr": ["abcdefghijklmnopqrstuvwxyz"]},
        ],
        "hidden": [
            {"arr": ["aa", "bb"]},
            {"arr": ["a"]},
            {"arr": ["a", "b", "c", "d", "e"]},
            {"arr": ["ab", "ba", "cd", "dc", "ef", "fe"]},
            {"arr": ["abc", "def", "abc", "gh", "ij"]},
            {"arr": ["yy", "bkhwmpbiisbldzknpm"]},
            {"arr": ["jnfbyktlrqumowxd", "mvhgcpxnjzrdei"]},
            {"arr": ["ab", "cd", "ef", "gh", "ij", "kl", "mn", "op", "qr", "st", "uv", "wx", "yz", "ae"]},
            {"arr": ["a", "bc", "de", "fg", "hi", "jk", "lm", "no", "pq", "rs", "tu", "vw", "xy", "z", "ab", "cd"]},
        ],
    },
    # 20
    {
        "slug": "20-non-decreasing-subsequences",
        "title": "Non-decreasing Subsequences",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 491,
        "companies": ["Google", "Meta", "Amazon", "Adobe"],
        "desc": "Given an integer array `nums`, return all the distinct non-decreasing subsequences of `nums` that have at least two elements. A subsequence is non-decreasing if every element is greater than or equal to the preceding element. You may return the subsequences in any order, but the elements inside each subsequence must remain in their original relative order and no duplicate subsequences may appear.",
        "cons": [
            "1 <= nums.length <= 15",
            "-100 <= nums[i] <= 100",
        ],
        "hints": [
            "Unlike standard subset deduplication, you cannot sort `nums` because subsequences must preserve the original index order.",
            "At each recursion depth, maintain a local hash set `used` of values already chosen for that position so identical branches are never explored twice.",
        ],
        "explanations": [
            "All 8 distinct non-decreasing subsequences of length >= 2 are [4,6], [4,6,7], [4,6,7,7], [4,7], [4,7,7], [6,7], [6,7,7], and [7,7].",
            "Only [4, 4] has length >= 2 and is non-decreasing.",
            "The array is strictly decreasing, so no non-decreasing subsequence of length >= 2 exists.",
        ],
        "time": "O(n * 2^n)",
        "space": "O(n)",
        "compare": "sorted",
        "method": "findSubsequences",
        "params": [("nums", "int[]")],
        "ret": "List<List<Integer>>",
        "py": """        res: List[List[int]] = []
        path: List[int] = []
        n = len(nums)

        def dfs(start: int) -> None:
            if len(path) >= 2:
                res.append(path.copy())
            used: set[int] = set()
            for i in range(start, n):
                v = nums[i]
                if v in used:
                    continue
                if path and v < path[-1]:
                    continue
                used.add(v)
                path.append(v)
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res""",
        "java": """        List<List<Integer>> res = new ArrayList<>();
        List<Integer> path = new ArrayList<>();
        dfs(nums, 0, path, res);
        return res;""",
        "java_helpers": """    private void dfs(int[] nums, int start, List<Integer> path, List<List<Integer>> res) {
        if (path.size() >= 2) {
            res.add(new ArrayList<>(path));
        }
        Set<Integer> used = new HashSet<>();
        for (int i = start; i < nums.length; i++) {
            int v = nums[i];
            if (used.contains(v)) continue;
            if (!path.isEmpty() && v < path.get(path.size() - 1)) continue;
            used.add(v);
            path.add(v);
            dfs(nums, i + 1, path, res);
            path.remove(path.size() - 1);
        }
    }""",
        "brute": """        n = len(nums)
        seen: set[tuple[int, ...]] = set()
        for mask in range(1, 1 << n):
            sub = [nums[i] for i in range(n) if (mask >> i) & 1]
            if len(sub) >= 2 and all(sub[i] <= sub[i + 1] for i in range(len(sub) - 1)):
                seen.add(tuple(sub))
        return [list(t) for t in sorted(seen)]""",
        "visible": [
            {"nums": [4, 6, 7, 7]},
            {"nums": [4, 4, 3, 2, 1]},
            {"nums": [5, 4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [2, 1]},
            {"nums": [1, 2]},
            {"nums": [-5, -5, -5, -5]},
            {"nums": [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0, -10, -20, -30, -40]},
            {"nums": [7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7, 7]},
            {"nums": [1, 2, 1, 2, 1, 2]},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8]},
            {"nums": [10, 3, 7, 3, 5, 8, 2, 6, 6, 9, 1, 4]},
        ],
    },
    # 21
    {
        "slug": "21-the-number-of-beautiful-subsets",
        "title": "The Number of Beautiful Subsets",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 2597,
        "companies": ["Amazon", "Google", "Meta", "Uber"],
        "desc": "You are given an array `nums` of positive integers and a positive integer `k`. A subset of `nums` is called beautiful if it does not contain two integers with an absolute difference equal to `k`. Return the number of non-empty beautiful subsets of `nums`. Subsets choosing different sets of indices are counted separately even if they contain equal values.",
        "cons": [
            "1 <= nums.length <= 18",
            "1 <= nums[i] <= 1000",
            "1 <= k <= 1000",
        ],
        "hints": [
            "Two numbers can only conflict (differ by `k`) if they have the same remainder modulo `k`, so subsets chosen from different residue classes modulo `k` are completely independent.",
            "Within each residue class, sort the distinct values and run House Robber DP: choosing at least one copy of a value with frequency `c` gives `2^c - 1` ways, and multiply the totals across all residue classes before subtracting 1 for the empty subset.",
        ],
        "explanations": [
            "The beautiful subsets of [2, 4, 6] with k = 2 are [2], [4], [6], and [2, 6] (total 4).",
            "A single-element array [1] has only 1 non-empty subset, which is vacuously beautiful.",
            "For [1, 1, 2, 3] with k = 1, valid subsets avoid taking 2 alongside 1 or 3: [1] (x2), [1,1], [2], [3], [1,3] (x2), and [1,1,3], giving 8.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "beautifulSubsets",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        groups: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
        for x in nums:
            groups[x % k][x] += 1

        total = 1
        for bucket in groups.values():
            keys = sorted(bucket)
            skip = 1
            take = 0
            prev = None
            for v in keys:
                ways = (1 << bucket[v]) - 1
                prev_total = skip + take
                if prev is not None and v - prev == k:
                    new_take = skip * ways
                else:
                    new_take = prev_total * ways
                skip = prev_total
                take = new_take
                prev = v
            total *= skip + take
        return total - 1""",
        "java": """        Map<Integer, TreeMap<Integer, Integer>> groups = new HashMap<>();
        for (int x : nums) {
            groups.computeIfAbsent(x % k, r -> new TreeMap<>())
                  .merge(x, 1, Integer::sum);
        }
        int total = 1;
        for (TreeMap<Integer, Integer> bucket : groups.values()) {
            int skip = 1, take = 0;
            Integer prev = null;
            for (Map.Entry<Integer, Integer> e : bucket.entrySet()) {
                int v = e.getKey();
                int ways = (1 << e.getValue()) - 1;
                int prevTotal = skip + take;
                int newTake = (prev != null && v - prev == k) ? skip * ways : prevTotal * ways;
                skip = prevTotal;
                take = newTake;
                prev = v;
            }
            total *= (skip + take);
        }
        return total - 1;""",
        "brute": """        arr = sorted(nums)
        n = len(arr)
        freq: dict[int, int] = defaultdict(int)

        def dfs(idx: int) -> int:
            if idx == n:
                return 1
            res = dfs(idx + 1)
            v = arr[idx]
            if freq[v - k] == 0:
                freq[v] += 1
                res += dfs(idx + 1)
                freq[v] -= 1
            return res

        return dfs(0) - 1""",
        "visible": [
            {"nums": [2, 4, 6], "k": 2},
            {"nums": [1], "k": 1},
            {"nums": [1, 1, 2, 3], "k": 1},
        ],
        "hidden": [
            {"nums": [5, 5, 5, 5], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 10},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 1},
            {"nums": [10, 4, 5, 7, 2, 1], "k": 3},
            {"nums": [4, 2, 5, 9, 10, 3], "k": 1},
            {"nums": [1000, 500, 1000, 500, 1], "k": 500},
            {"nums": [1, 3, 5, 7, 2, 4, 6, 8], "k": 2},
            {"nums": _rng_ints(2101, 15, 1, 12), "k": 2},
            {"nums": _rng_ints(2102, 18, 1, 15), "k": 3},
        ],
    },
    # 22
    {
        "slug": "22-maximum-score-words-formed-by-letters",
        "title": "Maximum Score Words Formed by Letters",
        "difficulty": "Hard",
        "subtopic": "Subsets",
        "leetcode": 1255,
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "Given a list of `words`, an array of single lowercase characters `letters` (which may contain duplicates), and an integer array `score` of length 26 (where `score[0]` is the score of `'a'` through `score[25]` for `'z'`), return the maximum score of any valid subset of `words` formed using the given `letters`. Each word in `words` may be used at most once, each letter in `letters` may be used at most once, and unused letters do not affect the score.",
        "cons": [
            "1 <= words.length <= 14",
            "1 <= words[i].length <= 15",
            "1 <= letters.length <= 100",
            "score.length == 26",
            "0 <= score[i] <= 10",
            "words[i] and letters[j] contain only lowercase English letters.",
        ],
        "hints": [
            "Precompute each word's 26-letter frequency vector and total score, along with the remaining available count of each letter.",
            "Backtrack over the words trying to include or skip each word, pruning branches where `currentScore + suffixMaxScore <= bestScore`.",
        ],
        "explanations": [
            "Forming \"dad\" (score 13) and \"good\" (score 10) uses available letters for a maximum score of 23.",
            "Forming \"xxxz\", \"ax\", and \"bx\" yields 14 + 5 + 8 = 27, whereas \"baa\" gives less.",
            "None of the words can be formed from the available letters, so return 0.",
        ],
        "time": "O(2^n * 26)",
        "space": "O(n * 26)",
        "method": "maxScoreWords",
        "params": [("words", "String[]"), ("letters", "char[]"), ("score", "int[]")],
        "ret": "int",
        "py": """        avail = [0] * 26
        for ch in letters:
            avail[ord(ch) - 97] += 1

        w_cnt: List[List[int]] = []
        w_val: List[int] = []
        for w in words:
            cnt = [0] * 26
            val = 0
            ok = True
            for ch in w:
                idx = ord(ch) - 97
                cnt[idx] += 1
                if cnt[idx] > avail[idx]:
                    ok = False
                    break
                val += score[idx]
            if ok and val > 0:
                w_cnt.append(cnt)
                w_val.append(val)

        m = len(w_val)
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = suf[i + 1] + w_val[i]

        best = 0

        def dfs(idx: int, cur: int) -> None:
            nonlocal best
            if cur > best:
                best = cur
            if idx == m or cur + suf[idx] <= best:
                return
            cnt = w_cnt[idx]
            can = True
            for c in range(26):
                if cnt[c] > avail[c]:
                    can = False
                    break
            if can:
                for c in range(26):
                    avail[c] -= cnt[c]
                dfs(idx + 1, cur + w_val[idx])
                for c in range(26):
                    avail[c] += cnt[c]
            dfs(idx + 1, cur)

        dfs(0, 0)
        return best""",
        "java": """        int[] avail = new int[26];
        for (char ch : letters) avail[ch - 'a']++;
        int n = words.length;
        int[][] wCnt = new int[n][26];
        int[] wVal = new int[n];
        int m = 0;
        for (String w : words) {
            int[] cnt = new int[26];
            int val = 0;
            boolean ok = true;
            for (int i = 0; i < w.length(); i++) {
                int c = w.charAt(i) - 'a';
                cnt[c]++;
                if (cnt[c] > avail[c]) {
                    ok = false;
                    break;
                }
                val += score[c];
            }
            if (ok && val > 0) {
                wCnt[m] = cnt;
                wVal[m] = val;
                m++;
            }
        }
        int[] suf = new int[m + 1];
        for (int i = m - 1; i >= 0; i--) suf[i] = suf[i + 1] + wVal[i];
        int[] best = new int[1];
        dfs(wCnt, wVal, suf, avail, m, 0, 0, best);
        return best[0];""",
        "java_helpers": """    private void dfs(int[][] wCnt, int[] wVal, int[] suf, int[] avail, int m, int idx, int cur, int[] best) {
        if (cur > best[0]) best[0] = cur;
        if (idx == m || cur + suf[idx] <= best[0]) return;
        int[] cnt = wCnt[idx];
        boolean can = true;
        for (int c = 0; c < 26; c++) {
            if (cnt[c] > avail[c]) {
                can = false;
                break;
            }
        }
        if (can) {
            for (int c = 0; c < 26; c++) avail[c] -= cnt[c];
            dfs(wCnt, wVal, suf, avail, m, idx + 1, cur + wVal[idx], best);
            for (int c = 0; c < 26; c++) avail[c] += cnt[c];
        }
        dfs(wCnt, wVal, suf, avail, m, idx + 1, cur, best);
    }""",
        "brute": """        avail = Counter(letters)
        n = len(words)
        best = 0
        for mask in range(1, 1 << n):
            used: Counter = Counter()
            for i in range(n):
                if (mask >> i) & 1:
                    used.update(words[i])
            if all(used[ch] <= avail[ch] for ch in used):
                sc = sum(cnt * score[ord(ch) - 97] for ch, cnt in used.items())
                if sc > best:
                    best = sc
        return best""",
        "visible": [
            {
                "words": ["dog", "cat", "dad", "good"],
                "letters": ["a", "a", "c", "d", "d", "d", "g", "o", "o"],
                "score": [1, 0, 9, 5, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
            },
            {
                "words": ["xxxz", "ax", "bx", "cx"],
                "letters": ["z", "a", "b", "c", "x", "x", "x"],
                "score": [4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 10],
            },
            {
                "words": ["leetcode"],
                "letters": ["l", "e", "t", "c", "o", "d"],
                "score": [0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
            },
        ],
        "hidden": [
            {
                "words": ["a"],
                "letters": ["a"],
                "score": [10] + [0] * 25,
            },
            {
                "words": ["a", "a", "a"],
                "letters": ["a", "a"],
                "score": [7] + [0] * 25,
            },
            {
                "words": ["abc", "def"],
                "letters": ["a", "b", "c", "d", "e", "f"],
                "score": [0] * 26,
            },
            {
                "words": ["az", "by", "cx", "dw", "ab", "cd"],
                "letters": ["a", "b", "c", "d", "w", "x", "y", "z"],
                "score": [1, 2, 3, 4] + [0] * 18 + [5, 6, 7, 8],
            },
            {
                "words": ["ab", "bc", "cd", "de", "ef", "fa"],
                "letters": ["a", "b", "c", "d", "e", "f"],
                "score": [3, 5, 2, 7, 4, 6] + [0] * 20,
            },
            {
                "words": ["aaa", "aa", "a", "aaaa"],
                "letters": ["a", "a", "a", "a", "a"],
                "score": [3] + [0] * 25,
            },
            {
                "words": ["cat", "dog", "bird", "fish", "ant", "bat", "rat"],
                "letters": list("catdogbirdfishant"),
                "score": [i % 10 + 1 for i in range(26)],
            },
            {
                "words": ["ab", "cd", "ef", "gh", "ac", "bd", "eg", "fh", "ae", "bf", "cg", "dh"],
                "letters": list("aabbccddeeffgghh"),
                "score": [9, 2, 8, 3, 7, 4, 6, 5] + [1] * 18,
            },
            {
                "words": ["abc", "bcd", "cde", "def", "efg", "fgh", "ghi", "hij", "ijk", "jkl", "klm", "lmn", "mno", "nop"],
                "letters": list("aabbccddeeffgghhiijjkkllmmnnoop"),
                "score": [((i * 7 + 3) % 10) + 1 for i in range(26)],
            },
        ],
    },
    # 23
    {
        "slug": "23-split-string-into-max-unique-substrings",
        "title": "Split a String Into the Max Number of Unique Substrings",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 1593,
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "Given a string `s`, return the maximum number of unique non-empty substrings into which `s` can be split such that concatenating the substrings in order equals `s`.",
        "cons": [
            "1 <= s.length <= 16",
            "s contains only lowercase English letters.",
        ],
        "hints": [
            "At each index `start`, try every substring `s[start:end]` that is not yet in your `seen` hash set, recurse from `end`, and backtrack.",
            "Prune any branch where `len(seen) + (n - start) <= best`, because the remaining `n - start` characters can produce at most `n - start` additional substrings.",
        ],
        "explanations": [
            "\"ababccc\" can be split into 5 unique substrings: [\"a\", \"b\", \"ab\", \"c\", \"cc\"].",
            "\"aba\" can be split into 2 unique substrings: [\"a\", \"ba\"] or [\"ab\", \"a\"].",
            "\"aa\" cannot be split into two \"a\" substrings since they are not unique, so the maximum is 1 ([\"aa\"]).",
        ],
        "time": "O(n * 2^n)",
        "space": "O(n)",
        "method": "maxUniqueSplit",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        seen: set[str] = set()
        best = 0

        def dfs(start: int) -> None:
            nonlocal best
            if start == n:
                if len(seen) > best:
                    best = len(seen)
                return
            if len(seen) + (n - start) <= best:
                return
            for end in range(start + 1, n + 1):
                sub = s[start:end]
                if sub not in seen:
                    seen.add(sub)
                    dfs(end)
                    seen.remove(sub)

        dfs(0)
        return best""",
        "java": """        int[] best = new int[1];
        dfs(s, 0, new HashSet<>(), best);
        return best[0];""",
        "java_helpers": """    private void dfs(String s, int start, Set<String> seen, int[] best) {
        int n = s.length();
        if (start == n) {
            if (seen.size() > best[0]) best[0] = seen.size();
            return;
        }
        if (seen.size() + (n - start) <= best[0]) return;
        for (int end = start + 1; end <= n; end++) {
            String sub = s.substring(start, end);
            if (seen.add(sub)) {
                dfs(s, end, seen, best);
                seen.remove(sub);
            }
        }
    }""",
        "brute": """        n = len(s)
        best = 1
        for mask in range(1 << (n - 1)):
            seen: set[str] = set()
            prev = 0
            ok = True
            for i in range(n - 1):
                if (mask >> i) & 1:
                    sub = s[prev : i + 1]
                    if sub in seen:
                        ok = False
                        break
                    seen.add(sub)
                    prev = i + 1
            if ok:
                sub = s[prev:n]
                if sub not in seen:
                    seen.add(sub)
                    if len(seen) > best:
                        best = len(seen)
        return best""",
        "visible": [
            {"s": "ababccc"},
            {"s": "aba"},
            {"s": "aa"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "abcdef"},
            {"s": "aaaaaaaa"},
            {"s": "wwwzfvedwfvhsww"},
            {"s": "ababababab"},
            {"s": "aabbccaabbcc"},
            {"s": "abcabcabcabc"},
            {"s": "aaaaaaaaaaaaaaaa"},
            {"s": _rng_str(2301, 16, "abcd")},
        ],
    },
    # 24
    {
        "slug": "24-count-number-of-maximum-bitwise-or-subsets",
        "title": "Count Number of Maximum Bitwise-OR Subsets",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 2044,
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "Given an integer array `nums` of positive integers, find the maximum possible bitwise OR of any subset of `nums`, and return the number of different non-empty index-subsets whose bitwise OR equals that maximum value. Two subsets are considered different if they choose different sets of indices.",
        "cons": [
            "1 <= nums.length <= 16",
            "1 <= nums[i] <= 10^5",
        ],
        "hints": [
            "Since bitwise OR can only set bits (never clear them), the maximum possible bitwise OR is simply the bitwise OR of all elements in `nums`.",
            "During backtracking, as soon as `curOr == maxOr`, every subset of the remaining `n - idx` elements also achieves `maxOr`, so you can immediately return `2^(n - idx)`.",
        ],
        "explanations": [
            "The maximum OR is 3 | 1 = 3. Subsets achieving 3 are [3] and [3, 1], giving 2.",
            "Every non-empty subset of [2, 2, 2] has OR equal to 2, so all 2^3 - 1 = 7 subsets qualify.",
            "The maximum OR is 7; there are 6 subsets of [3, 2, 1, 5] whose bitwise OR equals 7.",
        ],
        "time": "O(2^n)",
        "space": "O(n)",
        "method": "countMaxOrSubsets",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        max_or = 0
        for x in nums:
            max_or |= x
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] | nums[i]

        def dfs(idx: int, cur: int) -> int:
            if cur == max_or:
                return 1 << (n - idx)
            if idx == n or (cur | suf[idx]) < max_or:
                return 0
            return dfs(idx + 1, cur | nums[idx]) + dfs(idx + 1, cur)

        return dfs(0, 0)""",
        "java": """        int n = nums.length;
        int maxOr = 0;
        for (int x : nums) maxOr |= x;
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] | nums[i];
        return dfs(nums, suf, maxOr, 0, 0);""",
        "java_helpers": """    private int dfs(int[] nums, int[] suf, int maxOr, int idx, int cur) {
        if (cur == maxOr) return 1 << (nums.length - idx);
        if (idx == nums.length || (cur | suf[idx]) < maxOr) return 0;
        return dfs(nums, suf, maxOr, idx + 1, cur | nums[idx])
             + dfs(nums, suf, maxOr, idx + 1, cur);
    }""",
        "brute": """        n = len(nums)
        max_or = 0
        for x in nums:
            max_or |= x

        def dfs(idx: int, cur: int) -> int:
            if idx == n:
                return 1 if cur == max_or else 0
            return dfs(idx + 1, cur | nums[idx]) + dfs(idx + 1, cur)

        return dfs(0, 0)""",
        "visible": [
            {"nums": [3, 1]},
            {"nums": [2, 2, 2]},
            {"nums": [3, 2, 1, 5]},
        ],
        "hidden": [
            {"nums": [7]},
            {"nums": [1, 2, 4, 8, 16]},
            {"nums": [15, 15, 15, 15, 15, 15]},
            {"nums": [1, 2, 3, 4, 5, 6, 7]},
            {"nums": [100000, 50000, 25000, 12500, 6250]},
            {"nums": [8, 4, 2, 1, 8, 4, 2, 1]},
            {"nums": [1, 1, 1, 1, 1, 1, 1, 1, 2]},
            {"nums": _rng_ints(2401, 14, 1, 31)},
            {"nums": _rng_ints(2402, 16, 1, 100000)},
        ],
    },
    # 25
    {
        "slug": "25-subset-sum-exists-backtracking",
        "title": "Subset Sum Decision",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Microsoft", "Google", "Goldman Sachs"],
        "desc": "Given an array of positive integers `nums` and a non-negative integer `target`, return `true` if there exists any subset of `nums` whose elements sum to `target`, and `false` otherwise. Note that the empty subset is valid and has sum `0`.",
        "cons": [
            "1 <= nums.length <= 20",
            "1 <= nums[i] <= 10^4",
            "0 <= target <= 2 * 10^5",
        ],
        "hints": [
            "Sort `nums` in descending order and precompute suffix sums so you can immediately prune whenever `rem > suffixSum[idx]`.",
            "Memoize `(idx, rem)` states during recursive backtracking so overlapping subproblems are never recomputed.",
        ],
        "explanations": [
            "The subset [3, 4, 2] sums to 9, so return true.",
            "No subset of [3, 34, 4, 12, 5, 2] sums to 30, so return false.",
            "The empty subset always sums to 0, so target = 0 returns true.",
        ],
        "time": "O(n * min(target, 2^n))",
        "space": "O(n * min(target, 2^n))",
        "method": "subsetSumExists",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "boolean",
        "py": """        if target == 0:
            return True
        arr = sorted((x for x in nums if x <= target), reverse=True)
        n = len(arr)
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] + arr[i]
        if suf[0] < target:
            return False

        @lru_cache(maxsize=None)
        def dfs(idx: int, rem: int) -> bool:
            if rem == 0:
                return True
            if idx == n or rem < 0 or rem > suf[idx]:
                return False
            if arr[idx] <= rem and dfs(idx + 1, rem - arr[idx]):
                return True
            return dfs(idx + 1, rem)

        return dfs(0, target)""",
        "java": """        if (target == 0) return true;
        int[] filtered = new int[nums.length];
        int n = 0;
        for (int x : nums) {
            if (x <= target) filtered[n++] = x;
        }
        Arrays.sort(filtered, 0, n);
        for (int i = 0, j = n - 1; i < j; i++, j--) {
            int t = filtered[i];
            filtered[i] = filtered[j];
            filtered[j] = t;
        }
        int[] suf = new int[n + 1];
        for (int i = n - 1; i >= 0; i--) suf[i] = suf[i + 1] + filtered[i];
        if (suf[0] < target) return false;
        Set<Long> dead = new HashSet<>();
        return dfs(filtered, suf, n, 0, target, dead);""",
        "java_helpers": """    private boolean dfs(int[] arr, int[] suf, int n, int idx, int rem, Set<Long> dead) {
        if (rem == 0) return true;
        if (idx == n || rem < 0 || rem > suf[idx]) return false;
        long key = ((long) idx << 20) | rem;
        if (dead.contains(key)) return false;
        if (arr[idx] <= rem && dfs(arr, suf, n, idx + 1, rem - arr[idx], dead)) return true;
        if (dfs(arr, suf, n, idx + 1, rem, dead)) return true;
        dead.add(key);
        return false;
    }""",
        "brute": """        dp = {0}
        for x in nums:
            dp |= {s + x for s in dp if s + x <= target}
            if target in dp:
                return True
        return target in dp""",
        "visible": [
            {"nums": [3, 34, 4, 12, 5, 2], "target": 9},
            {"nums": [3, 34, 4, 12, 5, 2], "target": 30},
            {"nums": [5, 10, 15], "target": 0},
        ],
        "hidden": [
            {"nums": [7], "target": 7},
            {"nums": [7], "target": 6},
            {"nums": [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], "target": 15},
            {"nums": [2, 2, 2, 2, 2, 2, 2, 2, 2, 2], "target": 16},
            {"nums": [10000, 10000, 10000, 10000], "target": 40000},
            {"nums": [10000, 10000, 10000, 10000], "target": 40001},
            {"nums": [1, 2, 4, 8, 16, 32, 64, 128, 256, 512], "target": 777},
            {"nums": [2] * 19 + [4], "target": 39},
            {"nums": _rng_ints(2501, 20, 1, 500), "target": 2345},
        ],
    },
    # 26
    {
        "slug": "26-count-subsets-with-sum-at-most-k",
        "title": "Count Subsets With Sum at Most K",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Google", "Bloomberg", "Salesforce"],
        "desc": "Given an array of positive integers `nums` and a non-negative integer `k`, return the total number of non-empty index-subsets of `nums` whose element sum is less than or equal to `k`. Two subsets choosing different sets of indices are counted separately even if their element values are identical.",
        "cons": [
            "1 <= nums.length <= 20",
            "1 <= nums[i] <= 10^4",
            "0 <= k <= 2 * 10^5",
        ],
        "hints": [
            "Split `nums` into two halves of size at most `n / 2` and recursively enumerate all subset sums not exceeding `k` in each half.",
            "Sort both half-sum lists and use two pointers (or binary search) to count all pairs `(a, b)` with `a + b <= k`, then subtract 1 to exclude the empty subset.",
        ],
        "explanations": [
            "Valid non-empty subsets of [1, 2, 3] with sum <= 3 are [1], [2], [3], and [1, 2], giving 4.",
            "Every element exceeds k = 4, so no non-empty subset has sum <= 4; return 0.",
            "All 2^3 - 1 = 7 non-empty subsets of [2, 2, 2] have sum <= 6.",
        ],
        "time": "O(n * 2^(n/2))",
        "space": "O(2^(n/2))",
        "method": "countSubsetsAtMostK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        def gen(arr: List[int]) -> List[int]:
            res = [0]
            for x in arr:
                res.extend(s + x for s in list(res) if s + x <= k)
            return res

        mid = len(nums) // 2
        left = gen(nums[:mid])
        right = gen(nums[mid:])
        left.sort()
        right.sort()
        total = 0
        j = len(right) - 1
        for a in left:
            while j >= 0 and a + right[j] > k:
                j -= 1
            if j < 0:
                break
            total += j + 1
        return total - 1""",
        "java": """        int n = nums.length;
        int mid = n / 2;
        int[] left = gen(nums, 0, mid, k);
        int[] right = gen(nums, mid, n, k);
        Arrays.sort(left);
        Arrays.sort(right);
        int total = 0;
        int j = right.length - 1;
        for (int a : left) {
            while (j >= 0 && a + right[j] > k) j--;
            if (j < 0) break;
            total += j + 1;
        }
        return total - 1;""",
        "java_helpers": """    private int[] gen(int[] nums, int l, int r, int k) {
        int m = r - l;
        int[] buf = new int[1 << m];
        int size = 1;
        buf[0] = 0;
        for (int i = l; i < r; i++) {
            int x = nums[i];
            int cur = size;
            for (int j = 0; j < cur; j++) {
                int s = buf[j] + x;
                if (s <= k) buf[size++] = s;
            }
        }
        return Arrays.copyOf(buf, size);
    }""",
        "brute": """        dp: dict[int, int] = {0: 1}
        for x in nums:
            nxt = dict(dp)
            for s, c in dp.items():
                ns = s + x
                if ns <= k:
                    nxt[ns] = nxt.get(ns, 0) + c
            dp = nxt
        return sum(dp.values()) - 1""",
        "visible": [
            {"nums": [1, 2, 3], "k": 3},
            {"nums": [5, 6, 7], "k": 4},
            {"nums": [2, 2, 2], "k": 6},
        ],
        "hidden": [
            {"nums": [1], "k": 0},
            {"nums": [1], "k": 1},
            {"nums": [1, 1, 1, 1, 1], "k": 3},
            {"nums": [10, 20, 30, 40, 50], "k": 50},
            {"nums": [10000, 10000, 10000], "k": 20000},
            {"nums": [1, 2, 4, 8, 16, 32], "k": 25},
            {"nums": [3, 3, 3, 3, 3, 3, 3, 3], "k": 12},
            {"nums": _rng_ints(2601, 18, 1, 30), "k": 120},
            {"nums": _rng_ints(2602, 20, 1, 50), "k": 250},
        ],
    },
    # 27
    {
        "slug": "27-binary-strings-without-consecutive-ones",
        "title": "Binary Strings Without Consecutive Ones",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Microsoft", "Adobe", "Oracle"],
        "desc": "Given a positive integer `n`, return a list of all binary strings of length `n` (consisting only of `'0'` and `'1'`) that do not contain two consecutive `'1'` characters (`\"11\"`), sorted in lexicographical order.",
        "cons": [
            "1 <= n <= 14",
        ],
        "hints": [
            "Build the string one character at a time using backtracking: always try appending `'0'` first, and append `'1'` only if the previous character was not `'1'`.",
            "Exploring `'0'` before `'1'` at every position automatically produces all valid strings in lexicographical order without needing a final sort.",
        ],
        "explanations": [
            "For n = 1, both \"0\" and \"1\" have no consecutive ones.",
            "For n = 2, \"11\" is excluded, leaving [\"00\", \"01\", \"10\"].",
            "For n = 3, the 5 valid strings in lexicographical order are [\"000\", \"001\", \"010\", \"100\", \"101\"].",
        ],
        "time": "O(n * F(n + 2))",
        "space": "O(n)",
        "method": "validBinaryStrings",
        "params": [("n", "int")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        buf = ["0"] * n

        def dfs(idx: int, prev_one: bool) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            buf[idx] = "0"
            dfs(idx + 1, False)
            if not prev_one:
                buf[idx] = "1"
                dfs(idx + 1, True)

        dfs(0, False)
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        char[] buf = new char[n];
        dfs(0, false, buf, res);
        return res;""",
        "java_helpers": """    private void dfs(int idx, boolean prevOne, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        buf[idx] = '0';
        dfs(idx + 1, false, buf, res);
        if (!prevOne) {
            buf[idx] = '1';
            dfs(idx + 1, true, buf, res);
        }
    }""",
        "brute": """        return [f"{m:0{n}b}" for m in range(1 << n) if "11" not in f"{m:0{n}b}"]""",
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
            {"n": 12},
            {"n": 14},
        ],
    },
    # 28
    {
        "slug": "28-generate-all-binary-strings",
        "title": "Generate All Binary Strings",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Microsoft", "Apple", "Adobe"],
        "desc": "Given a positive integer `n`, return a list of all `2^n` binary strings of length `n` (consisting only of `'0'` and `'1'`), sorted in lexicographical order.",
        "cons": [
            "1 <= n <= 10",
        ],
        "hints": [
            "At each index `0..n-1`, make two recursive choices: set `buf[idx] = '0'` and recurse, then set `buf[idx] = '1'` and recurse.",
            "Because `'0' < '1'`, branching on `'0'` before `'1'` emits every string directly in lexicographical order.",
        ],
        "explanations": [
            "For n = 1, the 2^1 = 2 binary strings are [\"0\", \"1\"].",
            "For n = 2, the 2^2 = 4 binary strings in lexicographical order are [\"00\", \"01\", \"10\", \"11\"].",
        ],
        "time": "O(n * 2^n)",
        "space": "O(n)",
        "method": "generateBinaryStrings",
        "params": [("n", "int")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        buf = ["0"] * n

        def dfs(idx: int) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            buf[idx] = "0"
            dfs(idx + 1)
            buf[idx] = "1"
            dfs(idx + 1)

        dfs(0)
        return res""",
        "java": """        List<String> res = new ArrayList<>(1 << n);
        char[] buf = new char[n];
        dfs(0, buf, res);
        return res;""",
        "java_helpers": """    private void dfs(int idx, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        buf[idx] = '0';
        dfs(idx + 1, buf, res);
        buf[idx] = '1';
        dfs(idx + 1, buf, res);
    }""",
        "brute": """        return [f"{m:0{n}b}" for m in range(1 << n)]""",
        "visible": [
            {"n": 1},
            {"n": 2},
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
    # 29
    {
        "slug": "29-generate-all-string-subsequences",
        "title": "Generate All Non-Empty Subsequences",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Google", "Microsoft", "Salesforce"],
        "desc": "Given a string `s` consisting of distinct lowercase English letters, return a list of all `2^n - 1` non-empty subsequences of `s`, sorted in lexicographical order. A subsequence is formed by deleting zero or more characters from `s` without changing the relative order of the remaining characters.",
        "cons": [
            "1 <= s.length <= 10",
            "s consists of distinct lowercase English letters.",
        ],
        "hints": [
            "Use recursive include/exclude backtracking over the characters of `s` to generate all `2^n - 1` non-empty subsequences.",
            "Sort the resulting list lexicographically before returning it (note that the characters of `s` themselves need not be in alphabetical order).",
        ],
        "explanations": [
            "The 7 non-empty subsequences of \"abc\" sorted lexicographically are [\"a\", \"ab\", \"abc\", \"ac\", \"b\", \"bc\", \"c\"].",
            "For \"cba\", the 7 non-empty subsequences preserve original relative order (\"cb\", \"ca\", \"ba\", etc.), then the list is sorted lexicographically.",
            "A single character \"z\" has only one non-empty subsequence: [\"z\"].",
        ],
        "time": "O(n^2 * 2^n)",
        "space": "O(n * 2^n)",
        "method": "allSubsequences",
        "params": [("s", "String")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        path: List[str] = []
        n = len(s)

        def dfs(idx: int) -> None:
            if idx == n:
                if path:
                    res.append("".join(path))
                return
            path.append(s[idx])
            dfs(idx + 1)
            path.pop()
            dfs(idx + 1)

        dfs(0)
        res.sort()
        return res""",
        "java": """        List<String> res = new ArrayList<>((1 << s.length()) - 1);
        StringBuilder sb = new StringBuilder();
        dfs(s, 0, sb, res);
        Collections.sort(res);
        return res;""",
        "java_helpers": """    private void dfs(String s, int idx, StringBuilder sb, List<String> res) {
        if (idx == s.length()) {
            if (sb.length() > 0) res.add(sb.toString());
            return;
        }
        sb.append(s.charAt(idx));
        dfs(s, idx + 1, sb, res);
        sb.deleteCharAt(sb.length() - 1);
        dfs(s, idx + 1, sb, res);
    }""",
        "brute": """        n = len(s)
        out = ["".join(s[i] for i in range(n) if (m >> i) & 1) for m in range(1, 1 << n)]
        out.sort()
        return out""",
        "visible": [
            {"s": "abc"},
            {"s": "cba"},
            {"s": "z"},
        ],
        "hidden": [
            {"s": "ab"},
            {"s": "ba"},
            {"s": "dcba"},
            {"s": "aceg"},
            {"s": "zyxwv"},
            {"s": "qwert"},
            {"s": "abcdefg"},
            {"s": "ihgfedcba"},
            {"s": "abcdefghij"},
        ],
    },
    # 30
    {
        "slug": "30-maximum-rows-covered-by-columns",
        "title": "Maximum Rows Covered by Columns",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 2397,
        "companies": ["Google", "Amazon", "Meta", "Oracle"],
        "desc": "You are given an `m x n` binary matrix `matrix` (containing only `0` and `1`) and an integer `numSelect`. Select exactly `numSelect` distinct columns from `matrix`. A row is considered covered if every cell with value `1` in that row lies in one of the selected columns (a row consisting entirely of `0`s is always covered). Return the maximum number of rows that can be covered.",
        "cons": [
            "1 <= matrix.length, matrix[0].length <= 12",
            "matrix[i][j] is either 0 or 1.",
            "1 <= numSelect <= matrix[0].length",
        ],
        "hints": [
            "Because `n <= 12`, encode each row as an `n`-bit integer mask where bit `j` is set iff `matrix[i][j] == 1`.",
            "Backtrack to choose every combination of `numSelect` column bits into `colMask`; a row with `rowMask` is covered iff `(rowMask & colMask) == rowMask`.",
        ],
        "explanations": [
            "Selecting columns 0 and 2 covers rows 0, 2, and 3 (3 rows total).",
            "Selecting column 0 covers the single row [1], returning 1.",
            "Selecting column 1 covers rows 0 (all zeros) and 2, giving 2 covered rows.",
        ],
        "time": "O(C(n, numSelect) * m)",
        "space": "O(m + n)",
        "method": "maximumRows",
        "params": [("matrix", "int[][]"), ("numSelect", "int")],
        "ret": "int",
        "py": """        m = len(matrix)
        n = len(matrix[0])
        row_masks = [0] * m
        for i in range(m):
            mask = 0
            for j in range(n):
                if matrix[i][j]:
                    mask |= 1 << j
            row_masks[i] = mask

        best = 0

        def dfs(col: int, left: int, chosen: int) -> None:
            nonlocal best
            if left == 0:
                cnt = 0
                for rm in row_masks:
                    if (rm & chosen) == rm:
                        cnt += 1
                if cnt > best:
                    best = cnt
                return
            if n - col < left:
                return
            dfs(col + 1, left - 1, chosen | (1 << col))
            dfs(col + 1, left, chosen)

        dfs(0, numSelect, 0)
        return best""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int[] rowMasks = new int[m];
        for (int i = 0; i < m; i++) {
            int mask = 0;
            for (int j = 0; j < n; j++) {
                if (matrix[i][j] == 1) mask |= (1 << j);
            }
            rowMasks[i] = mask;
        }
        int[] best = new int[1];
        dfs(rowMasks, n, 0, numSelect, 0, best);
        return best[0];""",
        "java_helpers": """    private void dfs(int[] rowMasks, int n, int col, int left, int chosen, int[] best) {
        if (left == 0) {
            int cnt = 0;
            for (int rm : rowMasks) {
                if ((rm & chosen) == rm) cnt++;
            }
            if (cnt > best[0]) best[0] = cnt;
            return;
        }
        if (n - col < left) return;
        dfs(rowMasks, n, col + 1, left - 1, chosen | (1 << col), best);
        dfs(rowMasks, n, col + 1, left, chosen, best);
    }""",
        "brute": """        m, n = len(matrix), len(matrix[0])
        best = 0
        for cols in itertools.combinations(range(n), numSelect):
            cset = set(cols)
            cnt = 0
            for row in matrix:
                if all(row[j] == 0 or j in cset for j in range(n)):
                    cnt += 1
            if cnt > best:
                best = cnt
        return best""",
        "visible": [
            {"matrix": [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 0, 1]], "numSelect": 2},
            {"matrix": [[1]], "numSelect": 1},
            {"matrix": [[0, 0], [1, 1], [0, 1]], "numSelect": 1},
        ],
        "hidden": [
            {"matrix": [[0]], "numSelect": 1},
            {"matrix": [[1, 1, 1], [1, 1, 1]], "numSelect": 2},
            {"matrix": [[0, 0, 0], [0, 0, 0], [0, 0, 0]], "numSelect": 1},
            {"matrix": [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "numSelect": 3},
            {"matrix": [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "numSelect": 2},
            {"matrix": [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 1]], "numSelect": 2},
            {"matrix": [[1, 0, 1, 0, 1], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1], [0, 0, 0, 0, 0]], "numSelect": 3},
            {"matrix": _rng_bin_matrix(3001, 10, 10, 0.35), "numSelect": 5},
            {"matrix": _rng_bin_matrix(3002, 12, 12, 0.3), "numSelect": 6},
        ],
    },
    # 31
    {
        "slug": "31-maximum-points-in-an-archery-competition",
        "title": "Maximum Points in an Archery Competition",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "leetcode": 2212,
        "companies": ["Google", "Amazon", "Uber", "Meta"],
        "desc": "Alice and Bob compete in an archery match with 12 scoring sections indexed `0` through `11`. You are given an integer `numArrows` and an integer array `aliceArrows` of length 12 where `aliceArrows[k]` is the number of arrows Alice shot in section `k` (with `sum(aliceArrows) == numArrows`). Bob also has `numArrows` arrows to distribute across the 12 sections. For each section `k`, Bob scores `k` points if and only if he shoots strictly more arrows in section `k` than Alice (`bobArrows[k] > aliceArrows[k]`). Return the maximum total points Bob can score.",
        "cons": [
            "1 <= numArrows <= 10^5",
            "aliceArrows.length == 12",
            "0 <= aliceArrows[k] <= numArrows",
            "sum(aliceArrows) == numArrows",
        ],
        "hints": [
            "Section 0 yields 0 points, so Bob only needs to decide for each of the 11 sections `1..11` whether to win it (spending `aliceArrows[k] + 1` arrows for `+k` points) or skip it.",
            "Backtrack from section `11` down to `1` and prune whenever `curPoints + k * (k + 1) / 2 <= best`.",
        ],
        "explanations": [
            "Bob can win sections 3, 4, 5, 7, 8, 9, 11 (costing 1+1+1+1+2+2+1 = 9 arrows) for 3+4+5+7+8+9+11 = 47 points.",
            "With 3 arrows, Bob can win sections 11, 10, and 6 (or 11, 9, 7) for 27 points.",
            "With 1 arrow and Alice placing her arrow in section 11, Bob wins section 10 for 10 points.",
        ],
        "time": "O(2^11)",
        "space": "O(12)",
        "method": "maximumBobPoints",
        "params": [("numArrows", "int"), ("aliceArrows", "int[]")],
        "ret": "int",
        "py": """        best = 0

        def dfs(sec: int, rem: int, pts: int) -> None:
            nonlocal best
            if pts > best:
                best = pts
            if sec == 0 or pts + sec * (sec + 1) // 2 <= best:
                return
            need = aliceArrows[sec] + 1
            if rem >= need:
                dfs(sec - 1, rem - need, pts + sec)
            dfs(sec - 1, rem, pts)

        dfs(11, numArrows, 0)
        return best""",
        "java": """        int[] best = new int[1];
        dfs(aliceArrows, 11, numArrows, 0, best);
        return best[0];""",
        "java_helpers": """    private void dfs(int[] alice, int sec, int rem, int pts, int[] best) {
        if (pts > best[0]) best[0] = pts;
        if (sec == 0 || pts + sec * (sec + 1) / 2 <= best[0]) return;
        int need = alice[sec] + 1;
        if (rem >= need) {
            dfs(alice, sec - 1, rem - need, pts + sec, best);
        }
        dfs(alice, sec - 1, rem, pts, best);
    }""",
        "brute": """        best = 0
        for mask in range(1 << 11):
            arrows = 0
            pts = 0
            for k in range(1, 12):
                if (mask >> (k - 1)) & 1:
                    arrows += aliceArrows[k] + 1
                    pts += k
            if arrows <= numArrows and pts > best:
                best = pts
        return best""",
        "visible": [
            {"numArrows": 9, "aliceArrows": [1, 1, 0, 1, 0, 0, 2, 1, 0, 1, 2, 0]},
            {"numArrows": 3, "aliceArrows": [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]},
            {"numArrows": 1, "aliceArrows": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]},
        ],
        "hidden": [
            {"numArrows": 1, "aliceArrows": [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
            {"numArrows": 11, "aliceArrows": [11, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
            {"numArrows": 12, "aliceArrows": [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]},
            {"numArrows": 20, "aliceArrows": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 10]},
            {"numArrows": 100, "aliceArrows": [0, 10, 10, 10, 10, 10, 10, 10, 10, 10, 5, 5]},
            {"numArrows": 55, "aliceArrows": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 0]},
            {"numArrows": 100000, "aliceArrows": [100000, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]},
            _rng_archery(3101, 50),
            _rng_archery(3102, 100000),
        ],
    },
    # 32
    {
        "slug": "32-count-subsets-with-product-at-most-k",
        "title": "Count Subsets With Product at Most K",
        "difficulty": "Medium",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Google", "Goldman Sachs", "Bloomberg"],
        "desc": "Given an array of positive integers `nums` (`nums[i] >= 1`) and a positive integer `k`, return the total number of non-empty index-subsets of `nums` whose element product is less than or equal to `k`. Two subsets choosing different sets of indices are counted separately even if their element values are equal.",
        "cons": [
            "1 <= nums.length <= 18",
            "1 <= nums[i] <= 10^4",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "Every `1` in `nums` multiplies the subset product by `1`, so separate out the `ones` count and solve the problem for elements strictly greater than `1` (and `<= k`), then multiply the total valid subset count (including the empty subset) by `2^ones` before subtracting `1`.",
            "Split the remaining elements (`> 1`) into two halves, generate all subset products `<= k` in each half, sort both halves, and use two pointers with 64-bit multiplication to count pairs whose product is `<= k`.",
        ],
        "explanations": [
            "Valid non-empty subsets of [2, 4, 5, 3] with product <= 12 are [2], [4], [5], [3], [2,4], [2,5], [2,3], and [4,3], giving 8.",
            "Every non-empty subset of [1, 1, 1] has product 1 <= 1, giving 2^3 - 1 = 7.",
            "Every element exceeds k = 3, so no non-empty subset qualifies; return 0.",
        ],
        "time": "O(n * 2^(n/2))",
        "space": "O(2^(n/2))",
        "method": "countSubsetsProductAtMostK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        ones = 0
        others: List[int] = []
        for x in nums:
            if x == 1:
                ones += 1
            elif x <= k:
                others.append(x)

        def gen(arr: List[int]) -> List[int]:
            res = [1]
            for x in arr:
                lim = k // x
                res.extend(p * x for p in list(res) if p <= lim)
            return res

        mid = len(others) // 2
        left = gen(others[:mid])
        right = gen(others[mid:])
        left.sort()
        right.sort()
        valid_others = 0
        j = len(right) - 1
        for a in left:
            lim = k // a
            while j >= 0 and right[j] > lim:
                j -= 1
            if j < 0:
                break
            valid_others += j + 1
        return valid_others * (1 << ones) - 1""",
        "java": """        int ones = 0;
        int[] buf = new int[nums.length];
        int m = 0;
        for (int x : nums) {
            if (x == 1) ones++;
            else if (x <= k) buf[m++] = x;
        }
        int mid = m / 2;
        long[] left = gen(buf, 0, mid, k);
        long[] right = gen(buf, mid, m, k);
        Arrays.sort(left);
        Arrays.sort(right);
        int validOthers = 0;
        int j = right.length - 1;
        for (long a : left) {
            long lim = k / a;
            while (j >= 0 && right[j] > lim) j--;
            if (j < 0) break;
            validOthers += j + 1;
        }
        return validOthers * (1 << ones) - 1;""",
        "java_helpers": """    private long[] gen(int[] arr, int l, int r, int k) {
        int m = r - l;
        long[] res = new long[1 << m];
        int size = 1;
        res[0] = 1L;
        for (int i = l; i < r; i++) {
            int x = arr[i];
            long lim = k / x;
            int cur = size;
            for (int j = 0; j < cur; j++) {
                if (res[j] <= lim) res[size++] = res[j] * x;
            }
        }
        return Arrays.copyOf(res, size);
    }""",
        "brute": """        n = len(nums)

        def dfs(idx: int, prod: int) -> int:
            if idx == n:
                return 1
            res = dfs(idx + 1, prod)
            np = prod * nums[idx]
            if np <= k:
                res += dfs(idx + 1, np)
            return res

        return dfs(0, 1) - 1""",
        "visible": [
            {"nums": [2, 4, 5, 3], "k": 12},
            {"nums": [1, 1, 1], "k": 1},
            {"nums": [5, 6, 7], "k": 3},
        ],
        "hidden": [
            {"nums": [10], "k": 10},
            {"nums": [10], "k": 9},
            {"nums": [1] * 14, "k": 1},
            {"nums": [2, 2, 2, 2, 2, 2], "k": 16},
            {"nums": [1, 2, 1, 3, 1, 4], "k": 6},
            {"nums": [10000, 10000, 10000], "k": 1000000000},
            {"nums": [2, 3, 5, 7, 11, 13, 17, 19], "k": 1000},
            {"nums": [1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15], "k": 100000},
            {"nums": _rng_ints(3201, 18, 2, 25), "k": 50000},
        ],
    },
    # 33
    {
        "slug": "33-count-palindrome-partitionings",
        "title": "Count Palindrome Partitionings",
        "difficulty": "Easy",
        "subtopic": "Subsets",
        "companies": ["Amazon", "Google", "Meta", "Adobe"],
        "desc": "Given a string `s` of lowercase English letters, return the total number of distinct ways to partition `s` into one or more non-empty substrings such that every substring in the partition is a palindrome. Two partitions are considered distinct if they make cuts at different positions.",
        "cons": [
            "1 <= s.length <= 20",
            "s consists only of lowercase English letters.",
        ],
        "hints": [
            "Precompute an `n x n` boolean table `isPal[i][j]` indicating whether `s[i..j]` is a palindrome in `O(n^2)` time.",
            "Use memoized recursion `dfs(start)` that sums `dfs(end + 1)` over all `end >= start` where `isPal[start][end]` is true, with base case `dfs(n) = 1`.",
        ],
        "explanations": [
            "\"aab\" has 2 palindrome partitions: [\"a\", \"a\", \"b\"] and [\"aa\", \"b\"].",
            "\"aaa\" has 4 palindrome partitions: [\"a\",\"a\",\"a\"], [\"a\",\"aa\"], [\"aa\",\"a\"], and [\"aaa\"].",
            "All characters of \"abcd\" are distinct, so only [\"a\", \"b\", \"c\", \"d\"] is valid (1 way).",
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "method": "countPalindromePartitions",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or pal[i + 1][j - 1]):
                    pal[i][j] = True

        @lru_cache(maxsize=None)
        def dfs(start: int) -> int:
            if start == n:
                return 1
            total = 0
            for end in range(start, n):
                if pal[start][end]:
                    total += dfs(end + 1)
            return total

        return dfs(0)""",
        "java": """        int n = s.length();
        boolean[][] pal = new boolean[n][n];
        for (int i = n - 1; i >= 0; i--) {
            for (int j = i; j < n; j++) {
                if (s.charAt(i) == s.charAt(j) && (j - i <= 2 || pal[i + 1][j - 1])) {
                    pal[i][j] = true;
                }
            }
        }
        int[] memo = new int[n + 1];
        Arrays.fill(memo, -1);
        return dfs(0, n, pal, memo);""",
        "java_helpers": """    private int dfs(int start, int n, boolean[][] pal, int[] memo) {
        if (start == n) return 1;
        if (memo[start] != -1) return memo[start];
        int total = 0;
        for (int end = start; end < n; end++) {
            if (pal[start][end]) total += dfs(end + 1, n, pal, memo);
        }
        return memo[start] = total;
    }""",
        "brute": """        n = len(s)
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(1, n + 1):
            for j in range(i):
                sub = s[j:i]
                if sub == sub[::-1]:
                    dp[i] += dp[j]
        return dp[n]""",
        "visible": [
            {"s": "aab"},
            {"s": "aaa"},
            {"s": "abcd"},
        ],
        "hidden": [
            {"s": "z"},
            {"s": "aa"},
            {"s": "ab"},
            {"s": "ababa"},
            {"s": "abbaabba"},
            {"s": "racecar"},
            {"s": "aabbccdd"},
            {"s": "a" * 20},
            {"s": _rng_str(3301, 20, "ab")},
        ],
    },
    # 34
    {
        "slug": "34-letter-case-permutation",
        "title": "Letter Case Permutation",
        "difficulty": "Easy",
        "subtopic": "Permutations",
        "leetcode": 784,
        "companies": ["Amazon", "Google", "Meta", "Microsoft"],
        "desc": "Given a string `s` consisting of lowercase English letters, uppercase English letters, and digits, you can transform every letter individually to be lowercase or uppercase to create another string. Return a list of all possible strings that can be formed. You may return the strings in any order.",
        "cons": [
            "1 <= s.length <= 12",
            "s consists of lowercase English letters, uppercase English letters, and digits.",
        ],
        "hints": [
            "Traverse the characters of `s` with index `idx`: if `s[idx]` is a digit, keep it fixed and move to `idx + 1`.",
            "If `s[idx]` is a letter, branch into two recursive calls — one with the lowercase form and one with the uppercase form.",
        ],
        "explanations": [
            "Toggling the two letters 'a' and 'b' yields 4 strings: [\"a1b2\", \"a1B2\", \"A1b2\", \"A1B2\"].",
            "Only 'z' is a letter, yielding [\"3z4\", \"3Z4\"].",
            "With no letters, only the original string \"12345\" can be formed.",
        ],
        "time": "O(n * 2^L)",
        "space": "O(n)",
        "compare": "sorted",
        "method": "letterCasePermutation",
        "params": [("s", "String")],
        "ret": "List<String>",
        "py": """        res: List[str] = []
        buf = list(s)
        n = len(buf)

        def dfs(idx: int) -> None:
            if idx == n:
                res.append("".join(buf))
                return
            ch = buf[idx]
            if ch.isalpha():
                buf[idx] = ch.lower()
                dfs(idx + 1)
                buf[idx] = ch.upper()
                dfs(idx + 1)
            else:
                dfs(idx + 1)

        dfs(0)
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        char[] buf = s.toCharArray();
        dfs(0, buf, res);
        return res;""",
        "java_helpers": """    private void dfs(int idx, char[] buf, List<String> res) {
        if (idx == buf.length) {
            res.add(new String(buf));
            return;
        }
        char ch = buf[idx];
        if (Character.isLetter(ch)) {
            buf[idx] = Character.toLowerCase(ch);
            dfs(idx + 1, buf, res);
            buf[idx] = Character.toUpperCase(ch);
            dfs(idx + 1, buf, res);
        } else {
            dfs(idx + 1, buf, res);
        }
    }""",
        "brute": """        choices = [[c.lower(), c.upper()] if c.isalpha() else [c] for c in s]
        return ["".join(p) for p in itertools.product(*choices)]""",
        "visible": [
            {"s": "a1b2"},
            {"s": "3z4"},
            {"s": "12345"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "A"},
            {"s": "z"},
            {"s": "C1"},
            {"s": "aBc"},
            {"s": "0123456789aB"},
            {"s": "a1B2c3D4e5F6"},
            {"s": "abcdefgh1234"},
            {"s": "AbCdEfGhIj12"},
        ],
    },
    # 35
    {
        "slug": "35-beautiful-arrangement",
        "title": "Beautiful Arrangement",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 526,
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "Suppose you have `n` integers labeled `1` through `n`. A permutation `perm` of the `n` integers (1-indexed) is considered a beautiful arrangement if for every index `i` (`1 <= i <= n`), either `perm[i]` is divisible by `i` or `i` is divisible by `perm[i]`. Given an integer `n`, return the total number of beautiful arrangements that can be constructed.",
        "cons": [
            "1 <= n <= 15",
        ],
        "hints": [
            "Use a bitmask `used` of length `n` to track which integers from `1..n` have already been placed; the current 1-indexed position is uniquely determined by `n - popcount(used)`.",
            "Memoize `dfs(used)` so each bitmask state is computed at most once, giving `O(n * 2^n)` time.",
        ],
        "explanations": [
            "For n = 1, only [1] exists and 1 % 1 == 0, returning 1.",
            "For n = 2, both [1, 2] and [2, 1] are beautiful arrangements, returning 2.",
            "For n = 3, the 3 beautiful arrangements are [1, 2, 3], [2, 1, 3], and [3, 2, 1].",
        ],
        "time": "O(n * 2^n)",
        "space": "O(2^n)",
        "method": "countArrangement",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        compat = [[] for _ in range(n + 1)]
        for pos in range(1, n + 1):
            for val in range(1, n + 1):
                if pos % val == 0 or val % pos == 0:
                    compat[pos].append(val - 1)

        @lru_cache(maxsize=None)
        def dfs(pos: int, mask: int) -> int:
            if pos == 0:
                return 1
            total = 0
            for bit_idx in compat[pos]:
                if not ((mask >> bit_idx) & 1):
                    total += dfs(pos - 1, mask | (1 << bit_idx))
            return total

        return dfs(n, 0)""",
        "java": """        int[][] compat = new int[n + 1][];
        for (int pos = 1; pos <= n; pos++) {
            int cnt = 0;
            for (int v = 1; v <= n; v++) {
                if (pos % v == 0 || v % pos == 0) cnt++;
            }
            compat[pos] = new int[cnt];
            int k = 0;
            for (int v = 1; v <= n; v++) {
                if (pos % v == 0 || v % pos == 0) compat[pos][k++] = v - 1;
            }
        }
        int[] memo = new int[1 << n];
        Arrays.fill(memo, -1);
        return dfs(n, 0, compat, memo);""",
        "java_helpers": """    private int dfs(int pos, int mask, int[][] compat, int[] memo) {
        if (pos == 0) return 1;
        if (memo[mask] != -1) return memo[mask];
        int total = 0;
        for (int bitIdx : compat[pos]) {
            if (((mask >> bitIdx) & 1) == 0) {
                total += dfs(pos - 1, mask | (1 << bitIdx), compat, memo);
            }
        }
        return memo[mask] = total;
    }""",
        "brute": """        used = [False] * (n + 1)

        def dfs(pos: int) -> int:
            if pos == 0:
                return 1
            total = 0
            for v in range(1, n + 1):
                if not used[v] and (pos % v == 0 or v % pos == 0):
                    used[v] = True
                    total += dfs(pos - 1)
                    used[v] = False
            return total

        return dfs(n)""",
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
            {"n": 12},
            {"n": 15},
        ],
    },
    # 36
    {
        "slug": "36-letter-tile-possibilities",
        "title": "Letter Tile Possibilities",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 1079,
        "companies": ["Google", "Amazon", "Microsoft", "Bloomberg"],
        "desc": "You have `n` tiles, where each tile has one uppercase English letter `tiles[i]` printed on it. Return the number of distinct non-empty sequences of letters you can form using the letters printed on those tiles, using each physical tile at most once per sequence.",
        "cons": [
            "1 <= tiles.length <= 7",
            "tiles consists only of uppercase English letters.",
        ],
        "hints": [
            "Count the frequency of each of the 26 uppercase letters instead of tracking individual tile indices, which automatically avoids duplicate permutations of identical letters.",
            "In your recursive function, for every letter with remaining count > 0, decrement its count, add `1 + dfs()` (counting the sequence ending here plus all extensions), and restore the count.",
        ],
        "explanations": [
            "The 8 distinct sequences from \"AAB\" are \"A\", \"B\", \"AA\", \"AB\", \"BA\", \"AAB\", \"ABA\", and \"BAA\".",
            "From \"AAABBC\", there are 188 distinct non-empty letter sequences.",
            "A single tile \"V\" yields only 1 sequence: \"V\".",
        ],
        "time": "O(n!)",
        "space": "O(n)",
        "method": "numTilePossibilities",
        "params": [("tiles", "String")],
        "ret": "int",
        "py": """        freq = [0] * 26
        for ch in tiles:
            freq[ord(ch) - 65] += 1

        def dfs() -> int:
            total = 0
            for i in range(26):
                if freq[i] > 0:
                    freq[i] -= 1
                    total += 1 + dfs()
                    freq[i] += 1
            return total

        return dfs()""",
        "java": """        int[] freq = new int[26];
        for (int i = 0; i < tiles.length(); i++) {
            freq[tiles.charAt(i) - 'A']++;
        }
        return dfs(freq);""",
        "java_helpers": """    private int dfs(int[] freq) {
        int total = 0;
        for (int i = 0; i < 26; i++) {
            if (freq[i] > 0) {
                freq[i]--;
                total += 1 + dfs(freq);
                freq[i]++;
            }
        }
        return total;
    }""",
        "brute": """        return sum(len(set(itertools.permutations(tiles, r))) for r in range(1, len(tiles) + 1))""",
        "visible": [
            {"tiles": "AAB"},
            {"tiles": "AAABBC"},
            {"tiles": "V"},
        ],
        "hidden": [
            {"tiles": "AA"},
            {"tiles": "AB"},
            {"tiles": "ZZZZZZZ"},
            {"tiles": "AABBCC"},
            {"tiles": "ABCDE"},
            {"tiles": "ABABABA"},
            {"tiles": "CDC"},
            {"tiles": "AABBCCD"},
            {"tiles": "ABCDEFG"},
        ],
    },
    # 37
    {
        "slug": "37-permutation-sequence",
        "title": "Permutation Sequence",
        "difficulty": "Hard",
        "subtopic": "Permutations",
        "leetcode": 60,
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": "The set `[1, 2, 3, ..., n]` contains a total of `n!` unique permutations. Listing all permutations in lexicographical order from `1` to `n!`, return the `k`-th permutation sequence (1-indexed) as a string of digits.",
        "cons": [
            "1 <= n <= 9",
            "1 <= k <= n!",
        ],
        "hints": [
            "There are `(n - 1)!` permutations starting with each candidate first digit, so dividing `k - 1` by `(n - 1)!` directly identifies which remaining digit goes first.",
            "Maintain a sorted list of unused digits `['1', ..., str(n)]`, pop the digit at index `k // fact`, update `k %= fact`, and repeat for each position in `O(n^2)` total time.",
        ],
        "explanations": [
            "The 6 permutations of 1..3 are \"123\", \"132\", \"213\", \"231\", \"312\", \"321\"; the 3rd is \"213\".",
            "For n = 4, k = 9, the 9th permutation in lexicographical order is \"2314\".",
            "For n = 3, k = 1, the 1st permutation is \"123\".",
        ],
        "time": "O(n^2)",
        "space": "O(n)",
        "method": "getPermutation",
        "params": [("n", "int"), ("k", "int")],
        "ret": "String",
        "py": """        digits = [str(i) for i in range(1, n + 1)]
        fact = 1
        for i in range(2, n):
            fact *= i
        k -= 1
        out: List[str] = []
        for rem in range(n - 1, -1, -1):
            idx = k // fact
            out.append(digits.pop(idx))
            k %= fact
            if rem > 0:
                fact //= rem
        return "".join(out)""",
        "java": """        List<Integer> digits = new ArrayList<>(n);
        int fact = 1;
        for (int i = 1; i <= n; i++) {
            digits.add(i);
            if (i < n) fact *= i;
        }
        k--;
        StringBuilder sb = new StringBuilder(n);
        for (int rem = n - 1; rem >= 0; rem--) {
            int idx = k / fact;
            sb.append(digits.remove(idx));
            k %= fact;
            if (rem > 0) fact /= rem;
        }
        return sb.toString();""",
        "brute": """        perm = next(itertools.islice(itertools.permutations(range(1, n + 1)), k - 1, k))
        return "".join(str(x) for x in perm)""",
        "visible": [
            {"n": 3, "k": 3},
            {"n": 4, "k": 9},
            {"n": 3, "k": 1},
        ],
        "hidden": [
            {"n": 1, "k": 1},
            {"n": 2, "k": 1},
            {"n": 2, "k": 2},
            {"n": 3, "k": 6},
            {"n": 4, "k": 24},
            {"n": 5, "k": 73},
            {"n": 7, "k": 2520},
            {"n": 9, "k": 181440},
            {"n": 9, "k": 362880},
        ],
    },
    # 38
    {
        "slug": "38-maximum-compatibility-score-sum",
        "title": "Maximum Compatibility Score Sum",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 1947,
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": "There is a survey consisting of `n` questions where each question's answer is `0` or `1`. You are given two `m x n` binary matrices `students` and `mentors`, where `students[i]` is the answer array of the `i`-th student and `mentors[j]` is the answer array of the `j`-th mentor. Each student must be assigned to exactly one distinct mentor. The compatibility score of a student-mentor pair is the number of questions on which they gave the same answer. Return the maximum possible sum of compatibility scores across all valid one-to-one assignments.",
        "cons": [
            "1 <= m, n <= 8",
            "students.length == mentors.length == m",
            "students[i].length == mentors[j].length == n",
            "students[i][k] and mentors[j][k] are either 0 or 1.",
        ],
        "hints": [
            "Precompute an `m x m` matrix `compat[i][j]` storing the number of matching answers between student `i` and mentor `j`.",
            "Use bitmask memoized recursion `dfs(mask)` where `mask` tracks which mentors are already assigned (so the next student is `popcount(mask)`), giving `O(m * 2^m + m^2 * n)` time.",
        ],
        "explanations": [
            "Assigning student 0->mentor 2 (score 3), student 1->mentor 1 (score 2), and student 2->mentor 0 (score 3) yields 3 + 2 + 3 = 8.",
            "Every pair has compatibility 0 because all students answered 0 and all mentors answered 1.",
            "Student 0 and mentor 0 match on 2 of the 3 questions, giving 2.",
        ],
        "time": "O(m * 2^m + m^2 * n)",
        "space": "O(2^m + m^2)",
        "method": "maxCompatibilitySum",
        "params": [("students", "int[][]"), ("mentors", "int[][]")],
        "ret": "int",
        "py": """        m = len(students)
        n = len(students[0])
        compat = [
            [sum(1 for k in range(n) if students[i][k] == mentors[j][k]) for j in range(m)]
            for i in range(m)
        ]

        @lru_cache(maxsize=None)
        def dfs(idx: int, mask: int) -> int:
            if idx == m:
                return 0
            best = 0
            for j in range(m):
                if not ((mask >> j) & 1):
                    val = compat[idx][j] + dfs(idx + 1, mask | (1 << j))
                    if val > best:
                        best = val
            return best

        return dfs(0, 0)""",
        "java": """        int m = students.length, n = students[0].length;
        int[][] compat = new int[m][m];
        for (int i = 0; i < m; i++) {
            for (int j = 0; j < m; j++) {
                int s = 0;
                for (int k = 0; k < n; k++) {
                    if (students[i][k] == mentors[j][k]) s++;
                }
                compat[i][j] = s;
            }
        }
        int[] memo = new int[1 << m];
        Arrays.fill(memo, -1);
        return dfs(0, 0, m, compat, memo);""",
        "java_helpers": """    private int dfs(int idx, int mask, int m, int[][] compat, int[] memo) {
        if (idx == m) return 0;
        if (memo[mask] != -1) return memo[mask];
        int best = 0;
        for (int j = 0; j < m; j++) {
            if (((mask >> j) & 1) == 0) {
                int val = compat[idx][j] + dfs(idx + 1, mask | (1 << j), m, compat, memo);
                if (val > best) best = val;
            }
        }
        return memo[mask] = best;
    }""",
        "brute": """        m = len(students)
        n = len(students[0])
        best = 0
        for perm in itertools.permutations(range(m)):
            total = 0
            for i, j in enumerate(perm):
                for k in range(n):
                    if students[i][k] == mentors[j][k]:
                        total += 1
            if total > best:
                best = total
        return best""",
        "visible": [
            {
                "students": [[1, 1, 0], [1, 0, 1], [0, 0, 1]],
                "mentors": [[1, 0, 0], [0, 0, 1], [1, 1, 0]],
            },
            {
                "students": [[0, 0], [0, 0], [0, 0]],
                "mentors": [[1, 1], [1, 1], [1, 1]],
            },
            {
                "students": [[1, 0, 1]],
                "mentors": [[1, 1, 1]],
            },
        ],
        "hidden": [
            {"students": [[0]], "mentors": [[0]]},
            {"students": [[0]], "mentors": [[1]]},
            {"students": [[1, 1], [0, 0]], "mentors": [[0, 0], [1, 1]]},
            {"students": [[1, 1, 1, 1], [1, 1, 1, 1]], "mentors": [[1, 1, 1, 1], [1, 1, 1, 1]]},
            {
                "students": [[1, 0, 1, 0], [0, 1, 0, 1], [1, 1, 0, 0], [0, 0, 1, 1]],
                "mentors": [[0, 0, 1, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 1, 0, 0]],
            },
            {
                "students": _rng_bin_matrix(3801, 5, 6, 0.5),
                "mentors": _rng_bin_matrix(3802, 5, 6, 0.5),
            },
            {
                "students": _rng_bin_matrix(3803, 6, 8, 0.4),
                "mentors": _rng_bin_matrix(3804, 6, 8, 0.6),
            },
            {
                "students": _rng_bin_matrix(3805, 7, 7, 0.5),
                "mentors": _rng_bin_matrix(3806, 7, 7, 0.5),
            },
            {
                "students": _rng_bin_matrix(3807, 8, 8, 0.5),
                "mentors": _rng_bin_matrix(3808, 8, 8, 0.5),
            },
        ],
    },
    # 39
    {
        "slug": "39-construct-lexicographically-largest-valid-sequence",
        "title": "Construct the Lexicographically Largest Valid Sequence",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 1718,
        "companies": ["Google", "Meta", "Amazon", "Adobe"],
        "desc": "Given a positive integer `n`, construct an integer array of length `2 * n - 1` that satisfies all of the following conditions: the integer `1` occurs once in the sequence; each integer `i` between `2` and `n` inclusive occurs twice in the sequence; and for every integer `i` between `2` and `n`, the distance between the two occurrences of `i` (the absolute difference of their indices) is exactly `i`. Return the lexicographically largest valid sequence. A valid sequence is guaranteed to exist for every `n` within the constraints.",
        "cons": [
            "1 <= n <= 20",
        ],
        "hints": [
            "Fill the array strictly from left to right: skip already-filled indices and try placing the largest unused number `v` from `n` down to `1` at the current empty index `idx`.",
            "If `v == 1`, only `res[idx]` is filled; if `v >= 2`, both `res[idx]` and `res[idx + v]` must be within bounds and empty. Because you try larger values first at every leftmost index, the first complete assignment found is guaranteed to be lexicographically largest.",
        ],
        "explanations": [
            "For n = 3, [3, 1, 2, 3, 2] has 3s at indices 0 and 3 (distance 3), 2s at indices 2 and 4 (distance 2), and 1 once.",
            "For n = 5, [5, 3, 1, 4, 3, 5, 2, 4, 2] is the lexicographically largest valid sequence.",
            "For n = 1, the only valid sequence of length 1 is [1].",
        ],
        "time": "O(n!)",
        "space": "O(n)",
        "method": "constructDistancedSequence",
        "params": [("n", "int")],
        "ret": "int[]",
        "py": """        length = 2 * n - 1
        res = [0] * length
        used = [False] * (n + 1)

        def dfs(idx: int) -> bool:
            while idx < length and res[idx] != 0:
                idx += 1
            if idx == length:
                return True
            for v in range(n, 0, -1):
                if used[v]:
                    continue
                if v == 1:
                    res[idx] = 1
                    used[1] = True
                    if dfs(idx + 1):
                        return True
                    res[idx] = 0
                    used[1] = False
                elif idx + v < length and res[idx + v] == 0:
                    res[idx] = res[idx + v] = v
                    used[v] = True
                    if dfs(idx + 1):
                        return True
                    res[idx] = res[idx + v] = 0
                    used[v] = False
            return False

        dfs(0)
        return res""",
        "java": """        int[] res = new int[2 * n - 1];
        boolean[] used = new boolean[n + 1];
        dfs(0, n, res, used);
        return res;""",
        "java_helpers": """    private boolean dfs(int idx, int n, int[] res, boolean[] used) {
        int len = res.length;
        while (idx < len && res[idx] != 0) idx++;
        if (idx == len) return true;
        for (int v = n; v >= 1; v--) {
            if (used[v]) continue;
            if (v == 1) {
                res[idx] = 1;
                used[1] = true;
                if (dfs(idx + 1, n, res, used)) return true;
                res[idx] = 0;
                used[1] = false;
            } else if (idx + v < len && res[idx + v] == 0) {
                res[idx] = v;
                res[idx + v] = v;
                used[v] = true;
                if (dfs(idx + 1, n, res, used)) return true;
                res[idx] = 0;
                res[idx + v] = 0;
                used[v] = false;
            }
        }
        return false;
    }""",
        "brute": """        length = 2 * n - 1
        if n <= 6:
            best: List[int] = []
            cur = [0] * length

            def all_dfs(idx: int, mask: int) -> None:
                nonlocal best
                while idx < length and cur[idx] != 0:
                    idx += 1
                if idx == length:
                    if cur > best:
                        best = cur.copy()
                    return
                for v in range(1, n + 1):
                    if (mask >> v) & 1:
                        continue
                    if v == 1:
                        cur[idx] = 1
                        all_dfs(idx + 1, mask | 2)
                        cur[idx] = 0
                    elif idx + v < length and cur[idx + v] == 0:
                        cur[idx] = cur[idx + v] = v
                        all_dfs(idx + 1, mask | (1 << v))
                        cur[idx] = cur[idx + v] = 0

            all_dfs(0, 0)
            return best

        ans = [0] * length

        def fast_dfs(idx: int, mask: int) -> bool:
            while idx < length and ans[idx] != 0:
                idx += 1
            if idx == length:
                return True
            for v in range(n, 0, -1):
                if (mask >> v) & 1:
                    continue
                if v == 1:
                    ans[idx] = 1
                    if fast_dfs(idx + 1, mask | 2):
                        return True
                    ans[idx] = 0
                elif idx + v < length and ans[idx + v] == 0:
                    ans[idx] = ans[idx + v] = v
                    if fast_dfs(idx + 1, mask | (1 << v)):
                        return True
                    ans[idx] = ans[idx + v] = 0
            return False

        assert fast_dfs(0, 0)
        assert ans.count(1) == 1
        for v in range(2, n + 1):
            p = [i for i, x in enumerate(ans) if x == v]
            assert len(p) == 2 and p[1] - p[0] == v
        return ans""",
        "visible": [
            {"n": 3},
            {"n": 5},
            {"n": 1},
        ],
        "hidden": [
            {"n": 2},
            {"n": 4},
            {"n": 6},
            {"n": 7},
            {"n": 8},
            {"n": 10},
            {"n": 12},
            {"n": 15},
            {"n": 20},
        ],
    },
    # 40
    {
        "slug": "40-number-of-squareful-arrays",
        "title": "Number of Squareful Arrays",
        "difficulty": "Hard",
        "subtopic": "Permutations",
        "leetcode": 996,
        "companies": ["Google", "Meta", "Amazon", "Goldman Sachs"],
        "desc": "An integer array is called squareful if the sum of every pair of adjacent elements is a perfect square. Given an integer array `nums` (which may contain duplicates), return the number of distinct permutations of `nums` that are squareful. Two permutations `perm1` and `perm2` are different if and only if there exists an index `i` such that `perm1[i] != perm2[i]`. A single-element array has no adjacent pairs and is considered squareful (returning `1`).",
        "cons": [
            "1 <= nums.length <= 12",
            "0 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Count the frequency of each distinct value in `nums` and build an adjacency list connecting distinct values `u` and `v` whenever `u + v` is a perfect square (use 64-bit arithmetic to avoid overflow).",
            "Run DFS starting from every distinct value, traversing only edges to neighbors with remaining frequency > 0; tracking frequencies naturally counts only distinct permutations.",
        ],
        "explanations": [
            "The 2 squareful permutations of [1, 17, 8] are [1, 8, 17] (1+8=9, 8+17=25) and [17, 8, 1].",
            "The only distinct permutation of [2, 2, 2] is [2, 2, 2], where every adjacent sum is 4 = 2^2, giving 1.",
            "For [1, 2, 3], no ordering makes every adjacent sum a perfect square, returning 0.",
        ],
        "time": "O(n!)",
        "space": "O(n^2)",
        "method": "numSquarefulPerms",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        freq = Counter(nums)
        uniq = list(freq.keys())
        adj: dict[int, List[int]] = {u: [] for u in uniq}
        for u in uniq:
            for v in uniq:
                r = math.isqrt(u + v)
                if r * r == u + v:
                    adj[u].append(v)

        def dfs(last: int, left: int) -> int:
            if left == 0:
                return 1
            total = 0
            for nxt in adj[last]:
                if freq[nxt] > 0:
                    freq[nxt] -= 1
                    total += dfs(nxt, left - 1)
                    freq[nxt] += 1
            return total

        ans = 0
        for u in uniq:
            freq[u] -= 1
            ans += dfs(u, n - 1)
            freq[u] += 1
        return ans""",
        "java": """        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : nums) freq.merge(x, 1, Integer::sum);
        Map<Integer, List<Integer>> adj = new HashMap<>();
        for (int u : freq.keySet()) {
            List<Integer> list = new ArrayList<>();
            for (int v : freq.keySet()) {
                long s = (long) u + v;
                long r = (long) Math.sqrt(s);
                if (r * r == s) list.add(v);
            }
            adj.put(u, list);
        }
        int ans = 0;
        for (int u : freq.keySet()) {
            freq.put(u, freq.get(u) - 1);
            ans += dfs(u, n - 1, freq, adj);
            freq.put(u, freq.get(u) + 1);
        }
        return ans;""",
        "java_helpers": """    private int dfs(int last, int left, Map<Integer, Integer> freq, Map<Integer, List<Integer>> adj) {
        if (left == 0) return 1;
        int total = 0;
        for (int nxt : adj.get(last)) {
            int c = freq.get(nxt);
            if (c > 0) {
                freq.put(nxt, c - 1);
                total += dfs(nxt, left - 1, freq, adj);
                freq.put(nxt, c);
            }
        }
        return total;
    }""",
        "brute": """        n = len(nums)
        ok = [[False] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                r = math.isqrt(nums[i] + nums[j])
                ok[i][j] = r * r == nums[i] + nums[j]

        dp = [[0] * n for _ in range(1 << n)]
        for i in range(n):
            dp[1 << i][i] = 1
        for mask in range(1, 1 << n):
            for last in range(n):
                ways = dp[mask][last]
                if not ways:
                    continue
                for nxt in range(n):
                    if not ((mask >> nxt) & 1) and ok[last][nxt]:
                        dp[mask | (1 << nxt)][nxt] += ways
        total = sum(dp[(1 << n) - 1])
        for c in Counter(nums).values():
            total //= math.factorial(c)
        return total""",
        "visible": [
            {"nums": [1, 17, 8]},
            {"nums": [2, 2, 2]},
            {"nums": [1, 2, 3]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [5]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [1, 1, 8, 1, 8]},
            {"nums": [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2]},
            {"nums": [999999999, 1, 999999999, 1]},
            {"nums": [1, 8, 17, 19, 6, 3]},
            {"nums": [0, 1, 3, 6, 10, 15, 21, 28, 36]},
            {"nums": [1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78]},
        ],
    },
    # 41
    {
        "slug": "41-count-derangements",
        "title": "Count Derangements",
        "difficulty": "Easy",
        "subtopic": "Permutations",
        "companies": ["Google", "Amazon", "Goldman Sachs", "Bloomberg"],
        "desc": "Given a positive integer `n`, return the number of derangements of the integers `1` through `n` — that is, permutations `perm` of `1..n` (1-indexed) such that no element appears in its original position (`perm[i] != i` for every `1 <= i <= n`).",
        "cons": [
            "1 <= n <= 12",
        ],
        "hints": [
            "Consider where element `1` can go: there are `n - 1` choices `k != 1`. Either element `k` goes to position `1` (leaving `D(n - 2)` ways for the rest), or element `k` does not go to position `1` (leaving `D(n - 1)` ways).",
            "This gives the recurrence `D(n) = (n - 1) * (D(n - 1) + D(n - 2))` with base cases `D(1) = 0` and `D(2) = 1`, computable in `O(n)` time and `O(1)` space.",
        ],
        "explanations": [
            "For n = 1, the only permutation [1] fixes position 1, so there are 0 derangements.",
            "For n = 3, the 2 derangements are [2, 3, 1] and [3, 1, 2].",
            "For n = 4, there are D(4) = 3 * (2 + 1) = 9 derangements.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countDerangements",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        if n == 1:
            return 0
        if n == 2:
            return 1
        prev2, prev1 = 0, 1
        for i in range(3, n + 1):
            prev2, prev1 = prev1, (i - 1) * (prev1 + prev2)
        return prev1""",
        "java": """        if (n == 1) return 0;
        if (n == 2) return 1;
        int prev2 = 0, prev1 = 1;
        for (int i = 3; i <= n; i++) {
            int cur = (i - 1) * (prev1 + prev2);
            prev2 = prev1;
            prev1 = cur;
        }
        return prev1;""",
        "brute": """        fn = math.factorial(n)
        return sum((fn // math.factorial(k)) * (-1 if k & 1 else 1) for k in range(n + 1))""",
        "visible": [
            {"n": 1},
            {"n": 3},
            {"n": 4},
        ],
        "hidden": [
            {"n": 2},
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
    # 42
    {
        "slug": "42-kth-lexicographical-happy-string",
        "title": "The k-th Lexicographical String of All Happy Strings of Length n",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 1415,
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "A happy string is a string that consists only of characters from `{'a', 'b', 'c'}` and satisfies `s[i] != s[i + 1]` for every `0 <= i < s.length - 1`. Given two integers `n` and `k`, consider all happy strings of length `n` sorted in lexicographical order. Return the `k`-th string (1-indexed) of this list, or return an empty string `\"\"` if there are fewer than `k` happy strings of length `n`.",
        "cons": [
            "1 <= n <= 10",
            "1 <= k <= 100",
        ],
        "hints": [
            "There are `3 * 2^(n - 1)` happy strings of length `n`: `2^(n - 1)` starting with `'a'`, `2^(n - 1)` starting with `'b'`, and `2^(n - 1)` starting with `'c'`.",
            "If `k > 3 * 2^(n - 1)`, return `\"\"`. Otherwise determine each character directly in `O(n)` time by dividing `k - 1` by the current subtree size `2^(remaining - 1)`.",
        ],
        "explanations": [
            "The happy strings of length 1 are [\"a\", \"b\", \"c\"]; the 3rd is \"c\".",
            "There are only 3 happy strings of length 1, so k = 4 returns \"\".",
            "The 9th happy string of length 3 in lexicographical order is \"cab\".",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "getHappyString",
        "params": [("n", "int"), ("k", "int")],
        "ret": "String",
        "py": """        block = 1 << (n - 1)
        if k > 3 * block:
            return ""
        k -= 1
        chars = ["a", "b", "c"]
        out = [chars[k // block]]
        k %= block
        for _ in range(n - 1):
            block >>= 1
            opts = [c for c in chars if c != out[-1]]
            out.append(opts[k // block])
            k %= block
        return "".join(out)""",
        "java": """        int block = 1 << (n - 1);
        if (k > 3 * block) return "";
        k--;
        char[] all = {'a', 'b', 'c'};
        StringBuilder sb = new StringBuilder(n);
        char prev = all[k / block];
        sb.append(prev);
        k %= block;
        for (int i = 1; i < n; i++) {
            block >>= 1;
            int pick = k / block;
            k %= block;
            int seen = 0;
            for (char c : all) {
                if (c != prev) {
                    if (seen == pick) {
                        prev = c;
                        sb.append(c);
                        break;
                    }
                    seen++;
                }
            }
        }
        return sb.toString();""",
        "brute": """        res: List[str] = []
        buf: List[str] = []

        def dfs() -> None:
            if len(buf) == n:
                res.append("".join(buf))
                return
            for ch in ("a", "b", "c"):
                if not buf or buf[-1] != ch:
                    buf.append(ch)
                    dfs()
                    buf.pop()

        dfs()
        return res[k - 1] if k <= len(res) else "" """,
        "visible": [
            {"n": 1, "k": 3},
            {"n": 1, "k": 4},
            {"n": 3, "k": 9},
        ],
        "hidden": [
            {"n": 1, "k": 1},
            {"n": 2, "k": 1},
            {"n": 2, "k": 6},
            {"n": 2, "k": 7},
            {"n": 3, "k": 12},
            {"n": 3, "k": 13},
            {"n": 5, "k": 24},
            {"n": 10, "k": 1},
            {"n": 10, "k": 100},
        ],
    },
    # 43
    {
        "slug": "43-construct-smallest-number-from-di-string",
        "title": "Construct Smallest Number From DI String",
        "difficulty": "Medium",
        "subtopic": "Permutations",
        "leetcode": 2375,
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": "You are given a 0-indexed string `pattern` of length `n` consisting of the characters `'I'` (meaning increasing) and `'D'` (meaning decreasing). Construct a 0-indexed string `num` of length `n + 1` using digits `'1'` through `'9'`, where each digit is used at most once, such that for every `0 <= i < n`: if `pattern[i] == 'I'`, then `num[i] < num[i + 1]`; and if `pattern[i] == 'D'`, then `num[i] > num[i + 1]`. Return the lexicographically smallest possible string `num` that satisfies all conditions.",
        "cons": [
            "1 <= pattern.length <= 8",
            "pattern consists only of the characters 'I' and 'D'.",
        ],
        "hints": [
            "To minimize `num` lexicographically, we should use the smallest available digits `'1'..'n+1'` and reverse only the maximal decreasing (`'D'`) runs.",
            "Push each digit `i + 1` (`0 <= i <= n`) onto a stack; whenever `i == n` or `pattern[i] == 'I'`, pop and append everything currently on the stack to the result.",
        ],
        "explanations": [
            "For \"IIIDIDDD\", reversing the decreasing runs yields \"123549876\".",
            "For \"DDD\", the 4 digits must strictly decrease, giving \"4321\".",
            "For \"I\", the smallest increasing pair of digits is \"12\".",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "smallestNumber",
        "params": [("pattern", "String")],
        "ret": "String",
        "py": """        n = len(pattern)
        stack: List[str] = []
        out: List[str] = []
        for i in range(n + 1):
            stack.append(str(i + 1))
            if i == n or pattern[i] == "I":
                while stack:
                    out.append(stack.pop())
        return "".join(out)""",
        "java": """        int n = pattern.length();
        StringBuilder sb = new StringBuilder(n + 1);
        int[] stack = new int[n + 1];
        int top = 0;
        for (int i = 0; i <= n; i++) {
            stack[top++] = i + 1;
            if (i == n || pattern.charAt(i) == 'I') {
                while (top > 0) sb.append(stack[--top]);
            }
        }
        return sb.toString();""",
        "brute": """        n = len(pattern)
        used = [False] * 10
        path: List[int] = []

        def dfs(idx: int) -> bool:
            if idx == n + 1:
                return True
            for d in range(1, n + 2):
                if used[d]:
                    continue
                if idx > 0:
                    if pattern[idx - 1] == "I" and path[-1] >= d:
                        continue
                    if pattern[idx - 1] == "D" and path[-1] <= d:
                        continue
                used[d] = True
                path.append(d)
                if dfs(idx + 1):
                    return True
                path.pop()
                used[d] = False
            return False

        dfs(0)
        return "".join(str(d) for d in path)""",
        "visible": [
            {"pattern": "IIIDIDDD"},
            {"pattern": "DDD"},
            {"pattern": "I"},
        ],
        "hidden": [
            {"pattern": "D"},
            {"pattern": "IIIIIIII"},
            {"pattern": "DDDDDDDD"},
            {"pattern": "IDIDIDID"},
            {"pattern": "DIDIDIDI"},
            {"pattern": "IIDD"},
            {"pattern": "DDII"},
            {"pattern": "IDDDIIID"},
            {"pattern": "DDIIDDII"},
        ],
    },
    # 44
    {
        "slug": "44-special-permutations",
        "title": "Special Permutations",
        "difficulty": "Hard",
        "subtopic": "Permutations",
        "leetcode": 2741,
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": "You are given a 0-indexed integer array `nums` containing `n` distinct positive integers. A permutation of `nums` is called special if for every index `0 <= i < n - 1`, either `nums[i] % nums[i + 1] == 0` or `nums[i + 1] % nums[i] == 0`. Return the total number of special permutations modulo `10^9 + 7`.",
        "cons": [
            "2 <= nums.length <= 14",
            "1 <= nums[i] <= 10^9",
            "All elements of nums are distinct.",
        ],
        "hints": [
            "Build an undirected compatibility graph where `i` and `j` share an edge iff `nums[i] % nums[j] == 0` or `nums[j] % nums[i] == 0`.",
            "Count Hamiltonian paths in this graph using bitmask dynamic programming (or memoized recursion) on state `(mask, last)` in `O(n^2 * 2^n)` time, taking results modulo `10^9 + 7`.",
        ],
        "explanations": [
            "The 2 special permutations of [2, 3, 6] are [2, 6, 3] and [3, 6, 2].",
            "The 2 special permutations of [1, 4, 3] are [3, 1, 4] and [4, 1, 3].",
            "No two elements of [2, 3, 5] divide each other, so there are 0 special permutations.",
        ],
        "time": "O(n^2 * 2^n)",
        "space": "O(n * 2^n)",
        "method": "specialPerm",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        MOD = 1_000_000_007
        n = len(nums)
        adj = [
            [(j, 1 << j) for j in range(n) if i != j and (nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0)]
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
                if not ways:
                    continue
                for nxt, bit in adj[last]:
                    if not (mask & bit):
                        nrow = dp[mask | bit]
                        v = nrow[nxt] + ways
                        nrow[nxt] = v - MOD if v >= MOD else v

        return sum(dp[full]) % MOD""",
        "java": """        final int MOD = 1_000_000_007;
        int n = nums.length;
        int[] adj = new int[n];
        for (int i = 0; i < n; i++) {
            int m = 0;
            for (int j = 0; j < n; j++) {
                if (i != j && (nums[i] % nums[j] == 0 || nums[j] % nums[i] == 0)) {
                    m |= (1 << j);
                }
            }
            adj[i] = m;
        }
        int full = (1 << n) - 1;
        int[][] dp = new int[1 << n][n];
        for (int i = 0; i < n; i++) dp[1 << i][i] = 1;
        for (int mask = 1; mask < full; mask++) {
            int rem = full ^ mask;
            for (int last = 0; last < n; last++) {
                int ways = dp[mask][last];
                if (ways == 0) continue;
                int cand = adj[last] & rem;
                while (cand != 0) {
                    int lsb = cand & -cand;
                    int nxt = Integer.numberOfTrailingZeros(lsb);
                    int nmask = mask | lsb;
                    int v = dp[nmask][nxt] + ways;
                    dp[nmask][nxt] = v >= MOD ? v - MOD : v;
                    cand ^= lsb;
                }
            }
        }
        long ans = 0;
        for (int i = 0; i < n; i++) ans += dp[full][i];
        return (int) (ans % MOD);""",
        "brute": """        MOD = 1_000_000_007
        n = len(nums)
        adj = [
            [j for j in range(n) if i != j and (nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0)]
            for i in range(n)
        ]
        full = (1 << n) - 1

        @lru_cache(maxsize=None)
        def dfs(mask: int, last: int) -> int:
            if mask == full:
                return 1
            total = 0
            for nxt in adj[last]:
                if not ((mask >> nxt) & 1):
                    total = (total + dfs(mask | (1 << nxt), nxt)) % MOD
            return total

        ans = 0
        for i in range(n):
            ans = (ans + dfs(1 << i, i)) % MOD
        return ans""",
        "visible": [
            {"nums": [2, 3, 6]},
            {"nums": [1, 4, 3]},
            {"nums": [2, 3, 5]},
        ],
        "hidden": [
            {"nums": [2, 4]},
            {"nums": [3, 5]},
            {"nums": [1, 2, 4, 8]},
            {"nums": [2, 6, 3, 12, 4, 1]},
            {"nums": [1000000000, 500000000, 250000000, 125000000]},
            {"nums": [1, 2, 3, 4, 6, 8, 12, 24]},
            {"nums": [2, 4, 6, 12, 18, 36, 72, 3, 9, 27]},
            {"nums": [1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]},
            {"nums": [1, 2, 3, 5, 7, 6, 10, 14, 15, 21, 30, 42, 4, 9]},
        ],
    },
]


def main() -> None:
    expected_prefixes = list(range(17, 45))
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
        if p["slug"] == "28-generate-all-binary-strings":
            assert len(p["visible"]) == 2 and len(p["hidden"]) == 8, f"Bad test counts in {p['slug']}"
        else:
            assert len(p["visible"]) == 3, f"Expected 3 visible tests: {p['slug']}"
            assert len(p["hidden"]) == 9, f"Expected 9 hidden tests: {p['slug']}"
        assert len(p["explanations"]) == len(p["visible"]), f"Explanation count mismatch: {p['slug']}"

        seen_inputs = set()
        for t in p["visible"] + p["hidden"]:
            key = json.dumps(t, sort_keys=True)
            assert key not in seen_inputs, f"Duplicate test input in {p['slug']}"
            seen_inputs.add(key)

        if p["slug"] == "31-maximum-points-in-an-archery-competition":
            for t in p["visible"] + p["hidden"]:
                assert len(t["aliceArrows"]) == 12
                assert sum(t["aliceArrows"]) == t["numArrows"], f"Arrow sum mismatch: {t}"

        if p["slug"] == "37-permutation-sequence":
            for t in p["visible"] + p["hidden"]:
                assert 1 <= t["n"] <= 9 and 1 <= t["k"] <= math.factorial(t["n"]), f"Bad k: {t}"

        if p["slug"] == "44-special-permutations":
            for t in p["visible"] + p["hidden"]:
                nums = t["nums"]
                assert 2 <= len(nums) <= 14 and len(set(nums)) == len(nums), f"Bad nums: {t}"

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

    print(f"Generated {len(TASKS)} recursion-backtracking problems (17-44) cleanly.")


if __name__ == "__main__":
    main()
