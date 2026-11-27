#!/usr/bin/env python3
"""Generate two-pointers problems 73-100 (Batch 3) for AlgoPlay."""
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


def _rand_ab(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("ab") for _ in range(n))


def _rand_01(n: int, seed: int) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice("01") for _ in range(n))


def _rand_ints(n: int, lo: int, hi: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return [rng.randint(lo, hi) for _ in range(n)]


def _rand_perm(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    arr = list(range(n))
    rng.shuffle(arr)
    return arr


def _make_rho_graph(n: int, tail_len: int, cycle_len: int, seed: int) -> tuple[list[int], int]:
    """Build a deterministic functional graph of size n with a rho component from start."""
    rng = random.Random(seed)
    order = list(range(n))
    rng.shuffle(order)
    next_idx = [0] * n
    # Build main rho component on order[0 .. tail_len + cycle_len - 1]
    total_main = tail_len + cycle_len
    for i in range(total_main - 1):
        next_idx[order[i]] = order[i + 1]
    next_idx[order[total_main - 1]] = order[tail_len]
    # Remaining nodes form independent small cycles or point elsewhere
    rem = order[total_main:]
    for i, node in enumerate(rem):
        next_idx[node] = rem[(i + 1) % len(rem)]
    return next_idx, order[0]


def _make_two_runner_graph(n: int, same_cycle: bool, seed: int) -> tuple[list[int], int, int]:
    rng = random.Random(seed)
    order = list(range(n))
    rng.shuffle(order)
    next_idx = [0] * n
    if same_cycle:
        # Cycle of length n // 2, two disjoint tails feeding into it
        cyc = n // 2
        t1 = (n - cyc) // 2
        t2 = n - cyc - t1
        # Cycle is order[0..cyc-1]
        for i in range(cyc):
            next_idx[order[i]] = order[(i + 1) % cyc]
        # Tail 1: order[cyc .. cyc+t1-1] -> order[0]
        for i in range(t1 - 1):
            next_idx[order[cyc + i]] = order[cyc + i + 1]
        if t1 > 0:
            next_idx[order[cyc + t1 - 1]] = order[0]
        # Tail 2: order[cyc+t1 .. n-1] -> order[cyc // 3]
        for i in range(t2 - 1):
            next_idx[order[cyc + t1 + i]] = order[cyc + t1 + i + 1]
        if t2 > 0:
            next_idx[order[n - 1]] = order[cyc // 3]
        s1 = order[cyc] if t1 > 0 else order[0]
        s2 = order[cyc + t1] if t2 > 0 else order[cyc // 3]
        return next_idx, s1, s2
    else:
        # Two disjoint rho components
        half = n // 2
        c1 = half // 2
        for i in range(half - 1):
            next_idx[order[i]] = order[i + 1]
        next_idx[order[half - 1]] = order[half - c1]
        c2 = (n - half) // 2
        for i in range(half, n - 1):
            next_idx[order[i]] = order[i + 1]
        next_idx[order[n - 1]] = order[n - c2]
        return next_idx, order[0], order[half]


def _rand_sorted_dups(n: int, max_val: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    return sorted(rng.randint(-max_val, max_val) for _ in range(n))


def _rand_runs_str(num_runs: int, seed: int) -> str:
    rng = random.Random(seed)
    parts = []
    prev = ""
    for _ in range(num_runs):
        ch = rng.choice("abcdefghij")
        while ch == prev:
            ch = rng.choice("abcdefghij")
        prev = ch
        parts.append(ch * rng.randint(1, 25))
    return "".join(parts)


def _rand_sentence(words: int, seed: int) -> str:
    rng = random.Random(seed)
    alpha = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    parts = [" " * rng.randint(0, 5)]
    for i in range(words):
        wlen = rng.randint(1, 8)
        parts.append("".join(rng.choice(alpha) for _ in range(wlen)))
        if i + 1 < words:
            parts.append(" " * rng.randint(1, 6))
    parts.append(" " * rng.randint(0, 5))
    return "".join(parts)


def _rand_sorted_unique(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    arr = [-5000]
    for _ in range(n - 1):
        step = 1 if rng.random() < 0.65 else rng.randint(2, 7)
        arr.append(arr[-1] + step)
    return arr


def _rand_alt_array(n: int, seed: int) -> list[int]:
    rng = random.Random(seed)
    arr = []
    while len(arr) < n:
        if rng.random() < 0.35:
            base = rng.randint(1, 500)
            run = rng.randint(2, 18)
            for k in range(run):
                if len(arr) < n:
                    arr.append(base + (k & 1))
        else:
            arr.append(rng.randint(1, 1000))
    return arr


_STRESS_75_NUMS = _rand_ints(2000, 1, 50, 7501)
_STRESS_75_X = sum(_STRESS_75_NUMS[:310]) + sum(_STRESS_75_NUMS[-290:])

_STRESS_80_NEXT, _STRESS_80_START = _make_rho_graph(2500, 900, 1100, 8001)
_STRESS_81_NEXT, _STRESS_81_START = _make_rho_graph(2500, 1234, 777, 8101)
_STRESS_82_NEXT, _STRESS_82_START = _make_rho_graph(2500, 1420, 650, 8201)
_STRESS_86_NEXT, _STRESS_86_START = _make_rho_graph(2500, 850, 1150, 8601)
_STRESS_100_SAME_NEXT, _STRESS_100_SAME_S1, _STRESS_100_SAME_S2 = _make_two_runner_graph(2500, True, 10001)
_STRESS_100_DIFF_NEXT, _STRESS_100_DIFF_S1, _STRESS_100_DIFF_S2 = _make_two_runner_graph(2500, False, 10002)

TASKS = [
    # ------------------------------------------------------------------
    # 73-76: Partition Pointers
    # ------------------------------------------------------------------
    {
        "slug": "73-minimum-deletions-to-make-string-balanced",
        "title": "Minimum Deletions to Make String Balanced",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Microsoft", "Amazon", "Google"],
        "desc": "You are given a string `s` consisting only of the characters `'a'` and `'b'`. A string is considered balanced if there is no pair of indices `(i, j)` such that `0 <= i < j < s.length`, `s[i] == 'b'`, and `s[j] == 'a'`. Return the minimum number of character deletions needed to make `s` balanced.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s[i] is either 'a' or 'b'."
        ],
        "hints": [
            "A balanced string consists of some number of 'a's followed by some number of 'b's, separated by a partition boundary.",
            "Sweep the partition boundary from left to right while maintaining `leftB` (count of 'b' on the left) and `rightA` (count of 'a' on the right); the cost at each split is `leftB + rightA`."
        ],
        "explanations": [
            "Delete the 'b' at index 2 and the 'a' at index 6 to obtain \"aabbbb\", which requires 2 deletions.",
            "Delete the first two 'b' characters to obtain \"aaaaabb\", which requires 2 deletions.",
            "The string \"aaabbb\" already has all 'a's before all 'b's, so 0 deletions are needed."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minimumDeletions",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        right_a = s.count('a')
        left_b = 0
        ans = right_a
        for ch in s:
            if ch == 'a':
                right_a -= 1
            else:
                left_b += 1
            if left_b + right_a < ans:
                ans = left_b + right_a
        return ans""",
        "java": """        int rightA = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'a') {
                rightA++;
            }
        }
        int leftB = 0;
        int ans = rightA;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == 'a') {
                rightA--;
            } else {
                leftB++;
            }
            if (leftB + rightA < ans) {
                ans = leftB + rightA;
            }
        }
        return ans;""",
        "visible": [
            {"s": "aababbab"},
            {"s": "bbaaaaabb"},
            {"s": "aaabbb"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "b"},
            {"s": "ba"},
            {"s": "ab"},
            {"s": "aaaaa"},
            {"s": "bbbbb"},
            {"s": "abababab"},
            {"s": "bbbbaaaa"},
            {"s": _rand_ab(2500, 7301)},
        ],
    },
    {
        "slug": "74-flip-string-to-monotone-increasing",
        "title": "Flip String to Monotone Increasing",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": "A binary string is monotone increasing if it consists of zero or more `'0'`s followed by zero or more `'1'`s. You are given a binary string `s`. In one operation you may flip any `'0'` to `'1'` or any `'1'` to `'0'`. Return the minimum number of flips required to make `s` monotone increasing.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s[i] is either '0' or '1'."
        ],
        "hints": [
            "Every monotone increasing string has a partition index where all characters before it become '0' and all characters from it onward become '1'.",
            "Track the count of '1's to the left of the partition and '0's to the right; their sum is the exact flip cost for that split."
        ],
        "explanations": [
            "Flip the last '0' to '1' to get \"00111\", taking 1 flip.",
            "Flip two characters to obtain \"011111\" (or \"000111\"), taking 2 flips.",
            "Flip the two '1's to '0' to obtain \"00000000\", taking 2 flips."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minFlipsMonoIncr",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        right_zeros = s.count('0')
        left_ones = 0
        ans = right_zeros
        for ch in s:
            if ch == '0':
                right_zeros -= 1
            else:
                left_ones += 1
            if left_ones + right_zeros < ans:
                ans = left_ones + right_zeros
        return ans""",
        "java": """        int rightZeros = 0;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '0') {
                rightZeros++;
            }
        }
        int leftOnes = 0;
        int ans = rightZeros;
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '0') {
                rightZeros--;
            } else {
                leftOnes++;
            }
            if (leftOnes + rightZeros < ans) {
                ans = leftOnes + rightZeros;
            }
        }
        return ans;""",
        "visible": [
            {"s": "00110"},
            {"s": "010110"},
            {"s": "00011000"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "1"},
            {"s": "10"},
            {"s": "01"},
            {"s": "000000"},
            {"s": "111111"},
            {"s": "111000"},
            {"s": "1010101010"},
            {"s": _rand_01(2500, 7401)},
        ],
    },
    {
        "slug": "75-minimum-operations-to-reduce-x-to-zero",
        "title": "Minimum Operations to Reduce X to Zero",
        "difficulty": "Medium",
        "subtopic": "Partition Pointers",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": "You are given an integer array `nums` of positive integers and a positive integer `x`. In one operation, you may remove either the leftmost or the rightmost element from `nums` and subtract its value from `x`. Return the minimum number of operations needed to reduce `x` to exactly `0`, or `-1` if it is impossible.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^4",
            "1 <= x <= 10^9"
        ],
        "hints": [
            "Removing a prefix and a suffix whose sum is `x` is equivalent to keeping a contiguous middle subarray whose sum is `sum(nums) - x`.",
            "Because all elements are positive, expand and shrink a two-pointer window to find the longest subarray with sum equal to `sum(nums) - x`."
        ],
        "explanations": [
            "Remove the last two elements 3 and 2 (3 + 2 = 5) in 2 operations.",
            "Every element is already larger than 4, so it is impossible to reach 0.",
            "Remove [3, 2] from the left and [1, 1, 3] from the right (3 + 2 + 1 + 1 + 3 = 10) in 5 operations."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minOperations",
        "params": [("nums", "int[]"), ("x", "int")],
        "ret": "int",
        "py": """        total = sum(nums)
        target = total - x
        n = len(nums)
        if target < 0:
            return -1
        if target == 0:
            return n
        left = 0
        curr = 0
        best = -1
        for right, val in enumerate(nums):
            curr += val
            while curr > target and left <= right:
                curr -= nums[left]
                left += 1
            if curr == target:
                length = right - left + 1
                if length > best:
                    best = length
        return -1 if best == -1 else n - best""",
        "java": """        long total = 0;
        for (int v : nums) {
            total += v;
        }
        long target = total - x;
        int n = nums.length;
        if (target < 0) {
            return -1;
        }
        if (target == 0) {
            return n;
        }
        int left = 0;
        long curr = 0;
        int best = -1;
        for (int right = 0; right < n; right++) {
            curr += nums[right];
            while (curr > target && left <= right) {
                curr -= nums[left++];
            }
            if (curr == target) {
                int len = right - left + 1;
                if (len > best) {
                    best = len;
                }
            }
        }
        return best == -1 ? -1 : n - best;""",
        "visible": [
            {"nums": [1, 1, 4, 2, 3], "x": 5},
            {"nums": [5, 6, 7, 8, 9], "x": 4},
            {"nums": [3, 2, 20, 1, 1, 3], "x": 10},
        ],
        "hidden": [
            {"nums": [5], "x": 5},
            {"nums": [5], "x": 3},
            {"nums": [1, 2, 3], "x": 6},
            {"nums": [1, 2, 3], "x": 10},
            {"nums": [4, 1, 1, 1], "x": 4},
            {"nums": [1, 1, 1, 4], "x": 4},
            {"nums": [2, 2, 2, 2, 2], "x": 6},
            {"nums": [1, 1, 3, 2, 5], "x": 5},
            {"nums": _STRESS_75_NUMS, "x": _STRESS_75_X},
        ],
    },
    {
        "slug": "76-count-hills-and-valleys-in-an-array",
        "title": "Count Hills and Valleys in an Array",
        "difficulty": "Easy",
        "subtopic": "Partition Pointers",
        "companies": ["Amazon", "Microsoft", "Apple"],
        "desc": "You are given a 0-indexed integer array `nums`. An index `i` is part of a hill if the closest non-equal neighbors of `i` are both strictly smaller than `nums[i]`. Similarly, `i` is part of a valley if the closest non-equal neighbors of `i` are both strictly greater than `nums[i]`. Adjacent indices with equal values belong to the same hill or valley and must be counted only once. Return the total number of hills and valleys in `nums`.",
        "cons": [
            "3 <= nums.length <= 10^4",
            "1 <= nums[i] <= 10^5"
        ],
        "hints": [
            "Skip over plateaus of equal adjacent values so you only evaluate each distinct plateau once at its rightmost index.",
            "Keep a pointer `left` to the last element strictly different from the current plateau, and compare the plateau value against `nums[left]` and `nums[i + 1]`."
        ],
        "explanations": [
            "Index 1 (value 4) is a hill, indices 2-3 (value 1) form one valley, and index 4 (value 6) is a hill, for a total of 3.",
            "The array is monotonically non-increasing, so there are 0 hills and valleys.",
            "Indices 1-2 (value 5) form a hill and index 3 (value 2) is a valley, giving 2."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countHillValley",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        count = 0
        left = 0
        n = len(nums)
        for i in range(1, n - 1):
            if nums[i] == nums[i + 1]:
                continue
            if (nums[i] > nums[left] and nums[i] > nums[i + 1]) or (
                nums[i] < nums[left] and nums[i] < nums[i + 1]
            ):
                count += 1
            left = i
        return count""",
        "java": """        int count = 0;
        int left = 0;
        int n = nums.length;
        for (int i = 1; i < n - 1; i++) {
            if (nums[i] == nums[i + 1]) {
                continue;
            }
            if ((nums[i] > nums[left] && nums[i] > nums[i + 1])
                    || (nums[i] < nums[left] && nums[i] < nums[i + 1])) {
                count++;
            }
            left = i;
        }
        return count;""",
        "visible": [
            {"nums": [2, 4, 1, 1, 6, 5]},
            {"nums": [6, 6, 5, 5, 4, 1]},
            {"nums": [1, 5, 5, 2, 4]},
        ],
        "hidden": [
            {"nums": [5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [1, 3, 1]},
            {"nums": [3, 1, 3]},
            {"nums": [5, 5, 5, 2, 2, 5, 5]},
            {"nums": [1, 2, 1, 2, 1, 2, 1]},
            {"nums": [10, 10, 20, 20, 30, 30, 20, 20, 10, 10]},
            {"nums": [4, 4, 2, 2, 8, 8, 8, 3, 3, 9, 9]},
            {"nums": _rand_ints(2000, 1, 50, 7601)},
        ],
    },
    # ------------------------------------------------------------------
    # 77-100: Fast & Slow
    # ------------------------------------------------------------------
    {
        "slug": "77-happy-number-cycle",
        "title": "Happy Number",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Amazon", "Apple", "Uber"],
        "desc": "Starting with any positive integer `n`, repeatedly replace the number by the sum of the squares of its base-10 digits. A number is called happy if this process eventually reaches `1`; otherwise, it loops endlessly in a cycle that does not include `1`. Return `true` if `n` is a happy number, and `false` otherwise.",
        "cons": [
            "1 <= n <= 2^31 - 1"
        ],
        "hints": [
            "The transition function maps every positive integer into a bounded range, so the sequence must eventually enter a cycle.",
            "Use Floyd's tortoise-and-hare pointers advancing 1 step and 2 steps per iteration to detect whether the cycle reaches 1 in O(1) space."
        ],
        "explanations": [
            "19 -> 82 -> 68 -> 100 -> 1, so 19 is happy.",
            "2 -> 4 -> 16 -> 37 -> 58 -> 89 -> 145 -> 42 -> 20 -> 4, entering a cycle without 1.",
            "1 is already equal to 1, so it is immediately happy."
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "isHappy",
        "params": [("n", "int")],
        "ret": "boolean",
        "py": """        def next_val(x: int) -> int:
            total = 0
            while x > 0:
                x, d = divmod(x, 10)
                total += d * d
            return total

        slow = n
        fast = next_val(n)
        while fast != 1 and slow != fast:
            slow = next_val(slow)
            fast = next_val(next_val(fast))
        return fast == 1""",
        "java": """        int slow = n;
        int fast = nextVal(n);
        while (fast != 1 && slow != fast) {
            slow = nextVal(slow);
            fast = nextVal(nextVal(fast));
        }
        return fast == 1;
    }

    private int nextVal(int x) {
        int total = 0;
        while (x > 0) {
            int d = x % 10;
            total += d * d;
            x /= 10;
        }
        return total;""",
        "visible": [
            {"n": 19},
            {"n": 2},
            {"n": 1},
        ],
        "hidden": [
            {"n": 7},
            {"n": 4},
            {"n": 10},
            {"n": 44},
            {"n": 89},
            {"n": 100},
            {"n": 1111111},
            {"n": 1999999999},
            {"n": 2147483647},
        ],
    },
    {
        "slug": "78-circular-array-loop",
        "title": "Circular Array Loop",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Meta", "Goldman Sachs"],
        "desc": "You are given a circular array `nums` of non-zero integers. From index `i`, if `nums[i] > 0` you move `nums[i]` steps forward, and if `nums[i] < 0` you move `|nums[i]|` steps backward, wrapping around the array modulo `nums.length`. Return `true` if there exists a cycle of length strictly greater than `1` such that every element in the cycle has the same sign (all positive or all negative); otherwise return `false`.",
        "cons": [
            "1 <= nums.length <= 5000",
            "-1000 <= nums[i] <= 1000",
            "nums[i] != 0"
        ],
        "hints": [
            "From each unvisited index, run Floyd's fast and slow pointers while enforcing two constraints: every step must keep the same direction sign and must not jump to itself (length-1 loop).",
            "Once a starting path fails to find a valid cycle, mark all nodes along that same-sign path as `0` so each index is visited at most O(1) times overall."
        ],
        "explanations": [
            "Indices 0 -> 2 -> 3 -> 0 form a valid positive cycle of length 3.",
            "Every path either hits a self-loop or changes direction, so no valid cycle exists.",
            "Indices 3 -> 4 -> 3 form a valid positive cycle of length 2."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "circularArrayLoop",
        "params": [("nums", "int[]")],
        "ret": "boolean",
        "py": """        n = len(nums)

        def next_pos(idx: int, forward: bool) -> int:
            if nums[idx] == 0 or (nums[idx] > 0) != forward:
                return -1
            nxt = (idx + nums[idx]) % n
            if nxt == idx or nums[nxt] == 0 or (nums[nxt] > 0) != forward:
                return -1
            return nxt

        for i in range(n):
            if nums[i] == 0:
                continue
            forward = nums[i] > 0
            slow = i
            fast = i
            while True:
                slow = next_pos(slow, forward)
                if slow == -1:
                    break
                fast = next_pos(fast, forward)
                if fast == -1:
                    break
                fast = next_pos(fast, forward)
                if fast == -1:
                    break
                if slow == fast:
                    return True
            curr = i
            while nums[curr] != 0 and (nums[curr] > 0) == forward:
                nxt = (curr + nums[curr]) % n
                nums[curr] = 0
                curr = nxt
        return False""",
        "java": """        int n = nums.length;
        for (int i = 0; i < n; i++) {
            if (nums[i] == 0) {
                continue;
            }
            boolean forward = nums[i] > 0;
            int slow = i;
            int fast = i;
            while (true) {
                slow = nextPos(nums, slow, forward);
                if (slow == -1) {
                    break;
                }
                fast = nextPos(nums, fast, forward);
                if (fast == -1) {
                    break;
                }
                fast = nextPos(nums, fast, forward);
                if (fast == -1) {
                    break;
                }
                if (slow == fast) {
                    return true;
                }
            }
            int curr = i;
            while (nums[curr] != 0 && (nums[curr] > 0) == forward) {
                int nxt = ((curr + nums[curr]) % n + n) % n;
                nums[curr] = 0;
                curr = nxt;
            }
        }
        return false;
    }

    private int nextPos(int[] nums, int idx, boolean forward) {
        int n = nums.length;
        if (nums[idx] == 0 || (nums[idx] > 0) != forward) {
            return -1;
        }
        int nxt = ((idx + nums[idx]) % n + n) % n;
        if (nxt == idx || nums[nxt] == 0 || (nums[nxt] > 0) != forward) {
            return -1;
        }
        return nxt;""",
        "visible": [
            {"nums": [2, -1, 1, 2, 2]},
            {"nums": [-1, -2, -3, -4, -5, 6]},
            {"nums": [1, -1, 5, 1, 4]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [-1, -1]},
            {"nums": [1, -1]},
            {"nums": [-2, 1, -1, -2, -2]},
            {"nums": [3, 1, 2]},
            {"nums": [-1, -2, -3, -4, -5]},
            {"nums": [2, 2, 2, 2, 2, 4, 7]},
            {"nums": [1, 1, 1, 1, -1]},
            {"nums": [1] * 999 + [-1]},
        ],
    },
    {
        "slug": "79-array-nesting-longest-cycle",
        "title": "Array Nesting",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Apple", "Google", "Amazon"],
        "desc": "You are given an integer array `nums` of length `n` that is a permutation of the numbers in the range `[0, n - 1]`. For any starting index `k`, define the set `S[k] = {nums[k], nums[nums[k]], nums[nums[nums[k]]], ...}` stopping right before a duplicate element appears. Return the length of the longest such set `S[k]`.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] < nums.length",
            "All values of nums are distinct."
        ],
        "hints": [
            "Because `nums` is a permutation of `0..n-1`, the directed graph `i -> nums[i]` decomposes cleanly into disjoint cycles.",
            "Traverse each unvisited cycle once, marking visited indices in-place with `-1` to achieve O(n) time and O(1) extra space."
        ],
        "explanations": [
            "Starting at index 0 gives the cycle {5, 6, 2, 0} of length 4, which is the longest.",
            "Every element maps to itself, so every cycle has length 1.",
            "All four indices form a single cycle 0 -> 1 -> 2 -> 3 -> 0 of length 4."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "arrayNesting",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        best = 0
        for i in range(len(nums)):
            if nums[i] == -1:
                continue
            curr = i
            length = 0
            while nums[curr] != -1:
                nxt = nums[curr]
                nums[curr] = -1
                curr = nxt
                length += 1
            if length > best:
                best = length
        return best""",
        "java": """        int best = 0;
        for (int i = 0; i < nums.length; i++) {
            if (nums[i] == -1) {
                continue;
            }
            int curr = i;
            int len = 0;
            while (nums[curr] != -1) {
                int nxt = nums[curr];
                nums[curr] = -1;
                curr = nxt;
                len++;
            }
            if (len > best) {
                best = len;
            }
        }
        return best;""",
        "visible": [
            {"nums": [5, 4, 0, 3, 1, 6, 2]},
            {"nums": [0, 1, 2]},
            {"nums": [1, 2, 3, 0]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1, 0]},
            {"nums": [4, 3, 2, 1, 0]},
            {"nums": [1, 0, 3, 4, 2]},
            {"nums": [2, 0, 1, 4, 5, 6, 3]},
            {"nums": [0, 2, 3, 4, 1, 5, 6]},
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]},
            {"nums": [3, 2, 1, 0, 7, 6, 5, 4]},
            {"nums": _rand_perm(2500, 7901)},
        ],
    },
    {
        "slug": "80-find-cycle-length-in-functional-array",
        "title": "Cycle Length in Functional Array",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Microsoft", "Bloomberg"],
        "desc": "You are given an integer array `nextIdx` of length `n` where `0 <= nextIdx[i] < n`, and a starting index `start`. Starting at `x = start`, you repeatedly follow the pointer `x = nextIdx[x]`. Because the number of states is finite, the walk must eventually enter a cycle. Return the length of the cycle reached from `start` using O(1) extra space.",
        "cons": [
            "1 <= nextIdx.length <= 10^5",
            "0 <= nextIdx[i] < nextIdx.length",
            "0 <= start < nextIdx.length"
        ],
        "hints": [
            "Advance a slow pointer 1 step at a time and a fast pointer 2 steps at a time from `start` until they meet inside the cycle.",
            "Keep one pointer fixed at the meeting node and walk the other pointer one step at a time until it returns to that node, counting the steps."
        ],
        "explanations": [
            "Starting at 0: 0 -> 1 -> 2 -> 3 -> 1, so the cycle {1, 2, 3} has length 3.",
            "Starting at 0: 0 -> 1 -> 2 -> 2, ending in a self-loop of length 1.",
            "Starting at 2 enters the disjoint cycle 2 -> 3 -> 2 of length 2 (ignoring cycle 0 <-> 1)."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "cycleLength",
        "params": [("nextIdx", "int[]"), ("start", "int")],
        "ret": "int",
        "py": """        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        length = 1
        curr = nextIdx[slow]
        while curr != slow:
            curr = nextIdx[curr]
            length += 1
        return length""",
        "java": """        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int len = 1;
        int curr = nextIdx[slow];
        while (curr != slow) {
            curr = nextIdx[curr];
            len++;
        }
        return len;""",
        "visible": [
            {"nextIdx": [1, 2, 3, 1], "start": 0},
            {"nextIdx": [1, 2, 2], "start": 0},
            {"nextIdx": [1, 0, 3, 2], "start": 2},
        ],
        "hidden": [
            {"nextIdx": [0], "start": 0},
            {"nextIdx": [1, 0], "start": 1},
            {"nextIdx": [1, 2, 3, 4, 0], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 4], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 5, 2], "start": 0},
            {"nextIdx": [2, 3, 4, 1, 5, 2], "start": 1},
            {"nextIdx": [1, 2, 3, 4, 5, 6, 7, 3], "start": 0},
            {"nextIdx": [4, 0, 1, 2, 3], "start": 3},
            {"nextIdx": _STRESS_80_NEXT, "start": _STRESS_80_START},
        ],
    },
    {
        "slug": "81-find-cycle-entry-in-functional-array",
        "title": "Cycle Entry in Functional Array",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": "You are given an integer array `nextIdx` of length `n` (`0 <= nextIdx[i] < n`) representing a directed edge `i -> nextIdx[i]` from every index, along with a starting index `start`. Follow `x = nextIdx[x]` starting from `start` and return the index of the first node on the cycle reached by this walk using O(1) extra space.",
        "cons": [
            "1 <= nextIdx.length <= 10^5",
            "0 <= nextIdx[i] < nextIdx.length",
            "0 <= start < nextIdx.length"
        ],
        "hints": [
            "Use Floyd's tortoise-and-hare phase 1 from `start` to find a meeting node inside the cycle.",
            "Reset one pointer to `start` and keep the other at the meeting node; advancing both 1 step at a time causes them to collide at the exact cycle entry."
        ],
        "explanations": [
            "From 0: 0 -> 1 -> 2 -> 3 -> 1, so index 1 is the first node on the cycle.",
            "Starting at 2: 2 -> 0 -> 1 -> 2, so start itself (index 2) is already on the cycle.",
            "From 0: 0 -> 1 -> 2 -> 3 -> 3, entering the self-loop at index 3."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "findCycleEntry",
        "params": [("nextIdx", "int[]"), ("start", "int")],
        "ret": "int",
        "py": """        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        p1 = start
        p2 = slow
        while p1 != p2:
            p1 = nextIdx[p1]
            p2 = nextIdx[p2]
        return p1""",
        "java": """        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int p1 = start;
        int p2 = slow;
        while (p1 != p2) {
            p1 = nextIdx[p1];
            p2 = nextIdx[p2];
        }
        return p1;""",
        "visible": [
            {"nextIdx": [1, 2, 3, 1], "start": 0},
            {"nextIdx": [1, 2, 0], "start": 2},
            {"nextIdx": [1, 2, 3, 3], "start": 0},
        ],
        "hidden": [
            {"nextIdx": [0], "start": 0},
            {"nextIdx": [1, 0], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 2], "start": 0},
            {"nextIdx": [5, 0, 3, 4, 2, 1], "start": 2},
            {"nextIdx": [1, 2, 3, 4, 5, 6, 4], "start": 0},
            {"nextIdx": [2, 3, 4, 5, 6, 7, 1, 5], "start": 0},
            {"nextIdx": [3, 2, 4, 1, 0], "start": 3},
            {"nextIdx": [1, 2, 3, 4, 5, 6, 7, 8, 9, 8], "start": 0},
            {"nextIdx": _STRESS_81_NEXT, "start": _STRESS_81_START},
        ],
    },
    {
        "slug": "82-distance-to-cycle-in-functional-array",
        "title": "Tail Length Before Cycle",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Uber", "Oracle"],
        "desc": "You are given an integer array `nextIdx` of length `n` (`0 <= nextIdx[i] < n`) and a starting index `start`. Following `x = nextIdx[x]` from `start` traverses a possibly empty tail of edges before entering a cycle. Return the number of edges (`mu >= 0`) from `start` until the cycle entry is first reached (`0` if `start` already lies on the cycle), using O(1) extra space.",
        "cons": [
            "1 <= nextIdx.length <= 10^5",
            "0 <= nextIdx[i] < nextIdx.length",
            "0 <= start < nextIdx.length"
        ],
        "hints": [
            "First find the Floyd meeting point inside the cycle using 1-step and 2-step pointers.",
            "Reset one pointer to `start` and advance both pointers 1 step at a time; the number of steps taken until they meet equals the tail length `mu`."
        ],
        "explanations": [
            "0 -> 1 -> 2 -> 3 -> 1 enters the cycle at index 1 after 1 edge.",
            "0 -> 1 -> 2 -> 0 means start=0 is already on the cycle, so the tail length is 0.",
            "0 -> 1 -> 2 -> 3 -> 4 -> 3 enters the cycle at index 3 after 3 edges."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "tailLength",
        "params": [("nextIdx", "int[]"), ("start", "int")],
        "ret": "int",
        "py": """        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        p1 = start
        p2 = slow
        mu = 0
        while p1 != p2:
            p1 = nextIdx[p1]
            p2 = nextIdx[p2]
            mu += 1
        return mu""",
        "java": """        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int p1 = start;
        int p2 = slow;
        int mu = 0;
        while (p1 != p2) {
            p1 = nextIdx[p1];
            p2 = nextIdx[p2];
            mu++;
        }
        return mu;""",
        "visible": [
            {"nextIdx": [1, 2, 3, 1], "start": 0},
            {"nextIdx": [1, 2, 0], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 3], "start": 0},
        ],
        "hidden": [
            {"nextIdx": [0], "start": 0},
            {"nextIdx": [1, 1], "start": 0},
            {"nextIdx": [1, 1], "start": 1},
            {"nextIdx": [1, 2, 3, 4, 5, 5], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 5, 0], "start": 3},
            {"nextIdx": [2, 3, 4, 5, 6, 7, 8, 6, 7], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 5, 6, 7, 8, 9, 9], "start": 0},
            {"nextIdx": [4, 2, 3, 1, 5, 6, 2], "start": 0},
            {"nextIdx": _STRESS_82_NEXT, "start": _STRESS_82_START},
        ],
    },
    {
        "slug": "83-pseudo-random-lcg-cycle-length",
        "title": "Linear Congruential Sequence Cycle Length",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Goldman Sachs", "Bloomberg", "Google"],
        "desc": "A linear congruential generator defines a sequence starting at `x_0` by the recurrence `x_{k+1} = (a * x_k + c) % m`. Given integers `a`, `c`, `m`, and `x0`, return the length of the eventually repeating cycle of this sequence using O(1) extra space.",
        "cons": [
            "1 <= m <= 10^5",
            "0 <= a, c, x0 < m"
        ],
        "hints": [
            "Because all values lie in `0..m-1`, the sequence must eventually repeat and enter a cycle of length at most `m`.",
            "Use Floyd's tortoise-and-hare pointers with 64-bit intermediate multiplication `(long) a * x + c` to avoid 32-bit overflow before taking `% m`."
        ],
        "explanations": [
            "0 -> 1 -> 3 -> 7 -> 7 -> ..., which settles into fixed point 7 of cycle length 1.",
            "0 -> 1 -> 6 -> 7 -> 4 -> 5 -> 2 -> 3 -> 0, achieving full period 8.",
            "1 -> 2 -> 4 -> 1 has cycle length 3."
        ],
        "time": "O(m)",
        "space": "O(1)",
        "method": "lcgCycleLength",
        "params": [("a", "int"), ("c", "int"), ("m", "int"), ("x0", "int")],
        "ret": "int",
        "py": """        def step(x: int) -> int:
            return (a * x + c) % m

        slow = step(x0)
        fast = step(step(x0))
        while slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        length = 1
        curr = step(slow)
        while curr != slow:
            curr = step(curr)
            length += 1
        return length""",
        "java": """        int slow = step(x0, a, c, m);
        int fast = step(step(x0, a, c, m), a, c, m);
        while (slow != fast) {
            slow = step(slow, a, c, m);
            fast = step(step(fast, a, c, m), a, c, m);
        }
        int len = 1;
        int curr = step(slow, a, c, m);
        while (curr != slow) {
            curr = step(curr, a, c, m);
            len++;
        }
        return len;
    }

    private int step(int x, int a, int c, int m) {
        return (int) (((long) a * x + c) % m);""",
        "visible": [
            {"a": 2, "c": 1, "m": 8, "x0": 0},
            {"a": 5, "c": 1, "m": 8, "x0": 0},
            {"a": 2, "c": 0, "m": 7, "x0": 1},
        ],
        "hidden": [
            {"a": 0, "c": 0, "m": 1, "x0": 0},
            {"a": 0, "c": 5, "m": 10, "x0": 3},
            {"a": 1, "c": 0, "m": 17, "x0": 9},
            {"a": 1, "c": 3, "m": 12, "x0": 0},
            {"a": 3, "c": 0, "m": 100, "x0": 1},
            {"a": 6, "c": 0, "m": 100, "x0": 2},
            {"a": 11035, "c": 12345, "m": 65536, "x0": 1},
            {"a": 99989, "c": 12345, "m": 99991, "x0": 42},
            {"a": 48271, "c": 17, "m": 100000, "x0": 7},
        ],
    },
    {
        "slug": "84-sum-of-cubes-happy-cycle",
        "title": "Digit Cube Sum Cycle Length",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Adobe", "Salesforce"],
        "desc": "Starting from a positive integer `n`, define `f(x)` as the sum of the cubes of the decimal digits of `x` (for example, `f(12) = 1^3 + 2^3 = 9`). Repeatedly apply `x = f(x)` to generate a sequence. Return the length of the cycle that this sequence eventually enters (a fixed point such as `1` or `153` has cycle length `1`).",
        "cons": [
            "1 <= n <= 10^9"
        ],
        "hints": [
            "For any `n <= 10^9`, `f(n)` is at most `9 * 9^3 = 6561`, so the sequence rapidly enters a small finite cycle.",
            "Use Floyd's tortoise-and-hare algorithm to find a meeting point on the cycle, then step around the cycle once to measure its length."
        ],
        "explanations": [
            "4 -> 64 -> 280 -> 520 -> 133 -> 55 -> 250 -> 133, entering the 3-cycle {133, 55, 250}.",
            "136 -> 244 -> 136 forms a cycle of length 2.",
            "153 -> 1^3 + 5^3 + 3^3 = 153 is a fixed point, so the cycle length is 1."
        ],
        "time": "O(log n)",
        "space": "O(1)",
        "method": "cubeSumCycleLength",
        "params": [("n", "int")],
        "ret": "int",
        "py": """        def next_cube(x: int) -> int:
            total = 0
            while x > 0:
                x, d = divmod(x, 10)
                total += d * d * d
            return total

        slow = next_cube(n)
        fast = next_cube(next_cube(n))
        while slow != fast:
            slow = next_cube(slow)
            fast = next_cube(next_cube(fast))
        length = 1
        curr = next_cube(slow)
        while curr != slow:
            curr = next_cube(curr)
            length += 1
        return length""",
        "java": """        int slow = nextCube(n);
        int fast = nextCube(nextCube(n));
        while (slow != fast) {
            slow = nextCube(slow);
            fast = nextCube(nextCube(fast));
        }
        int len = 1;
        int curr = nextCube(slow);
        while (curr != slow) {
            curr = nextCube(curr);
            len++;
        }
        return len;
    }

    private int nextCube(int x) {
        int total = 0;
        while (x > 0) {
            int d = x % 10;
            total += d * d * d;
            x /= 10;
        }
        return total;""",
        "visible": [
            {"n": 4},
            {"n": 136},
            {"n": 153},
        ],
        "hidden": [
            {"n": 1},
            {"n": 2},
            {"n": 5},
            {"n": 160},
            {"n": 370},
            {"n": 407},
            {"n": 919},
            {"n": 999999999},
            {"n": 1000000000},
        ],
    },
    {
        "slug": "85-first-repeated-value-in-modular-squaring",
        "title": "Modular Squaring Cycle Length",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Goldman Sachs", "Bloomberg"],
        "desc": "Given integers `x0`, `c`, and `m`, define the Pollard-rho style modular squaring sequence starting at `x_0 = x0` by `x_{k+1} = (x_k * x_k + c) % m`. Return the length of the cycle eventually entered by this sequence using O(1) extra space.",
        "cons": [
            "2 <= m <= 10^5",
            "0 <= x0, c < m"
        ],
        "hints": [
            "Since each term lies in `0..m-1`, the sequence must eventually enter a cycle.",
            "Apply Floyd's fast and slow pointers using 64-bit arithmetic `(long) x * x + c` so squaring does not overflow 32-bit signed integers."
        ],
        "explanations": [
            "Starting at 2 with c=1, m=15: 2 -> 5 -> 11 -> 2 -> ..., which has cycle length 3.",
            "Starting at 0 with c=0, m=10: 0 -> 0 is a fixed point of length 1.",
            "Starting at 2 with c=1, m=21: 2 -> 5 -> 5 -> ..., settling at fixed point 5 (length 1)."
        ],
        "time": "O(m)",
        "space": "O(1)",
        "method": "modSquareCycleLength",
        "params": [("x0", "int"), ("c", "int"), ("m", "int")],
        "ret": "int",
        "py": """        def step(x: int) -> int:
            return (x * x + c) % m

        slow = step(x0)
        fast = step(step(x0))
        while slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        length = 1
        curr = step(slow)
        while curr != slow:
            curr = step(curr)
            length += 1
        return length""",
        "java": """        int slow = step(x0, c, m);
        int fast = step(step(x0, c, m), c, m);
        while (slow != fast) {
            slow = step(slow, c, m);
            fast = step(step(fast, c, m), c, m);
        }
        int len = 1;
        int curr = step(slow, c, m);
        while (curr != slow) {
            curr = step(curr, c, m);
            len++;
        }
        return len;
    }

    private int step(int x, int c, int m) {
        return (int) (((long) x * x + c) % m);""",
        "visible": [
            {"x0": 2, "c": 1, "m": 15},
            {"x0": 0, "c": 0, "m": 10},
            {"x0": 2, "c": 1, "m": 21},
        ],
        "hidden": [
            {"x0": 0, "c": 1, "m": 2},
            {"x0": 1, "c": 1, "m": 13},
            {"x0": 2, "c": 3, "m": 97},
            {"x0": 5, "c": 1, "m": 1009},
            {"x0": 123, "c": 7, "m": 10007},
            {"x0": 99990, "c": 1, "m": 99991},
            {"x0": 54321, "c": 99989, "m": 99991},
            {"x0": 7, "c": 0, "m": 65537},
            {"x0": 3, "c": 5, "m": 100000},
        ],
    },
    {
        "slug": "86-brent-cycle-entry-steps",
        "title": "Steps Until First Repeated State",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Meta", "Microsoft"],
        "desc": "You are given an integer array `nextIdx` of length `n` (`0 <= nextIdx[i] < n`) and a starting index `start`. Define the walk `x_0 = start` and `x_{k+1} = nextIdx[x_k]`. Return the smallest integer `k >= 1` such that `x_k` equals some earlier state `x_j` (`0 <= j < k`) using O(1) extra space.",
        "cons": [
            "1 <= nextIdx.length <= 10^5",
            "0 <= nextIdx[i] < nextIdx.length",
            "0 <= start < nextIdx.length"
        ],
        "hints": [
            "If the walk has tail length `mu` and cycle length `lambda`, the first `mu + lambda` states `x_0 .. x_{mu + lambda - 1}` are all distinct and `x_{mu + lambda} == x_{mu}` is the first repeat.",
            "Use Floyd's algorithm to compute both `mu` (distance to cycle entry) and `lambda` (cycle length) in O(1) extra space, then return `mu + lambda`."
        ],
        "explanations": [
            "Walk from 0: 0 -> 1 -> 2 -> 1. The first repeat occurs at step k = 3 (x_3 = 1 = x_1).",
            "Walk from 0: 0 -> 1 -> 2 -> 0. The first repeat occurs at step k = 3 (x_3 = 0 = x_0).",
            "Walk from 0: 0 -> 0 immediately repeats at step k = 1."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "stepsUntilFirstRepeat",
        "params": [("nextIdx", "int[]"), ("start", "int")],
        "ret": "int",
        "py": """        slow = nextIdx[start]
        fast = nextIdx[nextIdx[start]]
        while slow != fast:
            slow = nextIdx[slow]
            fast = nextIdx[nextIdx[fast]]
        p1 = start
        p2 = slow
        mu = 0
        while p1 != p2:
            p1 = nextIdx[p1]
            p2 = nextIdx[p2]
            mu += 1
        lam = 1
        curr = nextIdx[p1]
        while curr != p1:
            curr = nextIdx[curr]
            lam += 1
        return mu + lam""",
        "java": """        int slow = nextIdx[start];
        int fast = nextIdx[nextIdx[start]];
        while (slow != fast) {
            slow = nextIdx[slow];
            fast = nextIdx[nextIdx[fast]];
        }
        int p1 = start;
        int p2 = slow;
        int mu = 0;
        while (p1 != p2) {
            p1 = nextIdx[p1];
            p2 = nextIdx[p2];
            mu++;
        }
        int lam = 1;
        int curr = nextIdx[p1];
        while (curr != p1) {
            curr = nextIdx[curr];
            lam++;
        }
        return mu + lam;""",
        "visible": [
            {"nextIdx": [1, 2, 1], "start": 0},
            {"nextIdx": [1, 2, 0], "start": 0},
            {"nextIdx": [0], "start": 0},
        ],
        "hidden": [
            {"nextIdx": [1, 1], "start": 0},
            {"nextIdx": [1, 0], "start": 1},
            {"nextIdx": [1, 2, 3, 4, 5, 5], "start": 0},
            {"nextIdx": [1, 2, 3, 4, 5, 0], "start": 2},
            {"nextIdx": [1, 2, 3, 4, 2], "start": 0},
            {"nextIdx": [3, 0, 1, 2, 5, 4], "start": 4},
            {"nextIdx": [1, 2, 3, 4, 5, 6, 7, 3], "start": 0},
            {"nextIdx": [2, 3, 4, 5, 6, 7, 8, 9, 1, 2], "start": 0},
            {"nextIdx": _STRESS_86_NEXT, "start": _STRESS_86_START},
        ],
    },
    {
        "slug": "87-remove-consecutive-duplicates-at-most-k",
        "title": "Keep At Most K Duplicates in Sorted Array",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Meta", "Amazon", "Microsoft"],
        "desc": "You are given a sorted non-decreasing integer array `nums` and a positive integer `k`. Remove extra duplicates so that each distinct value appears at most `k` times while preserving relative order, and return the resulting compacted array.",
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= 10^5",
            "nums is sorted in non-decreasing order."
        ],
        "hints": [
            "Maintain a slow write pointer `write` for the valid compacted prefix and a fast read pointer scanning `nums`.",
            "Because `nums` is sorted, the current element `x` can be kept if and only if `write < k` or `x != nums[write - k]`."
        ],
        "explanations": [
            "With k = 2, keep at most two copies of 1 and 2, giving [1, 1, 2, 2, 3].",
            "With k = 1, keep only one copy of each distinct value, giving [0, 1, 2, 3].",
            "With k = 3, the four 5s are capped at three, giving [5, 5, 5, 6, 6]."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "keepAtMostK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        write = 0
        for x in nums:
            if write < k or x != nums[write - k]:
                nums[write] = x
                write += 1
        return nums[:write]""",
        "java": """        int write = 0;
        for (int x : nums) {
            if (write < k || x != nums[write - k]) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);""",
        "visible": [
            {"nums": [1, 1, 1, 2, 2, 3], "k": 2},
            {"nums": [0, 0, 1, 1, 1, 2, 2, 3, 3, 3], "k": 1},
            {"nums": [5, 5, 5, 5, 6, 6], "k": 3},
        ],
        "hidden": [
            {"nums": [], "k": 2},
            {"nums": [7], "k": 1},
            {"nums": [4, 4, 4, 4, 4], "k": 2},
            {"nums": [4, 4, 4, 4, 4], "k": 10},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [-1000000000, -1000000000, -1000000000, 0, 0, 1000000000, 1000000000], "k": 2},
            {"nums": [-3, -3, -3, -3, -1, -1, 0, 0, 0, 2, 2, 2, 2], "k": 3},
            {"nums": [1, 1, 2, 2, 2, 2, 3, 3, 3], "k": 2},
            {"nums": _rand_sorted_dups(2500, 120, 8701), "k": 3},
        ],
    },
    {
        "slug": "88-compact-non-target-elements-preserve-order",
        "title": "Compact Array Removing Range Values",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Apple", "Salesforce"],
        "desc": "You are given an integer array `nums` and two integers `low` and `high` (`low <= high`). Remove every element `x` from `nums` that satisfies `low <= x <= high`, preserving the relative order of all remaining elements, and return the resulting array.",
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= low <= high <= 10^9"
        ],
        "hints": [
            "Use a fast read pointer to inspect every element and a slow write pointer to overwrite the front of `nums` with elements strictly outside `[low, high]`.",
            "Remember that the endpoints `low` and `high` are inclusive and must be removed."
        ],
        "explanations": [
            "Values 3, 4, and 5 fall in [3, 5] and are removed, leaving [1, 7, 2, 8].",
            "Every element falls in [0, 10], so the compacted array is empty.",
            "No element falls in [10, 20], so all elements remain in original order."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "removeRangeValues",
        "params": [("nums", "int[]"), ("low", "int"), ("high", "int")],
        "ret": "int[]",
        "py": """        write = 0
        for x in nums:
            if x < low or x > high:
                nums[write] = x
                write += 1
        return nums[:write]""",
        "java": """        int write = 0;
        for (int x : nums) {
            if (x < low || x > high) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);""",
        "visible": [
            {"nums": [1, 3, 7, 4, 2, 5, 8], "low": 3, "high": 5},
            {"nums": [2, 5, 8, 10], "low": 0, "high": 10},
            {"nums": [-5, 0, 3, 9], "low": 10, "high": 20},
        ],
        "hidden": [
            {"nums": [], "low": 0, "high": 5},
            {"nums": [5], "low": 5, "high": 5},
            {"nums": [4, 5, 6], "low": 5, "high": 5},
            {"nums": [-10, -5, -1, 0, 1, 5, 10], "low": -5, "high": 5},
            {"nums": [1000000000, -1000000000, 0], "low": -999999999, "high": 999999999},
            {"nums": [3, 3, 3, 3], "low": 3, "high": 3},
            {"nums": [9, 1, 8, 2, 7, 3, 6, 4, 5], "low": 4, "high": 7},
            {"nums": [-2, -2, -1, -3, -4], "low": -3, "high": -2},
            {"nums": _rand_ints(2500, -500, 500, 8801), "low": -150, "high": 150},
        ],
    },
    {
        "slug": "89-filter-prefix-max-elements",
        "title": "Filter Non-Decreasing Prefix Maxima",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Adobe", "Atlassian", "Amazon"],
        "desc": "You are given an integer array `nums`. Keep only those elements `nums[i]` that are greater than or equal to every preceding element `nums[0..i-1]` (the first element is always kept when `nums` is non-empty). Return the resulting array in original relative order.",
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Use a slow write pointer `write` so that `nums[write - 1]` always holds the running maximum seen so far.",
            "Advance the fast read pointer across `nums` and write `nums[read]` whenever `write == 0` or `nums[read] >= nums[write - 1]`."
        ],
        "explanations": [
            "3 is kept; 1 < 3 skipped; 4 >= 3 kept; 1, 5 -> 5 >= 4 kept; 9 >= 5 kept; 2, 6 < 9 skipped; 9 >= 9 kept.",
            "Every element after 5 is strictly smaller than 5, so only [5] survives.",
            "The array is already non-decreasing, so every element is kept."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "filterPrefixMaxima",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        write = 0
        for x in nums:
            if write == 0 or x >= nums[write - 1]:
                nums[write] = x
                write += 1
        return nums[:write]""",
        "java": """        int write = 0;
        for (int x : nums) {
            if (write == 0 || x >= nums[write - 1]) {
                nums[write++] = x;
            }
        }
        return Arrays.copyOf(nums, write);""",
        "visible": [
            {"nums": [3, 1, 4, 1, 5, 9, 2, 6, 9]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [1, 2, 2, 3, 5]},
        ],
        "hidden": [
            {"nums": []},
            {"nums": [42]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [-5, -10, -5, -3, -4, -3, 0]},
            {"nums": [-1000000000, -1000000000, 1000000000, 999999999]},
            {"nums": [10, 1, 2, 3, 10, 11, 5, 11]},
            {"nums": [1, 100, 2, 99, 100, 101]},
            {"nums": [-1, -2, -3, -4]},
            {"nums": _rand_ints(2500, -1000, 1000, 8901)},
        ],
    },
    {
        "slug": "90-string-compression-in-place",
        "title": "String Compression Length",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Microsoft", "Amazon", "Apple", "Bloomberg"],
        "desc": "Given a string `s`, compress each maximal consecutive run of identical characters as follows: if the run length is `1`, emit just the character; if the run length `k > 1`, emit the character followed by the decimal digits of `k`. Return the length of the resulting compressed string.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters."
        ],
        "hints": [
            "Use a slow pointer `i` at the start of a run and a fast pointer `j` to scan until the character changes.",
            "Each run of length `count = j - i` adds `1` to the compressed length, plus the number of decimal digits of `count` whenever `count > 1`."
        ],
        "explanations": [
            "\"aabbccc\" compresses to \"a2b2c3\", which has length 6.",
            "\"a\" compresses to \"a\", which has length 1.",
            "\"abbbbbbbbbbbb\" compresses to \"ab12\", which has length 4."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "compressedLength",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        i = 0
        total = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            total += 1
            if run > 1:
                total += len(str(run))
            i = j
        return total""",
        "java": """        int n = s.length();
        int i = 0;
        int total = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            int run = j - i;
            total += 1;
            if (run > 1) {
                while (run > 0) {
                    total++;
                    run /= 10;
                }
            }
            i = j;
        }
        return total;""",
        "visible": [
            {"s": "aabbccc"},
            {"s": "a"},
            {"s": "abbbbbbbbbbbb"},
        ],
        "hidden": [
            {"s": "abcdef"},
            {"s": "aa"},
            {"s": "a" * 9},
            {"s": "a" * 10},
            {"s": "a" * 100},
            {"s": "a" * 1000},
            {"s": "aabbccddeeff"},
            {"s": "ababa"},
            {"s": _rand_runs_str(220, 9001)},
        ],
    },
    {
        "slug": "91-deduplicate-consecutive-chars",
        "title": "Deduplicate Consecutive Identical Characters",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Microsoft", "LinkedIn"],
        "desc": "You are given a string `s` of lowercase English letters. Collapse every maximal run of consecutive identical characters into a single occurrence of that character and return the resulting string.",
        "cons": [
            "0 <= s.length <= 10^5",
            "s consists of lowercase English letters."
        ],
        "hints": [
            "Scan `s` with a fast pointer while remembering the last character written by the slow pointer.",
            "Append `s[i]` only when it is the first character or differs from `s[i - 1]`."
        ],
        "explanations": [
            "Runs \"aa\", \"bbb\", \"cc\", \"a\" collapse into \"abca\".",
            "All six 'z' characters collapse into a single \"z\".",
            "No two adjacent characters are equal, so \"abcde\" is unchanged."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "deduplicateConsecutive",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        out = []
        for i, ch in enumerate(s):
            if i == 0 or ch != s[i - 1]:
                out.append(ch)
        return "".join(out)""",
        "java": """        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char ch = s.charAt(i);
            if (i == 0 || ch != s.charAt(i - 1)) {
                sb.append(ch);
            }
        }
        return sb.toString();""",
        "visible": [
            {"s": "aabbbcca"},
            {"s": "zzzzzz"},
            {"s": "abcde"},
        ],
        "hidden": [
            {"s": ""},
            {"s": "x"},
            {"s": "xx"},
            {"s": "xyxyxy"},
            {"s": "aaabbbcccdddeee"},
            {"s": "abbbba"},
            {"s": "mississippi"},
            {"s": "a" * 500 + "b" * 500 + "a" * 500},
            {"s": _rand_runs_str(250, 9101)},
        ],
    },
    {
        "slug": "92-clean-extra-spaces-in-sentence",
        "title": "Normalize Whitespace in Sentence",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Microsoft", "Meta", "Atlassian"],
        "desc": "You are given a string `s` consisting of ASCII English letters and space characters `' '`. Remove all leading and trailing spaces, and collapse every internal run of one or more spaces into a single space `' '`. Return the normalized string.",
        "cons": [
            "0 <= s.length <= 10^5",
            "s consists only of English letters ('a'-'z', 'A'-'Z') and spaces (' ')."
        ],
        "hints": [
            "Use a fast read pointer to skip leading spaces, then copy non-space characters while emitting at most one space after each word.",
            "After the single pass finishes, trim a single trailing space if one was appended."
        ],
        "explanations": [
            "Leading/trailing spaces are stripped and the internal spaces collapse to one: \"hello world\".",
            "All spaces are removed when there are no words, yielding \"\".",
            "Multiple spaces between words collapse to a single space: \"a b c\"."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "normalizeSpaces",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        n = len(s)
        i = 0
        while i < n and s[i] == ' ':
            i += 1
        out = []
        while i < n:
            if s[i] != ' ':
                out.append(s[i])
            elif out and out[-1] != ' ':
                out.append(' ')
            i += 1
        if out and out[-1] == ' ':
            out.pop()
        return "".join(out)""",
        "java": """        int n = s.length();
        int i = 0;
        while (i < n && s.charAt(i) == ' ') {
            i++;
        }
        StringBuilder sb = new StringBuilder();
        while (i < n) {
            char ch = s.charAt(i);
            if (ch != ' ') {
                sb.append(ch);
            } else if (sb.length() > 0 && sb.charAt(sb.length() - 1) != ' ') {
                sb.append(' ');
            }
            i++;
        }
        if (sb.length() > 0 && sb.charAt(sb.length() - 1) == ' ') {
            sb.setLength(sb.length() - 1);
        }
        return sb.toString();""",
        "visible": [
            {"s": "   hello   world   "},
            {"s": "     "},
            {"s": "a   b    c"},
        ],
        "hidden": [
            {"s": ""},
            {"s": " "},
            {"s": "word"},
            {"s": "   word"},
            {"s": "word   "},
            {"s": "  Single  "},
            {"s": "The quick brown fox"},
            {"s": "  A  B   C    D  "},
            {"s": _rand_sentence(300, 9201)},
        ],
    },
    {
        "slug": "93-count-distinct-elements-in-sorted-array",
        "title": "Count Unique Values in Sorted Array",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Google", "Oracle"],
        "desc": "You are given an integer array `nums` sorted in non-decreasing order (which may be empty). Return the number of distinct values present in `nums` in O(n) time and O(1) extra space.",
        "cons": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "nums is sorted in non-decreasing order."
        ],
        "hints": [
            "In a sorted array, identical values are always contiguous, so a new distinct value appears only when `nums[fast] != nums[slow]`.",
            "Handle the empty array separately; otherwise start `count = 1` and increment whenever adjacent elements differ."
        ],
        "explanations": [
            "The distinct values are 1, 2, 3, and 4, so the count is 4.",
            "All elements equal 5, so there is only 1 distinct value.",
            "An empty array contains 0 distinct values."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countUniqueSorted",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        if not nums:
            return 0
        count = 1
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                count += 1
                slow = fast
        return count""",
        "java": """        if (nums.length == 0) {
            return 0;
        }
        int count = 1;
        int slow = 0;
        for (int fast = 1; fast < nums.length; fast++) {
            if (nums[fast] != nums[slow]) {
                count++;
                slow = fast;
            }
        }
        return count;""",
        "visible": [
            {"nums": [1, 1, 2, 2, 2, 3, 4, 4]},
            {"nums": [5, 5, 5, 5]},
            {"nums": []},
        ],
        "hidden": [
            {"nums": [99]},
            {"nums": [-5, -5, -1, 0, 0, 0, 7]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [-1000000000, -1000000000, 1000000000]},
            {"nums": [0, 0]},
            {"nums": [0, 1]},
            {"nums": [-10, -10, -10, -9, -8, -8, -1, -1, -1]},
            {"nums": [1, 1, 1, 2, 3, 3, 3, 3, 4, 5, 5]},
            {"nums": _rand_sorted_dups(3000, 200, 9301)},
        ],
    },
    {
        "slug": "94-longer-contiguous-segments-of-ones-than-zeros",
        "title": "Longer Contiguous Segments of Ones than Zeros",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Apple", "Microsoft"],
        "desc": "Given a binary string `s`, return `true` if the longest contiguous segment of `'1'`s is strictly longer than the longest contiguous segment of `'0'`s in `s`, and return `false` otherwise.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s[i] is either '0' or '1'."
        ],
        "hints": [
            "Use a slow pointer at the start of each maximal run of identical bits and a fast pointer to locate its end.",
            "Track `maxOnes` and `maxZeros` across all runs, then return `maxOnes > maxZeros`."
        ],
        "explanations": [
            "Longest '1' segment has length 2 and longest '0' segment has length 1; since 2 > 1, return true.",
            "Both the longest '1' segment and longest '0' segment have length 3; 3 is not strictly greater than 3, so return false.",
            "Longest '1' segment has length 2 while longest '0' segment has length 3, so return false."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "checkZeroOnes",
        "params": [("s", "String")],
        "ret": "boolean",
        "py": """        n = len(s)
        max_ones = 0
        max_zeros = 0
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            if s[i] == '1':
                if run > max_ones:
                    max_ones = run
            else:
                if run > max_zeros:
                    max_zeros = run
            i = j
        return max_ones > max_zeros""",
        "java": """        int n = s.length();
        int maxOnes = 0;
        int maxZeros = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            int run = j - i;
            if (s.charAt(i) == '1') {
                if (run > maxOnes) {
                    maxOnes = run;
                }
            } else {
                if (run > maxZeros) {
                    maxZeros = run;
                }
            }
            i = j;
        }
        return maxOnes > maxZeros;""",
        "visible": [
            {"s": "1101"},
            {"s": "111000"},
            {"s": "110100010"},
        ],
        "hidden": [
            {"s": "1"},
            {"s": "0"},
            {"s": "01"},
            {"s": "1011"},
            {"s": "00000"},
            {"s": "11111"},
            {"s": "01110011000"},
            {"s": "00111100011"},
            {"s": _rand_01(3000, 9401)},
        ],
    },
    {
        "slug": "95-consecutive-characters-max-power",
        "title": "Consecutive Characters",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": "The power of a string is the maximum length of a non-empty substring that contains only one unique character. Given a non-empty string `s` of lowercase English letters, return the power of `s`.",
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of only lowercase English letters."
        ],
        "hints": [
            "Fix a slow pointer `i` at the start of a run of identical characters and advance a fast pointer `j` while `s[j] == s[i]`.",
            "Record `max(best, j - i)` and jump `i = j` so each character is inspected once."
        ],
        "explanations": [
            "The substring \"ee\" has length 2 and is the longest single-character run.",
            "The substring \"eeeee\" has length 5.",
            "A single-character string has power 1."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "maxPower",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        best = 0
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            if j - i > best:
                best = j - i
            i = j
        return best""",
        "java": """        int n = s.length();
        int best = 0;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j < n && s.charAt(j) == s.charAt(i)) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j;
        }
        return best;""",
        "visible": [
            {"s": "leetcode"},
            {"s": "abbcccddddeeeeedcba"},
            {"s": "a"},
        ],
        "hidden": [
            {"s": "abcdefg"},
            {"s": "zzzzzz"},
            {"s": "aaabb"},
            {"s": "bbaaa"},
            {"s": "abbbba"},
            {"s": "cc"},
            {"s": "aabbccdd"},
            {"s": "xyyyzzzyyyy"},
            {"s": _rand_runs_str(240, 9501)},
        ],
    },
    {
        "slug": "96-summary-ranges-compact",
        "title": "Summary Ranges",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Amazon", "Bloomberg", "Uber"],
        "desc": "You are given a sorted unique integer array `nums`. A range `[a, b]` is the set of all integers from `a` to `b` inclusive. Return the smallest sorted list of ranges that cover all numbers in `nums` exactly: format each range as `\"a->b\"` if `a != b`, or `\"a\"` if `a == b`.",
        "cons": [
            "0 <= nums.length <= 10^4",
            "-2^31 <= nums[i] <= 2^31 - 1",
            "All values of nums are unique and sorted in strictly ascending order."
        ],
        "hints": [
            "Start a slow pointer `i` at the beginning of a contiguous run and advance a fast pointer `j` while `nums[j + 1] == nums[j] + 1`.",
            "Use 64-bit arithmetic in Java when checking consecutive differences so extreme 32-bit integer values do not overflow."
        ],
        "explanations": [
            "[0,2] -> \"0->2\", [4,5] -> \"4->5\", and [7,7] -> \"7\".",
            "[0,0] -> \"0\", [2,4] -> \"2->4\", [6,6] -> \"6\", and [8,9] -> \"8->9\".",
            "An empty input array produces an empty list of ranges."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "summaryRanges",
        "params": [("nums", "int[]")],
        "ret": "List<String>",
        "py": """        res = []
        n = len(nums)
        i = 0
        while i < n:
            j = i
            while j + 1 < n and nums[j + 1] == nums[j] + 1:
                j += 1
            if i == j:
                res.append(str(nums[i]))
            else:
                res.append(f"{nums[i]}->{nums[j]}")
            i = j + 1
        return res""",
        "java": """        List<String> res = new ArrayList<>();
        int n = nums.length;
        int i = 0;
        while (i < n) {
            int j = i;
            while (j + 1 < n && (long) nums[j + 1] == (long) nums[j] + 1L) {
                j++;
            }
            if (i == j) {
                res.add(Integer.toString(nums[i]));
            } else {
                res.add(nums[i] + "->" + nums[j]);
            }
            i = j + 1;
        }
        return res;""",
        "visible": [
            {"nums": [0, 1, 2, 4, 5, 7]},
            {"nums": [0, 2, 3, 4, 6, 8, 9]},
            {"nums": []},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [-1, 0, 1]},
            {"nums": [1, 3, 5, 7]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-2147483648, -2147483647, 2147483647]},
            {"nums": [-10, -9, -8, -5, -4, 0, 2, 3]},
            {"nums": [0, 1]},
            {"nums": [0, 2]},
            {"nums": _rand_sorted_unique(2000, 9601)},
        ],
    },
    {
        "slug": "97-number-of-zero-filled-subarrays",
        "title": "Number of Zero-Filled Subarrays",
        "difficulty": "Medium",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": "Given an integer array `nums`, return the total number of contiguous non-empty subarrays filled entirely with `0`. Because the answer may exceed a 32-bit signed integer, return it as a 64-bit integer.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "A maximal contiguous block of `k` zeros contributes `k * (k + 1) / 2` zero-filled subarrays.",
            "Equivalently, track the current consecutive zero run length `run` as you scan; each zero adds `run` new subarrays ending at that index."
        ],
        "explanations": [
            "There are two blocks of length 2, each contributing 2 * 3 / 2 = 3 subarrays, for a total of 6.",
            "A block of 3 zeros contributes 6 subarrays and a block of 2 zeros contributes 3, totaling 9.",
            "There are no zeros in the array, so the count is 0."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "zeroFilledSubarray",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        ans = 0
        run = 0
        for x in nums:
            if x == 0:
                run += 1
                ans += run
            else:
                run = 0
        return ans""",
        "java": """        long ans = 0;
        long run = 0;
        for (int x : nums) {
            if (x == 0) {
                run++;
                ans += run;
            } else {
                run = 0;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 3, 0, 0, 2, 0, 0, 4]},
            {"nums": [0, 0, 0, 2, 0, 0]},
            {"nums": [2, 10, 2019]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [0, 0, 0, 0]},
            {"nums": [0, 1, 0, 1, 0]},
            {"nums": [-5, 0, 0, -5, 0]},
            {"nums": [0] * 10},
            {"nums": [1, 0, 0, 0, 1]},
            {"nums": [-1000000000, 0, 1000000000, 0, 0]},
            {"nums": [0] * 5000},
        ],
    },
    {
        "slug": "98-longest-even-odd-subarray-with-threshold",
        "title": "Longest Even Odd Subarray With Threshold",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": "You are given a 0-indexed integer array `nums` and an integer `threshold`. Return the length of the longest contiguous subarray `nums[l..r]` that satisfies all three conditions: `nums[l] % 2 == 0`, adjacent elements have alternating parity (`nums[i] % 2 != nums[i + 1] % 2` for all `l <= i < r`), and `nums[i] <= threshold` for all `l <= i <= r`. Return `0` if no valid subarray exists.",
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
            "1 <= threshold <= 10^5"
        ],
        "hints": [
            "Advance a slow pointer `i` to the next even number `<= threshold`, then expand a fast pointer `j` as long as `nums[j] <= threshold` and its parity alternates with `nums[j - 1]`.",
            "No valid subarray starting strictly inside `(i, j)` can extend past `j - 1`, so jumping directly to `i = j` gives an exact O(n) pass."
        ],
        "explanations": [
            "The subarray [2, 5, 4] starts with an even number, alternates even-odd-even, and stays <= 5, giving length 3.",
            "Only [2] satisfies all constraints, giving length 1.",
            "The subarray [2, 3, 4] stays <= 4 and alternates parity, giving length 3 (5 exceeds threshold)."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestAlternatingSubarray",
        "params": [("nums", "int[]"), ("threshold", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        best = 0
        i = 0
        while i < n:
            if nums[i] > threshold or (nums[i] & 1) != 0:
                i += 1
                continue
            j = i + 1
            while j < n and nums[j] <= threshold and (nums[j] & 1) != (nums[j - 1] & 1):
                j += 1
            if j - i > best:
                best = j - i
            i = j
        return best""",
        "java": """        int n = nums.length;
        int best = 0;
        int i = 0;
        while (i < n) {
            if (nums[i] > threshold || (nums[i] & 1) != 0) {
                i++;
                continue;
            }
            int j = i + 1;
            while (j < n && nums[j] <= threshold && (nums[j] & 1) != (nums[j - 1] & 1)) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j;
        }
        return best;""",
        "visible": [
            {"nums": [3, 2, 5, 4], "threshold": 5},
            {"nums": [1, 2], "threshold": 2},
            {"nums": [2, 3, 4, 5], "threshold": 4},
        ],
        "hidden": [
            {"nums": [1, 3, 5, 7], "threshold": 10},
            {"nums": [10, 20, 30], "threshold": 5},
            {"nums": [4], "threshold": 4},
            {"nums": [4], "threshold": 3},
            {"nums": [2, 2, 3, 4, 5], "threshold": 5},
            {"nums": [2, 3, 3, 4, 5, 6], "threshold": 6},
            {"nums": [4, 10, 3], "threshold": 10},
            {"nums": [2, 3, 4, 5, 6, 7], "threshold": 10},
            {"nums": _rand_ints(2500, 1, 100, 9801), "threshold": 80},
        ],
    },
    {
        "slug": "99-longest-alternating-subarray",
        "title": "Longest Alternating Subarray",
        "difficulty": "Easy",
        "subtopic": "Fast & Slow",
        "companies": ["Amazon", "Adobe", "Bloomberg"],
        "desc": "You are given a 0-indexed integer array `nums`. A contiguous subarray `s` of length `m >= 2` is called alternating if `s[1] - s[0] == 1` and for every `k` from `1` to `m - 1`, `s[k] - s[k - 1] == (-1)^(k - 1)` (that is, differences alternate `+1, -1, +1, -1, ...`). Return the maximum length of all alternating subarrays in `nums`, or `-1` if no such subarray exists.",
        "cons": [
            "2 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5"
        ],
        "hints": [
            "Once `nums[i + 1] - nums[i] == 1`, a valid alternating subarray repeats the two values `nums[i]` and `nums[i + 1]`, so expand `j` while `nums[j] == nums[j - 2]`.",
            "When the expansion stops at `j`, jump the slow pointer to `i = j - 1` (not `j`) because `(nums[j - 1], nums[j])` might start a new `+1` alternating run."
        ],
        "explanations": [
            "The subarray [3, 4, 3, 4] has differences +1, -1, +1 and length 4.",
            "Both [4, 5] and [5, 6] are valid alternating subarrays of length 2.",
            "No adjacent pair increases by +1, so return -1."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "alternatingSubarray",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        best = -1
        i = 0
        while i < n - 1:
            if nums[i + 1] - nums[i] != 1:
                i += 1
                continue
            j = i + 2
            while j < n and nums[j] == nums[j - 2]:
                j += 1
            if j - i > best:
                best = j - i
            i = j - 1
        return best""",
        "java": """        int n = nums.length;
        int best = -1;
        int i = 0;
        while (i < n - 1) {
            if (nums[i + 1] - nums[i] != 1) {
                i++;
                continue;
            }
            int j = i + 2;
            while (j < n && nums[j] == nums[j - 2]) {
                j++;
            }
            if (j - i > best) {
                best = j - i;
            }
            i = j - 1;
        }
        return best;""",
        "visible": [
            {"nums": [2, 3, 4, 3, 4]},
            {"nums": [4, 5, 6]},
            {"nums": [5, 4, 3, 2]},
        ],
        "hidden": [
            {"nums": [1, 2]},
            {"nums": [2, 1]},
            {"nums": [3, 3, 3, 3]},
            {"nums": [1, 2, 1, 2, 1, 2]},
            {"nums": [10, 11, 10, 9, 10, 11, 10, 11]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [2, 3, 2, 3, 4, 5, 4, 5, 4]},
            {"nums": [1, 3, 5, 7, 9]},
            {"nums": _rand_alt_array(2500, 9901)},
        ],
    },
    {
        "slug": "100-detect-two-speed-runner-meeting-time",
        "title": "Minimum Steps for Two-Speed Runners to Meet",
        "difficulty": "Hard",
        "subtopic": "Fast & Slow",
        "companies": ["Google", "Meta", "Uber", "Goldman Sachs"],
        "desc": "You are given an integer array `nextIdx` of length `n` (`0 <= nextIdx[i] < n`) defining a directed functional graph `i -> nextIdx[i]`, along with two starting indices `start1` and `start2`. At tick `t = 0`, runner 1 is at `start1` and runner 2 is at `start2`. On each tick, runner 1 advances 1 step (`p = nextIdx[p]`) while runner 2 simultaneously advances 2 steps (`q = nextIdx[nextIdx[q]]`). Return the earliest tick `t >= 0` at which both runners occupy the same index (`p == q`), or `-1` if they never meet.",
        "cons": [
            "1 <= nextIdx.length <= 10^5",
            "0 <= nextIdx[i] < nextIdx.length",
            "0 <= start1, start2 < nextIdx.length"
        ],
        "hints": [
            "Once both runners enter cycles, they can only meet if they are on the same cycle of length `L`; because their relative speed is `2 - 1 = 1` (always coprime to `L`), they are guaranteed to meet within `< L` ticks after both enter that cycle.",
            "Since each runner enters its cycle in at most `n - L` ticks, any possible meeting must occur at some tick `t <= n - 1` — otherwise the runners lie on disjoint cycles and will never meet."
        ],
        "explanations": [
            "t=0: (0,2), t=1: (1,4), t=2: (2,3), t=3: (3,2), t=4: (4,4), so they first meet at tick 4.",
            "Runner 1 cycles on {0, 1} while runner 2 cycles on {2, 3}; the cycles are disjoint so they never meet (-1).",
            "t=0: (1,0), t=1: (2,2), meeting on the tail at tick 1 before entering the cycle."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "earliestMeetingTick",
        "params": [("nextIdx", "int[]"), ("start1", "int"), ("start2", "int")],
        "ret": "int",
        "py": """        n = len(nextIdx)
        p = start1
        q = start2
        for t in range(n):
            if p == q:
                return t
            p = nextIdx[p]
            q = nextIdx[nextIdx[q]]
        return -1""",
        "java": """        int n = nextIdx.length;
        int p = start1;
        int q = start2;
        for (int t = 0; t < n; t++) {
            if (p == q) {
                return t;
            }
            p = nextIdx[p];
            q = nextIdx[nextIdx[q]];
        }
        return -1;""",
        "visible": [
            {"nextIdx": [1, 2, 3, 4, 2], "start1": 0, "start2": 2},
            {"nextIdx": [1, 0, 3, 2], "start1": 0, "start2": 2},
            {"nextIdx": [1, 2, 3, 3], "start1": 1, "start2": 0},
        ],
        "hidden": [
            {"nextIdx": [0], "start1": 0, "start2": 0},
            {"nextIdx": [0, 1], "start1": 0, "start2": 1},
            {"nextIdx": [1, 2, 3, 0], "start1": 1, "start2": 1},
            {"nextIdx": [1, 2, 3, 0], "start1": 0, "start2": 1},
            {"nextIdx": [1, 2, 3, 0], "start1": 0, "start2": 2},
            {"nextIdx": [1, 2, 3, 4, 5, 3], "start1": 0, "start2": 1},
            {"nextIdx": [1, 2, 3, 3], "start1": 0, "start2": 3},
            {"nextIdx": _STRESS_100_SAME_NEXT, "start1": _STRESS_100_SAME_S1, "start2": _STRESS_100_SAME_S2},
            {"nextIdx": _STRESS_100_DIFF_NEXT, "start1": _STRESS_100_DIFF_S1, "start2": _STRESS_100_DIFF_S2},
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
        assert len(p["hints"]) == 2, f"Expected 2 hints: {p['slug']}"
        assert len(p["visible"]) == 3, f"Expected 3 visible tests: {p['slug']}"
        assert len(p["hidden"]) == 9, f"Expected 9 hidden tests: {p['slug']}"
        assert len(p["explanations"]) == 3, f"Expected 3 explanations: {p['slug']}"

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

    print(f"Generated {len(TASKS)} two-pointers problems (73-100) cleanly.")


if __name__ == "__main__":
    main()
