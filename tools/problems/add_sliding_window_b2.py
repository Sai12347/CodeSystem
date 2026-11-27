#!/usr/bin/env python3
"""Generate sliding-window problems 44-72 (Batch 2) for AlgoPlay."""
from __future__ import annotations

import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "sliding-window"

ALLOWED_SUBTOPICS = {
    "Fixed Window",
    "Dynamic Window",
    "At Most K Elements",
    "Substring Frequency",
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


def _rand_bin_arr(seed: int, n: int, p1: float = 0.5) -> list[int]:
    rng = random.Random(seed)
    return [1 if rng.random() < p1 else 0 for _ in range(n)]


def _rand_str(seed: int, n: int, alphabet: str) -> str:
    rng = random.Random(seed)
    return "".join(rng.choice(alphabet) for _ in range(n))


def _rand_tiles(seed: int, n: int, max_len: int, max_gap: int, shuffle: bool = True) -> list[list[int]]:
    rng = random.Random(seed)
    tiles: list[list[int]] = []
    cur = rng.randint(1, 5)
    for _ in range(n):
        length = rng.randint(1, max_len)
        tiles.append([cur, cur + length - 1])
        cur = cur + length + rng.randint(1, max_gap)
    if shuffle:
        rng.shuffle(tiles)
    return tiles


def _rand_continuous_near(seed: int, n: int, span: int) -> list[int]:
    rng = random.Random(seed)
    base = rng.randint(1000, 100000)
    arr = [base + rng.randint(0, span) for _ in range(n)]
    rng.shuffle(arr)
    return arr


def _rand_vowel_word(seed: int, n: int, vowel_prob: float = 0.7) -> str:
    rng = random.Random(seed)
    vowels = "aeiou"
    consonants = "bcdfghjklmnpqrstvwxyz"
    out = []
    for _ in range(n):
        if rng.random() < vowel_prob:
            out.append(rng.choice(vowels))
        else:
            out.append(rng.choice(consonants))
    return "".join(out)


TASKS = [
    # ==================================================================
    # 44-58: Dynamic Window
    # ==================================================================
    {
        "slug": "44-minimum-consecutive-cards-to-pick-up",
        "title": "Minimum Consecutive Cards to Pick Up",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given an integer array `cards` where `cards[i]` represents the value of the `i`-th card. "
            "A pair of cards is **matching** if both cards have the same value.\n\n"
            "Return the **minimum** number of consecutive cards you must pick up to obtain at least one pair of matching cards. "
            "If it is impossible to pick up a matching pair, return `-1`."
        ),
        "cons": [
            "1 <= cards.length <= 10^5",
            "0 <= cards[i] <= 10^6",
        ],
        "hints": [
            "Any shortest valid subarray containing a duplicate value must start and end with two consecutive occurrences of that same value.",
            "Track the most recent index of each card value in a hash map; whenever a value repeats at index `i`, update the answer with `i - last_seen[val] + 1`.",
        ],
        "explanations": [
            "Picking up [3, 4, 2, 3] or [4, 2, 3, 4] gives a matching pair with 4 consecutive cards, which is minimal.",
            "All card values are distinct, so no matching pair exists; return -1.",
            "The adjacent cards [9, 9] at indices 0 and 1 form a matching pair of length 2.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "minimumCardPickup",
        "params": [("cards", "int[]")],
        "ret": "int",
        "py": """        last_seen = {}
        best = len(cards) + 1
        for i, val in enumerate(cards):
            if val in last_seen:
                dist = i - last_seen[val] + 1
                if dist < best:
                    best = dist
            last_seen[val] = i
        return best if best <= len(cards) else -1""",
        "java": """        Map<Integer, Integer> lastSeen = new HashMap<>();
        int best = cards.length + 1;
        for (int i = 0; i < cards.length; i++) {
            Integer prev = lastSeen.put(cards[i], i);
            if (prev != null) {
                int dist = i - prev + 1;
                if (dist < best) {
                    best = dist;
                }
            }
        }
        return best <= cards.length ? best : -1;""",
        "visible": [
            {"cards": [3, 4, 2, 3, 4, 7]},
            {"cards": [1, 0, 5, 3]},
            {"cards": [9, 9, 1, 2, 9]},
        ],
        "hidden": [
            {"cards": [0]},
            {"cards": [7, 7]},
            {"cards": [1, 2, 3, 4, 1]},
            {"cards": [5, 1, 2, 3, 4, 5, 6, 7, 6]},
            {"cards": [0, 1000000, 500000, 0]},
            {"cards": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]},
            {"cards": [4, 3, 2, 1, 2, 3, 4]},
            {"cards": _rand_ints(4401, 1500, 0, 400)},
            {"cards": list(range(2000)) + [1000]},
        ],
    },
    {
        "slug": "45-max-consecutive-ones-ii",
        "title": "Max Consecutive Ones II",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Meta", "Amazon", "Microsoft"],
        "desc": (
            "Given a binary array `nums`, return the **maximum** number of consecutive `1`s in the array "
            "if you can flip at most one `0` to a `1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "`nums[i]` is either `0` or `1`.",
        ],
        "hints": [
            "Reframe the goal as finding the longest contiguous subarray that contains at most one `0`.",
            "Expand the right pointer while counting zeros in the window; whenever the zero count exceeds `1`, advance the left pointer until at most one `0` remains.",
        ],
        "explanations": [
            "Flipping the zero at index 1 yields [1, 1, 1, 1, 0], which has 4 consecutive 1s.",
            "Flipping either the zero at index 1 or the zero at index 4 produces 4 consecutive 1s.",
            "Flipping any single zero gives a run of 1 consecutive one.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "findMaxConsecutiveOnes",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        left = 0
        zeros = 0
        best = 0
        for right, val in enumerate(nums):
            if val == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        int left = 0;
        int zeros = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] == 0) {
                zeros++;
            }
            while (zeros > 1) {
                if (nums[left] == 0) {
                    zeros--;
                }
                left++;
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [1, 0, 1, 1, 0]},
            {"nums": [1, 0, 1, 1, 0, 1]},
            {"nums": [0, 0, 0]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [1]},
            {"nums": [1, 1, 1, 1, 1]},
            {"nums": [0, 1, 1, 1, 1]},
            {"nums": [1, 1, 1, 1, 0]},
            {"nums": [1, 0, 0, 1, 1, 1, 0, 1, 1]},
            {"nums": [0, 1, 0, 1, 0, 1, 0, 1]},
            {"nums": _rand_bin_arr(4501, 1500, 0.75)},
            {"nums": _rand_bin_arr(4502, 2500, 0.9)},
        ],
    },
    {
        "slug": "46-longest-continuous-subarray-abs-diff-limit",
        "title": "Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Uber", "Amazon", "Meta"],
        "desc": (
            "Given an array of integers `nums` and an integer `limit`, return the size of the **longest** non-empty "
            "contiguous subarray such that the absolute difference between any two elements of this subarray is less than "
            "or equal to `limit`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "0 <= limit <= 10^9",
        ],
        "hints": [
            "The maximum absolute difference between any two elements in a subarray is simply `max(subarray) - min(subarray)`.",
            "Maintain two monotonic deques storing indices for the sliding window maximum and minimum; whenever `nums[max_dq[0]] - nums[min_dq[0]] > limit`, advance `left` and pop expired indices.",
        ],
        "explanations": [
            "Subarrays [2, 4] (diff 2) and [4, 7] (diff 3) are the longest valid subarrays, each of length 2.",
            "The subarray [2, 4, 7, 2] has max 7 and min 2 (diff 5 <= 5), giving length 4.",
            "With limit 0, all elements in the subarray must be identical; [2, 2, 2] has length 3.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestSubarray",
        "params": [("nums", "int[]"), ("limit", "int")],
        "ret": "int",
        "py": """        max_dq = deque()
        min_dq = deque()
        left = 0
        best = 0
        for right, val in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= val:
                max_dq.pop()
            max_dq.append(right)
            while min_dq and nums[min_dq[-1]] >= val:
                min_dq.pop()
            min_dq.append(right)
            while nums[max_dq[0]] - nums[min_dq[0]] > limit:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            while (!maxDq.isEmpty() && nums[maxDq.peekLast()] <= val) {
                maxDq.pollLast();
            }
            maxDq.offerLast(right);
            while (!minDq.isEmpty() && nums[minDq.peekLast()] >= val) {
                minDq.pollLast();
            }
            minDq.offerLast(right);
            while ((long) nums[maxDq.peekFirst()] - nums[minDq.peekFirst()] > limit) {
                left++;
                if (maxDq.peekFirst() < left) {
                    maxDq.pollFirst();
                }
                if (minDq.peekFirst() < left) {
                    minDq.pollFirst();
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [8, 2, 4, 7], "limit": 4},
            {"nums": [10, 1, 2, 4, 7, 2], "limit": 5},
            {"nums": [4, 2, 2, 2, 4, 4, 2, 2], "limit": 0},
        ],
        "hidden": [
            {"nums": [5], "limit": 0},
            {"nums": [1, 1000000000], "limit": 999999999},
            {"nums": [1, 1000000000], "limit": 999999998},
            {"nums": [1, 5, 6, 7, 8, 10, 6, 5, 6], "limit": 4},
            {"nums": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1], "limit": 3},
            {"nums": [5, 5, 5, 5, 5, 5], "limit": 0},
            {"nums": [1, 10, 2, 9, 3, 8, 4, 7, 5, 6], "limit": 5},
            {"nums": _rand_ints(4601, 1500, 1, 200), "limit": 30},
            {"nums": _rand_ints(4602, 2500, 1, 1000000), "limit": 250000},
        ],
    },
    {
        "slug": "47-continuous-subarrays-within-two",
        "title": "Continuous Subarrays",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given a 0-indexed integer array `nums`. A contiguous subarray `nums[i..j]` is called **continuous** "
            "if for every pair of indices `i <= i1, i2 <= j`, the condition `|nums[i1] - nums[i2]| <= 2` holds.\n\n"
            "Return the total number of continuous subarrays."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "A subarray is continuous if and only if its maximum minus its minimum is at most `2`.",
            "Use two monotonic deques to maintain the window maximum and minimum as `right` advances; shrink `left` until `max - min <= 2`, then add `right - left + 1` to the 64-bit total.",
        ],
        "explanations": [
            "There are 4 single-element subarrays, 3 subarrays of size 2 ([5,4], [4,2], [2,4]), and 1 of size 3 ([4,2,4]), totaling 8.",
            "Every subarray of [1, 2, 3] has max - min <= 2, giving 3 * 4 / 2 = 6 continuous subarrays.",
            "Adjacent elements differ by 4, so only the 3 single-element subarrays are continuous.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "continuousSubarrays",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        max_dq = deque()
        min_dq = deque()
        left = 0
        total = 0
        for right, val in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= val:
                max_dq.pop()
            max_dq.append(right)
            while min_dq and nums[min_dq[-1]] >= val:
                min_dq.pop()
            min_dq.append(right)
            while nums[max_dq[0]] - nums[min_dq[0]] > 2:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
            total += right - left + 1
        return total""",
        "java": """        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int left = 0;
        long total = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            while (!maxDq.isEmpty() && nums[maxDq.peekLast()] <= val) {
                maxDq.pollLast();
            }
            maxDq.offerLast(right);
            while (!minDq.isEmpty() && nums[minDq.peekLast()] >= val) {
                minDq.pollLast();
            }
            minDq.offerLast(right);
            while ((long) nums[maxDq.peekFirst()] - nums[minDq.peekFirst()] > 2) {
                left++;
                if (maxDq.peekFirst() < left) {
                    maxDq.pollFirst();
                }
                if (minDq.peekFirst() < left) {
                    minDq.pollFirst();
                }
            }
            total += right - left + 1;
        }
        return total;""",
        "visible": [
            {"nums": [5, 4, 2, 4]},
            {"nums": [1, 2, 3]},
            {"nums": [1, 5, 9]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [7, 7, 7, 7, 7]},
            {"nums": [1, 3, 1, 3, 1, 3]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [1000000000, 999999998, 999999999, 1000000000]},
            {"nums": [65, 66, 67, 66, 66, 65, 64, 65, 65, 64]},
            {"nums": [10, 8, 11, 9, 12, 10]},
            {"nums": _rand_ints(4701, 1500, 10, 15)},
            {"nums": [500] * 2500},
        ],
    },
    {
        "slug": "48-count-subarrays-where-max-element-appears-at-least-k-times",
        "title": "Count Subarrays Where Max Element Appears at Least K Times",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`.\n\n"
            "Return the number of contiguous subarrays where the **maximum** element of the entire array `nums` "
            "appears **at least** `k` times in that subarray."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^6",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "First find `mx = max(nums)` in a single pass. Now you only need to count subarrays containing at least `k` occurrences of `mx`.",
            "Maintain a sliding window `[left..right]` containing fewer than `k` copies of `mx`; whenever `count == k`, advance `left` until `count < k`, and add `left` (the number of valid start indices `0..left-1`) to the answer.",
        ],
        "explanations": [
            "The maximum element is 3; the 6 subarrays containing at least two 3s are [1,3,2,3], [1,3,2,3,3], [3,2,3], [3,2,3,3], [2,3,3], and [3,3].",
            "The maximum element 4 appears only once in the array, so no subarray contains it 3 times.",
            "The maximum element 5 appears at every index, so all 6 non-empty subarrays contain at least one 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubarrays",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        mx = max(nums)
        left = 0
        cnt = 0
        ans = 0
        for val in nums:
            if val == mx:
                cnt += 1
            while cnt >= k:
                if nums[left] == mx:
                    cnt -= 1
                left += 1
            ans += left
        return ans""",
        "java": """        int mx = nums[0];
        for (int v : nums) {
            if (v > mx) {
                mx = v;
            }
        }
        int left = 0;
        int cnt = 0;
        long ans = 0;
        for (int val : nums) {
            if (val == mx) {
                cnt++;
            }
            while (cnt >= k) {
                if (nums[left] == mx) {
                    cnt--;
                }
                left++;
            }
            ans += left;
        }
        return ans;""",
        "visible": [
            {"nums": [1, 3, 2, 3, 3], "k": 2},
            {"nums": [1, 4, 2, 1], "k": 3},
            {"nums": [5, 5, 5], "k": 1},
        ],
        "hidden": [
            {"nums": [10], "k": 1},
            {"nums": [10], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [2, 2, 2, 2, 2], "k": 5},
            {"nums": [61, 23, 38, 23, 56, 40, 82, 56, 82, 82, 82, 70, 8, 69, 8, 7, 19, 14, 58, 42, 82, 10, 82, 78, 15, 82], "k": 2},
            {"nums": [1, 1000000, 1, 1000000, 1], "k": 2},
            {"nums": [9, 1, 2, 3, 9, 4, 5, 9], "k": 3},
            {"nums": _rand_ints(4801, 1500, 1, 5), "k": 20},
            {"nums": [100] * 2500, "k": 1},
        ],
    },
    {
        "slug": "49-count-subarrays-with-score-less-than-k",
        "title": "Count Subarrays With Score Less Than K",
        "difficulty": "Hard",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Meta", "Amazon", "Uber"],
        "desc": (
            "The **score** of an array is defined as the product of its sum and its length: "
            "`score(arr) = sum(arr) * arr.length`.\n\n"
            "Given a positive integer array `nums` and an integer `k`, return the number of non-empty contiguous subarrays "
            "of `nums` whose score is **strictly less** than `k`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
            "1 <= k <= 10^15",
        ],
        "hints": [
            "Because every element is strictly positive, both the subarray sum and subarray length strictly decrease when shrinking from the left, making the score strictly monotonic.",
            "Expand `right`, add `nums[right]` to a 64-bit `window_sum`, shrink `left` while `window_sum * (right - left + 1) >= k`, and add `right - left + 1` valid subarrays ending at `right`.",
        ],
        "explanations": [
            "The 6 valid subarrays with score < 10 are [2], [1], [4], [3], [5], and [2, 1] (score 3 * 2 = 6).",
            "Every subarray except [1, 1, 1] (score 3 * 3 = 9 >= 5) has score < 5, yielding 5 subarrays.",
            "Even single-element subarrays have score >= 5, so 0 subarrays satisfy score < 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubarrays",
        "params": [("nums", "int[]"), ("k", "long")],
        "ret": "long",
        "py": """        left = 0
        window_sum = 0
        ans = 0
        for right, val in enumerate(nums):
            window_sum += val
            while left <= right and window_sum * (right - left + 1) >= k:
                window_sum -= nums[left]
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        int left = 0;
        long windowSum = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            windowSum += nums[right];
            while (left <= right && windowSum * (right - left + 1) >= k) {
                windowSum -= nums[left];
                left++;
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [2, 1, 4, 3, 5], "k": 10},
            {"nums": [1, 1, 1], "k": 5},
            {"nums": [5, 6, 7], "k": 5},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1], "k": 2},
            {"nums": [100000, 100000, 100000], "k": 1000000000000000},
            {"nums": [100000, 100000, 100000], "k": 400000},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 20},
            {"nums": [9, 1, 1, 1, 9], "k": 10},
            {"nums": [2, 2, 2, 2, 2, 2], "k": 18},
            {"nums": _rand_ints(4901, 1500, 1, 500), "k": 500000},
            {"nums": _rand_ints(4902, 2500, 1, 100000), "k": 100000000000},
        ],
    },
    {
        "slug": "50-shortest-subarray-with-and-at-most-k",
        "title": "Shortest Subarray With Bitwise AND At Most K",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an array `nums` of **non-negative** integers and a non-negative integer `k`.\n\n"
            "Return the length of the **shortest** non-empty contiguous subarray of `nums` whose bitwise AND of all its elements "
            "is less than or equal to `k`. If no such subarray exists, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
            "0 <= k <= 10^9",
        ],
        "hints": [
            "Extending a subarray can only clear bits in its bitwise AND (monotonically non-increasing), while shrinking from the left can only restore bits (monotonically non-decreasing).",
            "Maintain a 30-element array `zero_count[b]` counting how many elements in the current window have bit `b` equal to `0`; bit `b` is `1` in the window AND if and only if `zero_count[b] == 0`.",
        ],
        "explanations": [
            "3 & 5 = 1 and 5 & 6 = 4 are both > 0, whereas 3 & 5 & 6 = 0 <= 0, so the shortest valid subarray has length 3.",
            "The single element [2] already has bitwise AND 2 <= 2, giving minimum length 1.",
            "Every non-empty subarray has bitwise AND >= 7 > 5, so return -1.",
        ],
        "time": "O(n log M)",
        "space": "O(1)",
        "method": "minimumSubarrayLength",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        zero_count = [0] * 30
        best = n + 1
        left = 0

        def current_and() -> int:
            val = 0
            for b in range(30):
                if zero_count[b] == 0:
                    val |= 1 << b
            return val

        for right, x in enumerate(nums):
            for b in range(30):
                if ((x >> b) & 1) == 0:
                    zero_count[b] += 1
            while left <= right and current_and() <= k:
                cur = right - left + 1
                if cur < best:
                    best = cur
                y = nums[left]
                for b in range(30):
                    if ((y >> b) & 1) == 0:
                        zero_count[b] -= 1
                left += 1
        return best if best <= n else -1""",
        "java": """        int n = nums.length;
        int[] zeroCount = new int[30];
        int best = n + 1;
        int left = 0;
        for (int right = 0; right < n; right++) {
            int x = nums[right];
            for (int b = 0; b < 30; b++) {
                if (((x >> b) & 1) == 0) {
                    zeroCount[b]++;
                }
            }
            while (left <= right && currentAnd(zeroCount) <= k) {
                int cur = right - left + 1;
                if (cur < best) {
                    best = cur;
                }
                int y = nums[left];
                for (int b = 0; b < 30; b++) {
                    if (((y >> b) & 1) == 0) {
                        zeroCount[b]--;
                    }
                }
                left++;
            }
        }
        return best <= n ? best : -1;""",
        "java_helpers": """
    private int currentAnd(int[] zeroCount) {
        int val = 0;
        for (int b = 0; b < 30; b++) {
            if (zeroCount[b] == 0) {
                val |= (1 << b);
            }
        }
        return val;
    }""",
        "visible": [
            {"nums": [3, 5, 6], "k": 0},
            {"nums": [6, 3, 2, 1], "k": 2},
            {"nums": [7, 15, 7], "k": 5},
        ],
        "hidden": [
            {"nums": [0], "k": 0},
            {"nums": [1], "k": 0},
            {"nums": [15, 14, 13, 11, 7], "k": 0},
            {"nums": [1000000000, 999999999, 536870911], "k": 500000000},
            {"nums": [31, 30, 29, 27, 23, 15], "k": 1},
            {"nums": [12, 10, 6, 14, 9], "k": 4},
            {"nums": [1023, 1023, 1023, 1023], "k": 1022},
            {"nums": _rand_ints(5001, 1000, 1, 1023), "k": 3},
            {"nums": [((1 << 29) - 1) ^ (1 << (i % 20)) for i in range(2000)], "k": 1000},
        ],
    },
    {
        "slug": "51-maximum-white-tiles-covered-by-a-carpet",
        "title": "Maximum White Tiles Covered by a Carpet",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "You are given a 2D integer array `tiles` where `tiles[i] = [l_i, r_i]` indicates that every tile from "
            "`l_i` to `r_i` inclusive is painted white. You are also given an integer `carpetLen`, the length of a single "
            "carpet that can be placed anywhere along the number line.\n\n"
            "The intervals in `tiles` are guaranteed to be **non-overlapping**, though they may be given in any order.\n\n"
            "Return the **maximum** number of white tiles that can be covered by the carpet."
        ),
        "cons": [
            "1 <= tiles.length <= 5 * 10^4",
            "tiles[i].length == 2",
            "1 <= l_i <= r_i <= 10^9",
            "1 <= carpetLen <= 10^9",
            "The intervals in `tiles` are pairwise non-overlapping.",
        ],
        "hints": [
            "Sort the intervals by start coordinate; there always exists an optimal carpet placement whose left end aligns with the start `l_i` of some white tile interval.",
            "Slide a window `[left..right)` over the sorted intervals tracking the count of white tiles in fully covered intervals, plus any partial overlap with `tiles[right]`.",
        ],
        "explanations": [
            "Placing the carpet from position 10 to 19 covers [10, 11] (2 tiles) and [12, 18] (7 tiles) for a maximum of 9 white tiles.",
            "Placing the carpet over [10, 11] covers both white tiles in that interval, giving 2.",
            "The single interval [1, 10] has 10 tiles, so a carpet of length 4 covers 4 white tiles.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maximumWhiteTiles",
        "params": [("tiles", "int[][]"), ("carpetLen", "int")],
        "ret": "int",
        "py": """        tiles.sort()
        n = len(tiles)
        cover = 0
        best = 0
        right = 0
        for left in range(n):
            end = tiles[left][0] + carpetLen - 1
            while right < n and tiles[right][1] <= end:
                cover += tiles[right][1] - tiles[right][0] + 1
                right += 1
            if right < n and tiles[right][0] <= end:
                partial = end - tiles[right][0] + 1
                if cover + partial > best:
                    best = cover + partial
            elif cover > best:
                best = cover
            if right > left:
                cover -= tiles[left][1] - tiles[left][0] + 1
            else:
                right = left + 1
        return best""",
        "java": """        Arrays.sort(tiles, (a, b) -> Integer.compare(a[0], b[0]));
        int n = tiles.length;
        int cover = 0;
        int best = 0;
        int right = 0;
        for (int left = 0; left < n; left++) {
            long end = (long) tiles[left][0] + carpetLen - 1;
            while (right < n && tiles[right][1] <= end) {
                cover += tiles[right][1] - tiles[right][0] + 1;
                right++;
            }
            if (right < n && tiles[right][0] <= end) {
                int partial = (int) (end - tiles[right][0] + 1);
                if (cover + partial > best) {
                    best = cover + partial;
                }
            } else if (cover > best) {
                best = cover;
            }
            if (right > left) {
                cover -= tiles[left][1] - tiles[left][0] + 1;
            } else {
                right = left + 1;
            }
        }
        return best;""",
        "visible": [
            {"tiles": [[1, 5], [10, 11], [12, 18], [20, 25], [30, 32]], "carpetLen": 10},
            {"tiles": [[10, 11], [1, 1]], "carpetLen": 2},
            {"tiles": [[1, 10]], "carpetLen": 4},
        ],
        "hidden": [
            {"tiles": [[5, 5]], "carpetLen": 1},
            {"tiles": [[1, 3], [4, 6], [7, 9]], "carpetLen": 9},
            {"tiles": [[1, 2], [100, 101], [200, 205]], "carpetLen": 3},
            {"tiles": [[1, 100], [102, 105], [107, 110]], "carpetLen": 5},
            {"tiles": [[999999990, 1000000000], [1, 5]], "carpetLen": 1000000000},
            {"tiles": [[50, 55], [10, 12], [20, 25], [14, 18], [30, 31]], "carpetLen": 15},
            {"tiles": [[1, 1], [3, 3], [5, 5], [7, 7], [9, 9]], "carpetLen": 6},
            {"tiles": _rand_tiles(5101, 600, 8, 6, True), "carpetLen": 120},
            {"tiles": _rand_tiles(5102, 1500, 20, 15, True), "carpetLen": 500},
        ],
    },
    {
        "slug": "52-minimum-number-of-operations-to-make-array-continuous",
        "title": "Minimum Number of Operations to Make Array Continuous",
        "difficulty": "Hard",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "You are given an integer array `nums` of length `n`. In one operation, you can replace any element in `nums` "
            "with **any** integer.\n\n"
            "`nums` is considered **continuous** if both of the following conditions are met:\n"
            "- All elements in `nums` are **unique**.\n"
            "- The difference between the **maximum** element and the **minimum** element in `nums` equals `n - 1`.\n\n"
            "Return the **minimum** number of operations needed to make `nums` continuous."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
        ],
        "hints": [
            "A continuous array of length `n` occupies an integer interval `[x, x + n - 1]` with no duplicates. Duplicates can never both be kept.",
            "Sort the deduplicated values `unique` and use a sliding window to find the maximum number of elements in `unique` that fit inside `[unique[left], unique[left] + n - 1]`; return `n - max_keep`.",
        ],
        "explanations": [
            "The array [4, 2, 5, 3] already has 4 unique elements spanning [2, 5], so 0 operations are needed.",
            "Replacing 6 with 4 gives [1, 2, 3, 5, 4], which is continuous in 1 operation.",
            "At most one original element fits inside any range of width 3, so 3 replacements are required.",
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "method": "minOperations",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        unique = sorted(set(nums))
        m = len(unique)
        best_keep = 0
        right = 0
        for left in range(m):
            limit = unique[left] + n - 1
            while right < m and unique[right] <= limit:
                right += 1
            keep = right - left
            if keep > best_keep:
                best_keep = keep
        return n - best_keep""",
        "java": """        int n = nums.length;
        Arrays.sort(nums);
        int m = 0;
        for (int i = 0; i < n; i++) {
            if (i == 0 || nums[i] != nums[i - 1]) {
                nums[m++] = nums[i];
            }
        }
        int bestKeep = 0;
        int right = 0;
        for (int left = 0; left < m; left++) {
            long limit = (long) nums[left] + n - 1;
            while (right < m && nums[right] <= limit) {
                right++;
            }
            int keep = right - left;
            if (keep > bestKeep) {
                bestKeep = keep;
            }
        }
        return n - bestKeep;""",
        "visible": [
            {"nums": [4, 2, 5, 3]},
            {"nums": [1, 2, 3, 5, 6]},
            {"nums": [1, 10, 100, 1000]},
        ],
        "hidden": [
            {"nums": [42]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [8, 5, 9, 9, 8, 4]},
            {"nums": [1, 1, 2, 2, 3, 3]},
            {"nums": [1000000000, 999999999, 999999997, 999999998]},
            {"nums": [41, 33, 29, 33, 35, 26, 47, 24, 18, 28]},
            {"nums": [10, 11, 12, 50, 51, 52, 53]},
            {"nums": _rand_continuous_near(5201, 1000, 1500)},
            {"nums": _rand_continuous_near(5202, 2500, 4000)},
        ],
    },
    {
        "slug": "53-longest-semi-repetitive-substring",
        "title": "Find the Longest Semi-Repetitive Substring",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given a 0-indexed string `s` consisting of digits from `'0'` to `'9'`.\n\n"
            "A string `t` is called **semi-repetitive** if there is **at most one** consecutive pair of the same digits "
            "inside `t` (i.e., at most one index `i` with `t[i] == t[i + 1]`).\n\n"
            "Return the length of the **longest** semi-repetitive substring of `s`."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "`s` consists only of digits `'0'` through `'9'`.",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` and track the count `pairs` of adjacent equal characters inside the window.",
            "Whenever `s[right] == s[right - 1]`, increment `pairs`; while `pairs > 1`, check whether `s[left] == s[left + 1]` before incrementing `left`.",
        ],
        "explanations": [
            "The substrings \"5223\" and \"2233\" each contain only one adjacent pair of identical digits, giving length 4.",
            "No two adjacent digits are equal, so the entire string \"5494\" of length 4 is semi-repetitive.",
            "Any substring of length 3 or more has at least two adjacent equal pairs, so the longest valid substring is \"11\" of length 2.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSemiRepetitiveSubstring",
        "params": [("s", "String")],
        "ret": "int",
        "py": """        n = len(s)
        left = 0
        pairs = 0
        best = 1
        for right in range(1, n):
            if s[right] == s[right - 1]:
                pairs += 1
            while pairs > 1:
                if s[left] == s[left + 1]:
                    pairs -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        int n = s.length();
        int left = 0;
        int pairs = 0;
        int best = 1;
        for (int right = 1; right < n; right++) {
            if (s.charAt(right) == s.charAt(right - 1)) {
                pairs++;
            }
            while (pairs > 1) {
                if (s.charAt(left) == s.charAt(left + 1)) {
                    pairs--;
                }
                left++;
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"s": "52233"},
            {"s": "5494"},
            {"s": "1111111"},
        ],
        "hidden": [
            {"s": "0"},
            {"s": "00"},
            {"s": "0001"},
            {"s": "1234567890"},
            {"s": "00101100"},
            {"s": "52233456789"},
            {"s": "1122334455"},
            {"s": _rand_str(5301, 1500, "0123456789")},
            {"s": _rand_str(5302, 2500, "012")},
        ],
    },
    {
        "slug": "54-find-the-longest-equal-subarray",
        "title": "Find the Longest Equal Subarray",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given a 0-indexed integer array `nums` and an integer `k`.\n\n"
            "A subarray is called **equal** if all of its elements are equal. You are allowed to delete **at most** `k` "
            "elements from `nums`.\n\n"
            "Return the length of the **longest** possible equal subarray after deleting at most `k` elements from `nums`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^5",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "An equal subarray of length `m` after at most `k` deletions corresponds to a contiguous window `[left..right]` in the original array where the most frequent element appears `m` times and `(right - left + 1) - m <= k`.",
            "Maintain a frequency map and running `max_freq` in a sliding window; whenever `(right - left + 1) - max_freq > k`, decrement `freq[nums[left]]` and advance `left` by 1. The final `max_freq` is the exact answer.",
        ],
        "explanations": [
            "Deleting elements at indices 2 and 4 leaves [3, 3, 3] at indices 1, 3, 5, an equal subarray of length 3.",
            "Deleting the two 2s in the middle merges the 1s into [1, 1, 1, 1] of length 4.",
            "With k = 0 deletions allowed, no two adjacent elements are equal, so the longest equal subarray has length 1.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "longestEqualSubarray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        freq = defaultdict(int)
        left = 0
        max_freq = 0
        for right, val in enumerate(nums):
            freq[val] += 1
            if freq[val] > max_freq:
                max_freq = freq[val]
            if (right - left + 1) - max_freq > k:
                freq[nums[left]] -= 1
                left += 1
        return max_freq""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int maxFreq = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            int count = freq.getOrDefault(val, 0) + 1;
            freq.put(val, count);
            if (count > maxFreq) {
                maxFreq = count;
            }
            if ((right - left + 1) - maxFreq > k) {
                int lv = nums[left++];
                freq.put(lv, freq.get(lv) - 1);
            }
        }
        return maxFreq;""",
        "visible": [
            {"nums": [1, 3, 2, 3, 1, 3], "k": 3},
            {"nums": [1, 1, 2, 2, 1, 1], "k": 2},
            {"nums": [4, 2, 4, 2, 4], "k": 0},
        ],
        "hidden": [
            {"nums": [1], "k": 0},
            {"nums": [1], "k": 1},
            {"nums": [7, 7, 7, 7, 7], "k": 0},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [1, 2, 1, 3, 1, 4, 1, 5, 1], "k": 3},
            {"nums": [3, 1, 5, 3, 1, 1, 5, 1], "k": 2},
            {"nums": [2, 2, 1, 1, 1, 2, 2, 2], "k": 3},
            {"nums": _rand_ints(5401, 1500, 1, 15), "k": 40},
            {"nums": _rand_ints(5402, 2500, 1, 100), "k": 100},
        ],
    },
    {
        "slug": "55-maximum-beauty-of-an-array-after-applying-operation",
        "title": "Maximum Beauty of an Array After Applying Operation",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given a 0-indexed integer array `nums` and a non-negative integer `k`.\n\n"
            "In one operation, you may choose an index `i` (at most once per index) and replace `nums[i]` with any integer "
            "in the inclusive range `[nums[i] - k, nums[i] + k]`.\n\n"
            "The **beauty** of the array is the maximum frequency of equal elements (equivalently, the length of the longest "
            "subsequence consisting of equal elements) after applying any number of operations. Return the **maximum** possible beauty."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^5",
            "0 <= k <= 10^5",
        ],
        "hints": [
            "Order does not matter for forming a subsequence of equal elements, so sort `nums` first.",
            "A group of elements can all be shifted to a common integer if and only if `max_elem - min_elem <= 2 * k`; find the longest such window in the sorted array.",
        ],
        "explanations": [
            "After sorting [1, 2, 4, 6], elements [1, 2, 4] can all be changed to 3 (or [2, 4, 6] to 4), yielding maximum beauty 3.",
            "All four elements are already equal, giving beauty 4.",
            "The intervals [-2, 4], [7, 13], and [17, 23] are pairwise disjoint, so the maximum beauty is 1.",
        ],
        "time": "O(n log n)",
        "space": "O(1)",
        "method": "maximumBeauty",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        nums.sort()
        limit = 2 * k
        left = 0
        best = 0
        for right, val in enumerate(nums):
            while val - nums[left] > limit:
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        Arrays.sort(nums);
        long limit = 2L * k;
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            while ((long) nums[right] - nums[left] > limit) {
                left++;
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [4, 6, 1, 2], "k": 2},
            {"nums": [1, 1, 1, 1], "k": 10},
            {"nums": [1, 10, 20], "k": 3},
        ],
        "hidden": [
            {"nums": [0], "k": 0},
            {"nums": [5, 5, 5, 6, 6], "k": 0},
            {"nums": [0, 100000], "k": 50000},
            {"nums": [0, 100000], "k": 49999},
            {"nums": [10, 2, 8, 4, 6, 12], "k": 3},
            {"nums": [49, 26], "k": 12},
            {"nums": [100, 102, 104, 106, 108, 110], "k": 4},
            {"nums": _rand_ints(5501, 1500, 0, 5000), "k": 400},
            {"nums": _rand_ints(5502, 2500, 0, 100000), "k": 15000},
        ],
    },
    {
        "slug": "56-count-complete-subarrays-in-an-array",
        "title": "Count Complete Subarrays in an Array",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given an array `nums` consisting of positive integers.\n\n"
            "We call a contiguous subarray of an array **complete** if the number of distinct elements in the subarray is "
            "equal to the number of distinct elements in the whole array.\n\n"
            "Return the number of **complete** subarrays."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "1 <= nums[i] <= 2000",
        ],
        "hints": [
            "Compute `target = len(set(nums))`, the total number of distinct elements in `nums`.",
            "Whenever a sliding window `[left..right]` contains all `target` distinct elements, every extension `[left..j]` for `j >= right` is also complete, adding `n - right` before shrinking `left`.",
        ],
        "explanations": [
            "There are 3 distinct elements {1, 2, 3}. The 4 complete subarrays are [1,3,1,2], [1,3,1,2,2], [3,1,2], and [3,1,2,2].",
            "There is only 1 distinct element, so all 4 * 5 / 2 = 10 non-empty subarrays are complete.",
            "All 3 elements are distinct, so only the full array [1, 2, 3] is complete.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countCompleteSubarrays",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        n = len(nums)
        target = len(set(nums))
        freq = {}
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) == target:
                ans += n - right
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
        return ans""",
        "java": """        int n = nums.length;
        Set<Integer> all = new HashSet<>();
        for (int v : nums) {
            all.add(v);
        }
        int target = all.size();
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int ans = 0;
        for (int right = 0; right < n; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() == target) {
                ans += n - right;
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 3, 1, 2, 2]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [1, 2, 3]},
        ],
        "hidden": [
            {"nums": [1]},
            {"nums": [1, 2, 1, 2]},
            {"nums": [2, 2, 1, 3, 3, 1, 2]},
            {"nums": [10, 20, 30, 10, 20, 30]},
            {"nums": [7, 8, 7, 8, 9]},
            {"nums": [1, 1, 1, 2, 1, 1, 1]},
            {"nums": [4, 3, 2, 1, 1, 2, 3, 4]},
            {"nums": _rand_ints(5601, 1000, 1, 12)},
            {"nums": _rand_ints(5602, 2500, 1, 25)},
        ],
    },
    {
        "slug": "57-minimum-window-sum-exceeding-target-sorted",
        "title": "Shortest Subarray With Sum Strictly Greater Than Target",
        "difficulty": "Easy",
        "subtopic": "Dynamic Window",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs"],
        "desc": (
            "Given an array of **positive** integers `nums` and a non-negative integer `target`, return the minimal length "
            "of a contiguous subarray whose sum is **strictly greater** than `target` (`sum > target`).\n\n"
            "If no such subarray exists, return `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^4",
            "0 <= target <= 10^9",
        ],
        "hints": [
            "Since all numbers in `nums` are strictly positive, expanding the right end strictly increases the window sum and advancing the left end strictly decreases it.",
            "Maintain a running 64-bit `window_sum`; whenever `window_sum > target`, record `right - left + 1` and shrink `left` while the strict inequality still holds.",
        ],
        "explanations": [
            "The subarray [4, 3] has sum 7 which is not strictly greater than 7; [2, 4, 3] has sum 9 > 7 and length 3.",
            "The single-element subarray [4] has sum 4 > 3, giving minimum length 1.",
            "The entire array sums to 4, which is not strictly greater than 4, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "minSubArrayLenStrictlyGreater",
        "params": [("nums", "int[]"), ("target", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        left = 0
        window_sum = 0
        best = n + 1
        for right, val in enumerate(nums):
            window_sum += val
            while window_sum > target:
                cur = right - left + 1
                if cur < best:
                    best = cur
                window_sum -= nums[left]
                left += 1
        return best if best <= n else 0""",
        "java": """        int n = nums.length;
        int left = 0;
        long windowSum = 0;
        int best = n + 1;
        for (int right = 0; right < n; right++) {
            windowSum += nums[right];
            while (windowSum > target) {
                int cur = right - left + 1;
                if (cur < best) {
                    best = cur;
                }
                windowSum -= nums[left++];
            }
        }
        return best <= n ? best : 0;""",
        "visible": [
            {"nums": [2, 3, 1, 2, 4, 3], "target": 7},
            {"nums": [1, 4, 4], "target": 3},
            {"nums": [1, 1, 1, 1], "target": 4},
        ],
        "hidden": [
            {"nums": [5], "target": 0},
            {"nums": [5], "target": 5},
            {"nums": [5], "target": 4},
            {"nums": [1, 2, 3, 4, 5], "target": 14},
            {"nums": [1, 2, 3, 4, 5], "target": 15},
            {"nums": [10, 2, 3, 10, 1, 1, 10], "target": 10},
            {"nums": [10000, 10000, 10000], "target": 20000},
            {"nums": _rand_ints(5701, 1500, 1, 200), "target": 2500},
            {"nums": _rand_ints(5702, 2500, 1, 10000), "target": 500000},
        ],
    },
    {
        "slug": "58-longest-subarray-with-product-at-most-k",
        "title": "Longest Subarray With Product At Most K",
        "difficulty": "Medium",
        "subtopic": "Dynamic Window",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Given an array of **positive** integers `nums` and a non-negative 64-bit integer `k`, return the length of "
            "the **longest** contiguous subarray whose product of all elements is less than or equal to `k`.\n\n"
            "If no non-empty subarray has product `<= k`, return `0`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^4",
            "0 <= k <= 10^12",
        ],
        "hints": [
            "Because all elements are positive integers (`>= 1`), the product of a window only stays equal or grows as you extend right, and only shrinks as you advance left.",
            "To prevent 64-bit overflow when multiplying `prod * nums[right]`, first skip/reset whenever `nums[right] > k`, and shrink while `prod > k // nums[right]` before performing `prod *= nums[right]`.",
        ],
        "explanations": [
            "The subarray [5, 2, 6] has product 60 <= 100 and length 3, whereas the full array has product 600 > 100.",
            "Every single element exceeds k = 1, so no valid non-empty subarray exists; return 0.",
            "The entire array [1, 2, 1, 3, 1] has product 6 <= 6, giving length 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubarrayWithProductAtMostK",
        "params": [("nums", "int[]"), ("k", "long")],
        "ret": "int",
        "py": """        if k == 0:
            return 0
        prod = 1
        left = 0
        best = 0
        for right, val in enumerate(nums):
            if val > k:
                prod = 1
                left = right + 1
                continue
            while prod > k // val:
                prod //= nums[left]
                left += 1
            prod *= val
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        if (k == 0) {
            return 0;
        }
        long prod = 1;
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            if (val > k) {
                prod = 1;
                left = right + 1;
                continue;
            }
            while (prod > k / val) {
                prod /= nums[left++];
            }
            prod *= val;
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [10, 5, 2, 6], "k": 100},
            {"nums": [2, 3, 4], "k": 1},
            {"nums": [1, 2, 1, 3, 1], "k": 6},
        ],
        "hidden": [
            {"nums": [1], "k": 0},
            {"nums": [1, 1, 1, 1, 1], "k": 1},
            {"nums": [10000, 10000, 10000, 10000], "k": 1000000000000},
            {"nums": [10000, 10000, 10000, 10000], "k": 999999999999},
            {"nums": [5, 1, 1, 1, 10, 2, 2, 2], "k": 8},
            {"nums": [2, 3, 2, 3, 2], "k": 4},
            {"nums": [100, 1, 1, 1, 100], "k": 99},
            {"nums": _rand_ints(5801, 1500, 1, 20), "k": 1000000000},
            {"nums": _rand_ints(5802, 2500, 1, 10000), "k": 1000000000000},
        ],
    },
    # ==================================================================
    # 59-72: At Most K Elements
    # ==================================================================
    {
        "slug": "59-longest-subarray-with-at-most-two-distinct-values",
        "title": "Longest Subarray With At Most Two Distinct Values",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Microsoft", "Meta"],
        "desc": (
            "Given an integer array `nums` (which may contain negative, zero, and positive integers), return the length "
            "of the **longest** contiguous subarray that contains **at most two** distinct integer values."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
        ],
        "hints": [
            "Maintain a sliding window `[left..right]` and a hash map counting occurrences of each value currently inside the window.",
            "Whenever the map has more than 2 distinct keys, decrement the count of `nums[left]`, remove the key if its count hits `0`, and increment `left`.",
        ],
        "explanations": [
            "The subarray [1, 2, 1, 2] contains only the 2 distinct values {1, 2} and has length 4.",
            "Both [-5, 0, -5] and [10, 10, 0] contain at most 2 distinct values and have length 3.",
            "All elements equal 7, so the entire array of length 4 has only 1 distinct value.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubarrayAtMostTwoDistinct",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        freq = {}
        left = 0
        best = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) > 2:
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() > 2) {
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [1, 2, 1, 2, 3]},
            {"nums": [-5, 0, -5, 10, 10, 0]},
            {"nums": [7, 7, 7, 7]},
        ],
        "hidden": [
            {"nums": [0]},
            {"nums": [-1000000000, 1000000000]},
            {"nums": [1, 2, 3, 4, 5, 6]},
            {"nums": [3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]},
            {"nums": [-1, -2, -1, -2, -1, 0, 0, 0, 0]},
            {"nums": [10, 20, 20, 30, 20, 30, 30, 10]},
            {"nums": [5, 6, 5, 7, 5, 8, 5, 9]},
            {"nums": _rand_ints(5901, 1500, -3, 3)},
            {"nums": _rand_ints(5902, 2500, 1, 5)},
        ],
    },
    {
        "slug": "60-length-of-longest-subarray-with-at-most-k-frequency",
        "title": "Length of Longest Subarray With At Most K Frequency",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`.\n\n"
            "The **frequency** of an element `x` is the number of times it occurs in an array. An array is called **good** "
            "if the frequency of every element in the array is **less than or equal** to `k`.\n\n"
            "Return the length of the **longest good** contiguous subarray of `nums`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "1 <= k <= nums.length",
        ],
        "hints": [
            "When extending the window with `nums[right]`, only the frequency of `nums[right]` increases and could possibly exceed `k`.",
            "Advance `left` and decrement `freq[nums[left]]` until `freq[nums[right]] <= k`, then update the maximum window length.",
        ],
        "explanations": [
            "The subarray [1, 2, 3, 1, 2, 3] has each value appearing twice (<= 2), giving maximum length 6.",
            "With k = 1 all elements in the subarray must be unique, so [1, 2] of length 2 is optimal.",
            "All elements equal 5, so at most k = 4 consecutive elements can be taken.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "maxSubarrayLength",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        freq = defaultdict(int)
        left = 0
        best = 0
        for right, val in enumerate(nums):
            freq[val] += 1
            while freq[val] > k:
                freq[nums[left]] -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            int val = nums[right];
            freq.put(val, freq.getOrDefault(val, 0) + 1);
            while (freq.get(val) > k) {
                int lv = nums[left++];
                freq.put(lv, freq.get(lv) - 1);
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [1, 2, 3, 1, 2, 3, 1, 2], "k": 2},
            {"nums": [1, 2, 1, 2, 1, 2, 1, 2], "k": 1},
            {"nums": [5, 5, 5, 5, 5, 5, 5], "k": 4},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 1},
            {"nums": [1, 1, 2, 2, 3, 3], "k": 2},
            {"nums": [1000000000, 1000000000, 1, 1000000000], "k": 2},
            {"nums": [1, 4, 4, 3, 4, 2, 1, 4], "k": 2},
            {"nums": [2, 2, 3, 3, 2, 2, 3, 3], "k": 3},
            {"nums": [9, 8, 7, 9, 8, 7, 9], "k": 1},
            {"nums": _rand_ints(6001, 1500, 1, 20), "k": 5},
            {"nums": _rand_ints(6002, 2500, 1, 50), "k": 10},
        ],
    },
    {
        "slug": "61-binary-subarrays-with-sum",
        "title": "Binary Subarrays With Sum",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Meta", "Amazon", "Bloomberg"],
        "desc": (
            "Given a binary array `nums` and an integer `goal`, return the number of non-empty contiguous subarrays "
            "whose sum equals `goal`."
        ),
        "cons": [
            "1 <= nums.length <= 3 * 10^4",
            "`nums[i]` is either `0` or `1`.",
            "0 <= goal <= nums.length",
        ],
        "hints": [
            "Use the identity: `count(sum == goal) = count(sum <= goal) - count(sum <= goal - 1)`.",
            "Because all elements are non-negative (`0` or `1`), `count(sum <= target)` can be computed in `O(n)` time and `O(1)` space using a standard sliding window.",
        ],
        "explanations": [
            "The 4 subarrays summing to 2 are nums[0..2], nums[0..3], nums[1..4], and nums[2..4].",
            "Every non-empty subarray of five zeros sums to 0, giving 5 * 6 / 2 = 15 subarrays.",
            "The total sum of the array is 3, so no subarray can sum to 4.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "numSubarraysWithSum",
        "params": [("nums", "int[]"), ("goal", "int")],
        "ret": "int",
        "py": """        def at_most(target: int) -> int:
            if target < 0:
                return 0
            left = 0
            cur = 0
            total = 0
            for right, val in enumerate(nums):
                cur += val
                while cur > target:
                    cur -= nums[left]
                    left += 1
                total += right - left + 1
            return total

        return at_most(goal) - at_most(goal - 1)""",
        "java": """        return atMost(nums, goal) - atMost(nums, goal - 1);""",
        "java_helpers": """
    private int atMost(int[] nums, int target) {
        if (target < 0) {
            return 0;
        }
        int left = 0;
        int cur = 0;
        int total = 0;
        for (int right = 0; right < nums.length; right++) {
            cur += nums[right];
            while (cur > target) {
                cur -= nums[left++];
            }
            total += right - left + 1;
        }
        return total;
    }""",
        "visible": [
            {"nums": [1, 0, 1, 0, 1], "goal": 2},
            {"nums": [0, 0, 0, 0, 0], "goal": 0},
            {"nums": [1, 1, 1], "goal": 4},
        ],
        "hidden": [
            {"nums": [0], "goal": 0},
            {"nums": [0], "goal": 1},
            {"nums": [1], "goal": 1},
            {"nums": [1], "goal": 0},
            {"nums": [0, 1, 0, 0, 1, 0], "goal": 1},
            {"nums": [1, 0, 0, 0, 1, 0, 1, 0, 0], "goal": 0},
            {"nums": [1, 1, 1, 1, 1], "goal": 3},
            {"nums": _rand_bin_arr(6101, 1500, 0.3), "goal": 15},
            {"nums": _rand_bin_arr(6102, 2500, 0.5), "goal": 50},
        ],
    },
    {
        "slug": "62-count-subarrays-containing-all-k-values",
        "title": "Count Subarrays Containing Values 1 Through K",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Google", "Uber"],
        "desc": (
            "You are given an integer array `nums` and a positive integer `k`.\n\n"
            "Return the number of contiguous subarrays of `nums` that contain **every** integer from `1` to `k` inclusive "
            "at least once. Subarrays may also contain values outside `[1, k]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^5 <= nums[i] <= 10^5",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "Ignore any array values outside `[1, k]` when tracking coverage, and return `0` immediately if `k > nums.length`.",
            "Maintain a frequency array for values `1..k` and a `covered` counter; whenever `covered == k`, every extension ending at `right..n-1` is valid, so add `n - right` and shrink `left`.",
        ],
        "explanations": [
            "The 3 subarrays containing {1, 2, 3} are [1, 2, 3], [1, 2, 3, 1], and [2, 3, 1].",
            "The 7 subarrays containing both 1 and 2 are [4,1,2], [4,1,2,5], [4,1,2,5,1], [1,2], [1,2,5], [1,2,5,1], and [2,5,1].",
            "Value 3 never appears in the array, so 0 subarrays contain every integer from 1 to 3.",
        ],
        "time": "O(n)",
        "space": "O(min(n, k))",
        "method": "countSubarraysContainingAllK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        if k > n:
            return 0
        freq = [0] * (k + 1)
        covered = 0
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            if 1 <= val <= k:
                if freq[val] == 0:
                    covered += 1
                freq[val] += 1
            while covered == k:
                ans += n - right
                lv = nums[left]
                if 1 <= lv <= k:
                    freq[lv] -= 1
                    if freq[lv] == 0:
                        covered -= 1
                left += 1
        return ans""",
        "java": """        int n = nums.length;
        if (k > n) {
            return 0L;
        }
        int[] freq = new int[k + 1];
        int covered = 0;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int val = nums[right];
            if (val >= 1 && val <= k) {
                if (freq[val] == 0) {
                    covered++;
                }
                freq[val]++;
            }
            while (covered == k) {
                ans += n - right;
                int lv = nums[left++];
                if (lv >= 1 && lv <= k) {
                    freq[lv]--;
                    if (freq[lv] == 0) {
                        covered--;
                    }
                }
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 3, 1], "k": 3},
            {"nums": [4, 1, 2, 5, 1], "k": 2},
            {"nums": [1, 2, 2, 1], "k": 3},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [0], "k": 1},
            {"nums": [1, 2, 3], "k": 100000},
            {"nums": [-1, 0, 1, 2, 3, 4, 2, 1], "k": 3},
            {"nums": [1, 1, 1, 1], "k": 1},
            {"nums": [3, 2, 1, 3, 2, 1], "k": 3},
            {"nums": [5, 1, 6, 2, 7, 3, 8, 4, 9], "k": 4},
            {"nums": _rand_ints(6201, 1500, 0, 15), "k": 10},
            {"nums": _rand_ints(6202, 2500, -5, 25), "k": 15},
        ],
    },
    {
        "slug": "63-count-subarrays-with-at-most-k-distinct",
        "title": "Count Subarrays With At Most K Distinct Integers",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta", "Microsoft"],
        "desc": (
            "Given an integer array `nums` and a non-negative integer `k`, return the total number of non-empty "
            "contiguous subarrays that contain **at most** `k` distinct integers."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "If `k == 0`, no non-empty subarray can have at most 0 distinct elements, so return `0`.",
            "Maintain a sliding window `[left..right]` with a frequency map; shrink `left` while the map has more than `k` keys, then add `right - left + 1` (all valid subarrays ending at `right`).",
        ],
        "explanations": [
            "Out of 15 total subarrays, only 3 contain all three distinct values {1, 2, 3}, leaving 12 valid subarrays.",
            "With k = 1 and all elements distinct, only the 3 single-element subarrays qualify.",
            "No non-empty subarray can contain 0 distinct integers, so return 0.",
        ],
        "time": "O(n)",
        "space": "O(min(n, k))",
        "method": "countSubarraysAtMostKDistinct",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        if k == 0:
            return 0
        freq = {}
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) > k:
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        if (k == 0) {
            return 0L;
        }
        Map<Integer, Integer> freq = new HashMap<>();
        int left = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            freq.put(nums[right], freq.getOrDefault(nums[right], 0) + 1);
            while (freq.size() > k) {
                int lv = nums[left++];
                int c = freq.get(lv) - 1;
                if (c == 0) {
                    freq.remove(lv);
                } else {
                    freq.put(lv, c);
                }
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 1, 2, 3], "k": 2},
            {"nums": [1, 2, 3], "k": 1},
            {"nums": [4, 4, 4], "k": 0},
        ],
        "hidden": [
            {"nums": [7], "k": 1},
            {"nums": [5, 5, 5, 5], "k": 1},
            {"nums": [-1000000000, 0, 1000000000, 0, -1000000000], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [1, 2, 1, 3, 4, 2, 1], "k": 3},
            {"nums": [9, 9, 8, 8, 7, 7], "k": 2},
            {"nums": [1, 2, 3, 2, 1, 2, 3], "k": 2},
            {"nums": _rand_ints(6301, 1500, -10, 10), "k": 5},
            {"nums": _rand_ints(6302, 2500, 1, 100), "k": 12},
        ],
    },
    {
        "slug": "64-count-subarrays-with-at-most-k-odds",
        "title": "Count Subarrays With At Most K Odd Numbers",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Microsoft", "Adobe"],
        "desc": (
            "Given an integer array `nums` and a non-negative integer `k`, return the number of non-empty contiguous "
            "subarrays containing **at most** `k` odd integers.\n\n"
            "Note that negative integers like `-3` and `-1` are also odd."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "Use bitwise `(val & 1) != 0` to test oddness consistently for both positive and negative integers.",
            "Slide a window `[left..right]` tracking the count of odd numbers; while `odds > k`, advance `left`, then add `right - left + 1` to the 64-bit total.",
        ],
        "explanations": [
            "Out of 10 total subarrays, only [1, 2, 3] and [1, 2, 3, 4] contain two odd numbers, leaving 8 valid subarrays.",
            "All elements are even, so every one of the 6 non-empty subarrays contains 0 odd numbers.",
            "Every element is odd, so no non-empty subarray has at most 0 odd numbers.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubarraysAtMostKOdds",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        left = 0
        odds = 0
        ans = 0
        for right, val in enumerate(nums):
            odds += val & 1
            while odds > k:
                odds -= nums[left] & 1
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        int left = 0;
        int odds = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            odds += (nums[right] & 1);
            while (odds > k) {
                odds -= (nums[left++] & 1);
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 3, 4], "k": 1},
            {"nums": [2, 4, 6], "k": 0},
            {"nums": [1, 3, 5], "k": 0},
        ],
        "hidden": [
            {"nums": [-3], "k": 0},
            {"nums": [-3], "k": 1},
            {"nums": [0, -2, 4, -6], "k": 0},
            {"nums": [-1, 0, -3, 2, -5], "k": 2},
            {"nums": [1, 1, 1, 1, 1], "k": 5},
            {"nums": [2, 2, 1, 2, 2, 1, 2, 2], "k": 1},
            {"nums": [-999999999, 1000000000, 999999999], "k": 1},
            {"nums": _rand_ints(6401, 1500, -1000, 1000), "k": 25},
            {"nums": _rand_ints(6402, 2500, -1000000, 1000000), "k": 200},
        ],
    },
    {
        "slug": "65-longest-subarray-with-at-most-k-negatives",
        "title": "Longest Subarray With At Most K Negatives",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Microsoft", "Amazon", "Salesforce"],
        "desc": (
            "Given an integer array `nums` and a non-negative integer `k`, return the length of the **longest** contiguous "
            "subarray containing **at most** `k` strictly negative integers (`nums[i] < 0`).\n\n"
            "Note that `0` is not negative."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "Track the number of strictly negative values (`nums[i] < 0`) inside a sliding window `[left..right]`.",
            "Whenever the count of negatives exceeds `k`, increment `left` (decrementing the count whenever `nums[left] < 0`) and record the maximum window length.",
        ],
        "explanations": [
            "The subarray [3, -4, 5, 0] contains only 1 negative number (-4) and has maximum length 4.",
            "All elements are negative and k = 0, so no non-empty valid subarray exists; return 0.",
            "Since 0 is non-negative, the entire array contains only 2 negative numbers (<= 2), giving length 5.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubarrayAtMostKNegatives",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        left = 0
        negs = 0
        best = 0
        for right, val in enumerate(nums):
            if val < 0:
                negs += 1
            while negs > k:
                if nums[left] < 0:
                    negs -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        int left = 0;
        int negs = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] < 0) {
                negs++;
            }
            while (negs > k) {
                if (nums[left++] < 0) {
                    negs--;
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [1, -2, 3, -4, 5, 0, -1], "k": 1},
            {"nums": [-1, -2, -3], "k": 0},
            {"nums": [0, -1, 0, -2, 0], "k": 2},
        ],
        "hidden": [
            {"nums": [0], "k": 0},
            {"nums": [-5], "k": 0},
            {"nums": [-5], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 0},
            {"nums": [-1, -2, -3, -4, -5], "k": 3},
            {"nums": [10, 0, -1000000000, 1000000000, -1, 0, 5, 6], "k": 1},
            {"nums": [-1, 2, 3, -4, 5, 6, 7, -8, -9, 10], "k": 2},
            {"nums": _rand_ints(6501, 1500, -50, 100), "k": 15},
            {"nums": _rand_ints(6502, 2500, -100, 100), "k": 50},
        ],
    },
    {
        "slug": "66-substrings-with-exact-k-distinct-chars",
        "title": "Count Substrings With Exactly K Distinct Characters",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Google", "Meta", "Oracle"],
        "desc": (
            "Given a string `s` consisting only of lowercase English letters and an integer `k`, return the total number "
            "of contiguous substrings of `s` that contain **exactly** `k` distinct characters."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "`s` consists only of lowercase English letters.",
            "1 <= k <= 26",
        ],
        "hints": [
            "Apply the exact-to-at-most reduction: `exact(k) = at_most(k) - at_most(k - 1)`.",
            "Use a fixed 26-element frequency array in `at_most(limit)` to count substrings with at most `limit` distinct characters in `O(n)` time and `O(1)` space.",
        ],
        "explanations": [
            "The 3 substrings with exactly 2 distinct characters are \"ab\", \"ba\", and \"aba\".",
            "The 7 substrings with 1 distinct character are each of the 6 single characters plus \"aa\".",
            "\"abc\" only contains 3 distinct characters in total, so 0 substrings have 4 distinct characters.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubstringsExactKDistinct",
        "params": [("s", "String"), ("k", "int")],
        "ret": "long",
        "py": """        def at_most(limit: int) -> int:
            if limit <= 0:
                return 0
            freq = [0] * 26
            distinct = 0
            left = 0
            total = 0
            for right, ch in enumerate(s):
                idx = ord(ch) - 97
                if freq[idx] == 0:
                    distinct += 1
                freq[idx] += 1
                while distinct > limit:
                    lidx = ord(s[left]) - 97
                    freq[lidx] -= 1
                    if freq[lidx] == 0:
                        distinct -= 1
                    left += 1
                total += right - left + 1
            return total

        return at_most(k) - at_most(k - 1)""",
        "java": """        return atMost(s, k) - atMost(s, k - 1);""",
        "java_helpers": """
    private long atMost(String s, int limit) {
        if (limit <= 0) {
            return 0L;
        }
        int[] freq = new int[26];
        int distinct = 0;
        int left = 0;
        long total = 0;
        for (int right = 0; right < s.length(); right++) {
            int idx = s.charAt(right) - 'a';
            if (freq[idx] == 0) {
                distinct++;
            }
            freq[idx]++;
            while (distinct > limit) {
                int lidx = s.charAt(left++) - 'a';
                freq[lidx]--;
                if (freq[lidx] == 0) {
                    distinct--;
                }
            }
            total += right - left + 1;
        }
        return total;
    }""",
        "visible": [
            {"s": "aba", "k": 2},
            {"s": "abaaca", "k": 1},
            {"s": "abc", "k": 4},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "a", "k": 2},
            {"s": "aaaaa", "k": 1},
            {"s": "abacaba", "k": 3},
            {"s": "pqpqs", "k": 2},
            {"s": "abcdefghijklmnopqrstuvwxyz", "k": 26},
            {"s": "aabbccddeeff", "k": 3},
            {"s": _rand_str(6601, 1500, "abcdef"), "k": 3},
            {"s": _rand_str(6602, 2500, "abcdefghij"), "k": 6},
        ],
    },
    {
        "slug": "67-longest-substring-with-at-least-k-repeating-characters",
        "title": "Longest Substring with At Least K Repeating Characters",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta", "Microsoft", "Bloomberg"],
        "desc": (
            "Given a string `s` consisting of lowercase English letters and a positive integer `k`, return the length of "
            "the **longest** substring of `s` such that the frequency of every character appearing in this substring is "
            "greater than or equal to `k`.\n\n"
            "If no such substring exists, return `0`."
        ),
        "cons": [
            "1 <= s.length <= 10^4",
            "`s` consists only of lowercase English letters.",
            "1 <= k <= 10^5",
        ],
        "hints": [
            "A plain sliding window does not know when to shrink because adding more characters might eventually satisfy `>= k`.",
            "Fix the exact number of distinct characters `target_unique` in the window (from `1` to `min(26, distinct(s))`): now shrink whenever `unique > target_unique`, and record valid windows where `unique == target_unique == at_least_k`.",
        ],
        "explanations": [
            "The longest valid substring is \"aaa\" of length 3, since 'a' repeats 3 times.",
            "The substring \"ababb\" contains 2 'a's and 3 'b's, each at least 2 times, giving length 5.",
            "Every character occurs only once, so no substring has all characters repeating at least twice.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubstring",
        "params": [("s", "String"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(s)
        if k <= 1:
            return n
        max_unique = len(set(s))
        best = 0
        for target_unique in range(1, max_unique + 1):
            freq = [0] * 26
            unique = 0
            at_least_k = 0
            left = 0
            for right, ch in enumerate(s):
                idx = ord(ch) - 97
                if freq[idx] == 0:
                    unique += 1
                freq[idx] += 1
                if freq[idx] == k:
                    at_least_k += 1
                while unique > target_unique:
                    lidx = ord(s[left]) - 97
                    if freq[lidx] == k:
                        at_least_k -= 1
                    freq[lidx] -= 1
                    if freq[lidx] == 0:
                        unique -= 1
                    left += 1
                if unique == target_unique and unique == at_least_k:
                    cur = right - left + 1
                    if cur > best:
                        best = cur
        return best""",
        "java": """        int n = s.length();
        if (k <= 1) {
            return n;
        }
        boolean[] seen = new boolean[26];
        int maxUnique = 0;
        for (int i = 0; i < n; i++) {
            int idx = s.charAt(i) - 'a';
            if (!seen[idx]) {
                seen[idx] = true;
                maxUnique++;
            }
        }
        int best = 0;
        for (int targetUnique = 1; targetUnique <= maxUnique; targetUnique++) {
            int[] freq = new int[26];
            int unique = 0;
            int atLeastK = 0;
            int left = 0;
            for (int right = 0; right < n; right++) {
                int idx = s.charAt(right) - 'a';
                if (freq[idx] == 0) {
                    unique++;
                }
                freq[idx]++;
                if (freq[idx] == k) {
                    atLeastK++;
                }
                while (unique > targetUnique) {
                    int lidx = s.charAt(left++) - 'a';
                    if (freq[lidx] == k) {
                        atLeastK--;
                    }
                    freq[lidx]--;
                    if (freq[lidx] == 0) {
                        unique--;
                    }
                }
                if (unique == targetUnique && unique == atLeastK) {
                    int cur = right - left + 1;
                    if (cur > best) {
                        best = cur;
                    }
                }
            }
        }
        return best;""",
        "visible": [
            {"s": "aaabb", "k": 3},
            {"s": "ababbc", "k": 2},
            {"s": "abcdef", "k": 2},
        ],
        "hidden": [
            {"s": "a", "k": 1},
            {"s": "a", "k": 2},
            {"s": "ababacb", "k": 3},
            {"s": "weitong", "k": 2},
            {"s": "bbaaacbd", "k": 3},
            {"s": "aaabbbcccddeeefff", "k": 3},
            {"s": "cababbccddaa", "k": 2},
            {"s": _rand_str(6701, 800, "abcde"), "k": 5},
            {"s": _rand_str(6702, 2000, "abcdefgh"), "k": 10},
        ],
    },
    {
        "slug": "68-longest-subarray-with-at-most-k-even-numbers",
        "title": "Longest Subarray With At Most K Even Numbers",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Microsoft", "Atlassian"],
        "desc": (
            "Given an integer array `nums` and a non-negative integer `k`, return the length of the **longest** contiguous "
            "subarray containing **at most** `k` even integers.\n\n"
            "Note that `0` and negative even integers (such as `-2` and `-4`) are even."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "An integer `x` is even if and only if `(x & 1) == 0`, which works identically for positive, zero, and negative values.",
            "Maintain a sliding window `[left..right]` tracking the count of even elements; shrink `left` whenever `evens > k`, and update the maximum window length.",
        ],
        "explanations": [
            "The subarray [1, 3, 4, 5] contains only one even number (4) and has maximum length 4.",
            "Every number is even and k = 0, so no non-empty subarray qualifies; return 0.",
            "Both [-2, 0, 1, 3] and [0, 1, 3, -4] contain 2 even numbers and have maximum length 4.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "longestSubarrayAtMostKEvens",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        left = 0
        evens = 0
        best = 0
        for right, val in enumerate(nums):
            if (val & 1) == 0:
                evens += 1
            while evens > k:
                if (nums[left] & 1) == 0:
                    evens -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best""",
        "java": """        int left = 0;
        int evens = 0;
        int best = 0;
        for (int right = 0; right < nums.length; right++) {
            if ((nums[right] & 1) == 0) {
                evens++;
            }
            while (evens > k) {
                if ((nums[left++] & 1) == 0) {
                    evens--;
                }
            }
            int cur = right - left + 1;
            if (cur > best) {
                best = cur;
            }
        }
        return best;""",
        "visible": [
            {"nums": [2, 1, 3, 4, 5, 6, 7], "k": 1},
            {"nums": [2, 4, 6, 8], "k": 0},
            {"nums": [-2, 0, 1, 3, -4], "k": 2},
        ],
        "hidden": [
            {"nums": [1], "k": 0},
            {"nums": [0], "k": 0},
            {"nums": [0], "k": 1},
            {"nums": [1, 3, 5, 7, 9], "k": 0},
            {"nums": [-1000000000, -999999999, 1000000000, 999999999], "k": 1},
            {"nums": [2, 2, 1, 1, 1, 2, 1, 2, 2], "k": 2},
            {"nums": [0, 0, 0, 0, 0], "k": 3},
            {"nums": _rand_ints(6801, 1500, -1000, 1000), "k": 20},
            {"nums": _rand_ints(6802, 2500, -50000, 50000), "k": 60},
        ],
    },
    {
        "slug": "69-vowels-and-k-consonants-substrings",
        "title": "Count Substrings Containing Every Vowel and K Consonants",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given a string `word` consisting of lowercase English letters and a non-negative integer `k`.\n\n"
            "Return the total number of substrings of `word` that contain **every vowel** (`'a'`, `'e'`, `'i'`, `'o'`, and `'u'`) "
            "**at least** once and **exactly** `k` consonants."
        ),
        "cons": [
            "5 <= word.length <= 2 * 10^5",
            "`word` consists only of lowercase English letters.",
            "0 <= k <= word.length - 5",
        ],
        "hints": [
            "Write a helper `at_least(min_k)` that counts substrings containing all 5 vowels at least once and **at least** `min_k` consonants; the answer is `at_least(k) - at_least(k + 1)`.",
            "In `at_least(min_k)`, whenever the window `[left..right]` has all 5 vowels and `consonants >= min_k`, every extension ending at `right..n-1` is valid, adding `n - right` before shrinking `left`.",
        ],
        "explanations": [
            "The vowel 'u' never appears in \"aeioqq\", so 0 substrings contain every vowel.",
            "Only the entire string \"aeiou\" contains all five vowels and 0 consonants.",
            "The 3 valid substrings with all five vowels and 1 consonant are word[0..5], word[6..11], and word[7..12].",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countOfSubstrings",
        "params": [("word", "String"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(word)

        def vowel_id(ch: str) -> int:
            if ch == "a":
                return 0
            if ch == "e":
                return 1
            if ch == "i":
                return 2
            if ch == "o":
                return 3
            if ch == "u":
                return 4
            return -1

        def at_least(min_k: int) -> int:
            v_cnt = [0] * 5
            distinct_v = 0
            consonants = 0
            left = 0
            total = 0
            for right, ch in enumerate(word):
                vid = vowel_id(ch)
                if vid >= 0:
                    if v_cnt[vid] == 0:
                        distinct_v += 1
                    v_cnt[vid] += 1
                else:
                    consonants += 1
                while distinct_v == 5 and consonants >= min_k:
                    total += n - right
                    lvid = vowel_id(word[left])
                    if lvid >= 0:
                        v_cnt[lvid] -= 1
                        if v_cnt[lvid] == 0:
                            distinct_v -= 1
                    else:
                        consonants -= 1
                    left += 1
            return total

        return at_least(k) - at_least(k + 1)""",
        "java": """        return atLeast(word, k) - atLeast(word, k + 1);""",
        "java_helpers": """
    private int vowelId(char ch) {
        switch (ch) {
            case 'a': return 0;
            case 'e': return 1;
            case 'i': return 2;
            case 'o': return 3;
            case 'u': return 4;
            default: return -1;
        }
    }

    private long atLeast(String word, int minK) {
        int n = word.length();
        int[] vCnt = new int[5];
        int distinctV = 0;
        int consonants = 0;
        int left = 0;
        long total = 0;
        for (int right = 0; right < n; right++) {
            int vid = vowelId(word.charAt(right));
            if (vid >= 0) {
                if (vCnt[vid] == 0) {
                    distinctV++;
                }
                vCnt[vid]++;
            } else {
                consonants++;
            }
            while (distinctV == 5 && consonants >= minK) {
                total += n - right;
                int lvid = vowelId(word.charAt(left++));
                if (lvid >= 0) {
                    vCnt[lvid]--;
                    if (vCnt[lvid] == 0) {
                        distinctV--;
                    }
                } else {
                    consonants--;
                }
            }
        }
        return total;
    }""",
        "visible": [
            {"word": "aeioqq", "k": 1},
            {"word": "aeiou", "k": 0},
            {"word": "ieaouqqieaouqq", "k": 1},
        ],
        "hidden": [
            {"word": "aeiouaeiou", "k": 0},
            {"word": "iqeaouqi", "k": 2},
            {"word": "aadieuoh", "k": 1},
            {"word": "bcdfghjklm", "k": 2},
            {"word": "baeioxu", "k": 2},
            {"word": "aaaeeeiioouuu", "k": 0},
            {"word": "xaeiouxaeioux", "k": 1},
            {"word": _rand_vowel_word(6901, 1500, 0.8), "k": 3},
            {"word": _rand_vowel_word(6902, 2500, 0.75), "k": 5},
        ],
    },
    {
        "slug": "70-count-the-number-of-good-subarrays",
        "title": "Count the Number of Good Subarrays",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "Given an integer array `nums` and a positive integer `k`, return the number of **good** contiguous subarrays of `nums`.\n\n"
            "A subarray `arr` is **good** if there are **at least** `k` pairs of indices `(i, j)` such that `i < j` and `arr[i] == arr[j]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "1 <= k <= 10^9",
        ],
        "hints": [
            "When adding a value `x` whose current frequency in the window is `c`, it forms `c` new equal pairs with existing copies of `x`; when removing `x`, decrement its frequency to `c'` and subtract `c'` pairs.",
            "Whenever `pairs >= k`, every extension ending at `right..n-1` is also good, so add `n - right` to the answer and shrink `left`.",
        ],
        "explanations": [
            "Only the entire array [1, 1, 1, 1, 1] has C(5, 2) = 10 equal pairs, so there is 1 good subarray.",
            "The 4 good subarrays with at least 2 equal pairs are [3,1,4,3,2,2], [3,1,4,3,2,2,4], [1,4,3,2,2,4], and [4,3,2,2,4].",
            "All elements are distinct, so 0 equal pairs exist in any subarray.",
        ],
        "time": "O(n)",
        "space": "O(n)",
        "method": "countGood",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        n = len(nums)
        freq = defaultdict(int)
        pairs = 0
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            pairs += freq[val]
            freq[val] += 1
            while pairs >= k:
                ans += n - right
                lv = nums[left]
                freq[lv] -= 1
                pairs -= freq[lv]
                left += 1
        return ans""",
        "java": """        int n = nums.length;
        Map<Integer, Integer> freq = new HashMap<>();
        long pairs = 0;
        int left = 0;
        long ans = 0;
        for (int right = 0; right < n; right++) {
            int val = nums[right];
            int c = freq.getOrDefault(val, 0);
            pairs += c;
            freq.put(val, c + 1);
            while (pairs >= k) {
                ans += n - right;
                int lv = nums[left++];
                int nc = freq.get(lv) - 1;
                freq.put(lv, nc);
                pairs -= nc;
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 1, 1, 1, 1], "k": 10},
            {"nums": [3, 1, 4, 3, 2, 2, 4], "k": 2},
            {"nums": [1, 2, 3, 4], "k": 1},
        ],
        "hidden": [
            {"nums": [5], "k": 1},
            {"nums": [5, 5], "k": 1},
            {"nums": [5, 5], "k": 2},
            {"nums": [2, 1, 3, 1, 2, 2, 3, 3, 2, 2, 1, 1, 1, 3, 1], "k": 11},
            {"nums": [1000000000, 1000000000, 1000000000, 1000000000], "k": 3},
            {"nums": [1, 2, 1, 2, 1, 2], "k": 4},
            {"nums": [7, 7, 7, 7, 7, 7], "k": 1000000000},
            {"nums": _rand_ints(7001, 1500, 1, 20), "k": 100},
            {"nums": _rand_ints(7002, 2500, 1, 50), "k": 500},
        ],
    },
    {
        "slug": "71-count-subarrays-with-at-most-k-elements-exceeding-x",
        "title": "Count Subarrays With At Most K Elements Exceeding Threshold",
        "difficulty": "Easy",
        "subtopic": "At Most K Elements",
        "companies": ["Amazon", "Microsoft", "Goldman Sachs"],
        "desc": (
            "Given an integer array `nums`, an integer `threshold`, and a non-negative integer `k`, return the total number "
            "of non-empty contiguous subarrays that contain **at most** `k` elements strictly greater than `threshold` "
            "(`nums[i] > threshold`)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i], threshold <= 10^9",
            "0 <= k <= nums.length",
        ],
        "hints": [
            "Each element either exceeds `threshold` (`nums[i] > threshold`) or does not; elements equal to `threshold` do not count as exceeding it.",
            "Maintain a sliding window `[left..right]` counting elements strictly greater than `threshold`; shrink `left` while `exceed > k`, then add `right - left + 1` to the 64-bit answer.",
        ],
        "explanations": [
            "Only 5 (index 1) and 6 (index 3) exceed 3; out of 10 subarrays, only [2, 5, 3, 6] and [5, 3, 6] contain both, leaving 8 valid subarrays.",
            "No element is strictly greater than 3, so all 6 non-empty subarrays qualify.",
            "Every element exceeds 5, so with k = 0 no non-empty subarray qualifies.",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubarraysAtMostKExceeding",
        "params": [("nums", "int[]"), ("threshold", "int"), ("k", "int")],
        "ret": "long",
        "py": """        left = 0
        exceed = 0
        ans = 0
        for right, val in enumerate(nums):
            if val > threshold:
                exceed += 1
            while exceed > k:
                if nums[left] > threshold:
                    exceed -= 1
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        int left = 0;
        int exceed = 0;
        long ans = 0;
        for (int right = 0; right < nums.length; right++) {
            if (nums[right] > threshold) {
                exceed++;
            }
            while (exceed > k) {
                if (nums[left++] > threshold) {
                    exceed--;
                }
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [2, 5, 3, 6], "threshold": 3, "k": 1},
            {"nums": [1, 2, 3], "threshold": 3, "k": 0},
            {"nums": [10, 20, 30], "threshold": 5, "k": 0},
        ],
        "hidden": [
            {"nums": [0], "threshold": 0, "k": 0},
            {"nums": [1], "threshold": 0, "k": 0},
            {"nums": [1], "threshold": 0, "k": 1},
            {"nums": [-5, -3, -1, -4, -2], "threshold": -3, "k": 1},
            {"nums": [1000000000, -1000000000, 1000000000], "threshold": 999999999, "k": 1},
            {"nums": [4, 4, 4, 4, 4], "threshold": 4, "k": 0},
            {"nums": [1, 9, 2, 8, 3, 7, 4], "threshold": 5, "k": 2},
            {"nums": _rand_ints(7101, 1500, -500, 500), "threshold": 100, "k": 20},
            {"nums": _rand_ints(7102, 2500, -100000, 100000), "threshold": 0, "k": 100},
        ],
    },
    {
        "slug": "72-subarray-sum-in-range-non-negative",
        "title": "Count Non-Negative Subarrays With Sum in Range",
        "difficulty": "Medium",
        "subtopic": "At Most K Elements",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "You are given an array `nums` of **non-negative** integers and two integers `low` and `high` satisfying "
            "`0 <= low <= high`.\n\n"
            "Return the total number of non-empty contiguous subarrays whose sum lies in the inclusive range `[low, high]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^4",
            "0 <= low <= high <= 10^9",
        ],
        "hints": [
            "Reduce the range query to two upper-bound counts: `count(low <= sum <= high) = at_most(high) - at_most(low - 1)`.",
            "Because all elements are non-negative, `at_most(limit)` can be computed in `O(n)` time with a sliding window (returning `0` when `limit < 0`).",
        ],
        "explanations": [
            "The 3 subarrays with sum in [3, 5] are [1, 2] (sum 3), [3] (sum 3), and [2, 3] (sum 5).",
            "Every non-empty subarray of [0, 0, 0] has sum 0, which lies in [0, 0], giving 6 subarrays.",
            "The 4 valid subarrays with sum in [4, 6] are [2, 1, 3] (6), [1, 3] (4), [1, 3, 2] (6), and [3, 2] (5).",
        ],
        "time": "O(n)",
        "space": "O(1)",
        "method": "countSubarraysSumInRange",
        "params": [("nums", "int[]"), ("low", "int"), ("high", "int")],
        "ret": "long",
        "py": """        def at_most(limit: int) -> int:
            if limit < 0:
                return 0
            left = 0
            window_sum = 0
            total = 0
            for right, val in enumerate(nums):
                window_sum += val
                while window_sum > limit:
                    window_sum -= nums[left]
                    left += 1
                total += right - left + 1
            return total

        return at_most(high) - at_most(low - 1)""",
        "java": """        return atMost(nums, high) - atMost(nums, (long) low - 1);""",
        "java_helpers": """
    private long atMost(int[] nums, long limit) {
        if (limit < 0) {
            return 0L;
        }
        int left = 0;
        long windowSum = 0;
        long total = 0;
        for (int right = 0; right < nums.length; right++) {
            windowSum += nums[right];
            while (windowSum > limit) {
                windowSum -= nums[left++];
            }
            total += right - left + 1;
        }
        return total;
    }""",
        "visible": [
            {"nums": [1, 2, 3], "low": 3, "high": 5},
            {"nums": [0, 0, 0], "low": 0, "high": 0},
            {"nums": [2, 1, 3, 2], "low": 4, "high": 6},
        ],
        "hidden": [
            {"nums": [5], "low": 5, "high": 5},
            {"nums": [5], "low": 0, "high": 4},
            {"nums": [0, 1, 0, 2, 0], "low": 1, "high": 2},
            {"nums": [0, 5, 0, 0, 5, 0], "low": 0, "high": 0},
            {"nums": [10000, 10000, 10000, 10000], "low": 20000, "high": 30000},
            {"nums": [1, 0, 1, 0, 1], "low": 2, "high": 2},
            {"nums": [3, 1, 4, 1, 5, 9, 2, 6], "low": 5, "high": 12},
            {"nums": _rand_ints(7201, 1500, 0, 50), "low": 100, "high": 400},
            {"nums": _rand_ints(7202, 2500, 0, 1000), "low": 5000, "high": 25000},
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

    print(f"Generated {len(TASKS)} sliding-window problems (44-72) cleanly.")


if __name__ == "__main__":
    main()
