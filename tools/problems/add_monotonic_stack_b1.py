#!/usr/bin/env python3
"""Generate monotonic-stack problems 12-41 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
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
    "Google", "Amazon", "Microsoft", "Meta", "Apple", "Netflix", "Uber",
    "Goldman Sachs", "Adobe", "Atlassian", "Salesforce", "Oracle",
    "Bloomberg", "LinkedIn",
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


TASKS = [
    {
        "slug": "12-next-greater-element-i",
        "title": "Next Greater Element I",
        "difficulty": "Easy",
        "subtopic": "Next Greater Element",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "The next greater element of an element `x` in an array is the first greater element to its right in the same array.\n\n"
            "You are given two distinct 0-indexed integer arrays `nums1` and `nums2`, where `nums1` is a subset of `nums2`.\n\n"
            "For each `0 <= i < nums1.length`, find the index `j` such that `nums1[i] == nums2[j]` and determine the next greater element of `nums2[j]` in `nums2`. If there is no next greater element, then the answer for this query is `-1`.\n\n"
            "Return an array `ans` of length `nums1.length` such that `ans[i]` is the next greater element as described above."
        ),
        "cons": [
            "1 <= nums1.length <= nums2.length <= 1000",
            "0 <= nums1[i], nums2[i] <= 10^4",
            "All integers in nums1 and nums2 are unique.",
            "All elements in nums1 appear in nums2."
        ],
        "hints": [
            "Precompute the next greater element for every number in nums2 using a monotonic decreasing stack.",
            "Store results in a hash map for O(1) query time per element in nums1."
        ],
        "explanations": [
            "For 4 in nums2 = [1,3,4,2], there is no greater element to its right, so -1. For 1, next is 3. For 2, none so -1.",
            "For 2, next greater in nums2 = [1,2,3,4] is 3. For 4, there is none so -1."
        ],
        "time": "O(n + m)",
        "space": "O(m)",
        "kind": "function",
        "method": "nextGreaterElement",
        "params": [("nums1", "int[]"), ("nums2", "int[]")],
        "ret": "int[]",
        "py": """        nxt = {}
        st = []
        for x in nums2:
            while st and st[-1] < x:
                nxt[st.pop()] = x
            st.append(x)
        return [nxt.get(x, -1) for x in nums1]""",
        "java": """        Map<Integer, Integer> map = new HashMap<>();
        Deque<Integer> st = new ArrayDeque<>();
        for (int x : nums2) {
            while (!st.isEmpty() && st.peek() < x) {
                map.put(st.pop(), x);
            }
            st.push(x);
        }
        int[] res = new int[nums1.length];
        for (int i = 0; i < nums1.length; i++) {
            res[i] = map.getOrDefault(nums1[i], -1);
        }
        return res;""",
        "visible": [
            {"nums1": [4, 1, 2], "nums2": [1, 3, 4, 2]},
            {"nums1": [2, 4], "nums2": [1, 2, 3, 4]},
            {"nums1": [5], "nums2": [5]},
        ],
        "hidden": [
            {"nums1": [1, 3], "nums2": [3, 1, 2, 4]},
            {"nums1": [6, 2], "nums2": [1, 2, 6, 8, 3]},
            {"nums1": [10], "nums2": [10, 20]},
            {"nums1": [20], "nums2": [10, 20]},
            {"nums1": [3, 2, 1], "nums2": [3, 2, 1]},
            {"nums1": [1, 2, 3], "nums2": [1, 2, 3]},
            {"nums1": [10, 5, 2], "nums2": [2, 5, 10, 15]},
            {"nums1": [8, 1], "nums2": [9, 8, 7, 1, 2, 5]},
            {"nums1": [4, 7, 2], "nums2": [7, 4, 2, 9, 1]},
            {"nums1": list(range(1, 50, 2)), "nums2": list(range(50))},
        ]
    },
    {
        "slug": "13-next-smaller-element",
        "title": "Next Smaller Element",
        "difficulty": "Easy",
        "subtopic": "Next Greater Element",
        "companies": ["Amazon", "Microsoft", "Adobe"],
        "desc": (
            "Given an array of integers `nums`, find the next smaller element for each element in the array.\n\n"
            "The next smaller element of an element at index `i` is the first element to its right that is strictly smaller than `nums[i]`.\n"
            "If no smaller element exists to its right, return `-1` for that index.\n\n"
            "Return an integer array containing the next smaller element for every index."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Use a monotonic increasing stack storing indices.",
            "When encountering an element smaller than the stack top, it is the next smaller element for that top index."
        ],
        "explanations": [
            "For [4, 8, 5, 2, 25], 4 -> 2, 8 -> 5, 5 -> 2, 2 -> -1, 25 -> -1. Output is [2, 5, 2, -1, -1].",
            "For [13, 7, 6, 12], 13 -> 7, 7 -> 6, 6 -> -1, 12 -> -1. Output is [7, 6, -1, -1]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "nextSmallerElement",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [-1] * n
        st = []
        for i in range(n):
            while st and nums[st[-1]] > nums[i]:
                res[st.pop()] = nums[i]
            st.append(i)
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && nums[st.peek()] > nums[i]) {
                res[st.pop()] = nums[i];
            }
            st.push(i);
        }
        return res;""",
        "visible": [
            {"nums": [4, 8, 5, 2, 25]},
            {"nums": [13, 7, 6, 12]},
            {"nums": [5]},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [3, 3, 3, 3]},
            {"nums": [-5, -2, -8, 0, -1]},
            {"nums": [10, 2, 1, 9, 8, 5]},
            {"nums": [100, 50, 100, 50, 100]},
            {"nums": [7, 8, 9, 1, 2, 3]},
            {"nums": [0, -1, 0, -1, 0]},
            {"nums": [random.Random(13).randint(-1000, 1000) for _ in range(500)]},
            {"nums": [random.Random(14).randint(-10000, 10000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "14-previous-greater-element",
        "title": "Previous Greater Element",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Google", "Meta", "Bloomberg"],
        "desc": (
            "Given an integer array `nums`, find the previous greater element for each index `i`.\n\n"
            "The previous greater element of `nums[i]` is the closest element to its left that is strictly greater than `nums[i]`.\n"
            "If no such element exists, set the answer for that index to `-1`.\n\n"
            "Return an array `ans` where `ans[i]` is the previous greater element of `nums[i]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Traverse from left to right while maintaining a monotonic decreasing stack of values.",
            "Pop elements from the stack that are less than or equal to current element."
        ],
        "explanations": [
            "For [10, 4, 2, 20, 40, 12, 30], previous greater elements are [-1, 10, 4, -1, -1, 40, 40].",
            "For [10, 20, 30], each element is larger than all elements to its left, so [-1, -1, -1]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "previousGreaterElement",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [-1] * n
        st = []
        for i in range(n):
            while st and st[-1] <= nums[i]:
                st.pop()
            if st:
                res[i] = st[-1]
            st.append(nums[i])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && st.peek() <= nums[i]) {
                st.pop();
            }
            res[i] = st.isEmpty() ? -1 : st.peek();
            st.push(nums[i]);
        }
        return res;""",
        "visible": [
            {"nums": [10, 4, 2, 20, 40, 12, 30]},
            {"nums": [10, 20, 30]},
            {"nums": [30, 20, 10]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [4, 4, 4, 4]},
            {"nums": [-1, -2, -3, -4]},
            {"nums": [-10, 0, 10, 5, 2]},
            {"nums": [15, 10, 18, 12, 4, 6, 2, 8]},
            {"nums": [1, 5, 2, 4, 3]},
            {"nums": [100, 90, 80, 85, 95]},
            {"nums": [2, 1, 5, 6, 2, 3]},
            {"nums": [random.Random(141).randint(-500, 500) for _ in range(300)]},
            {"nums": [random.Random(142).randint(-5000, 5000) for _ in range(800)]},
        ]
    },
    {
        "slug": "15-previous-smaller-element",
        "title": "Previous Smaller Element",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Uber", "Amazon", "Oracle"],
        "desc": (
            "Given an integer array `nums`, find the previous smaller element for each index `i`.\n\n"
            "The previous smaller element of `nums[i]` is the closest element to its left that is strictly smaller than `nums[i]`.\n"
            "If no such element exists, set the answer for that index to `-1`.\n\n"
            "Return an array `ans` where `ans[i]` is the previous smaller element of `nums[i]`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Use a monotonic increasing stack of values.",
            "Pop elements that are greater than or equal to current element."
        ],
        "explanations": [
            "For [4, 5, 2, 10, 8], previous smaller elements are [-1, 4, -1, 2, 2].",
            "For [3, 2, 1], each element is smaller than preceding ones, so [-1, -1, -1]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "previousSmallerElement",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [-1] * n
        st = []
        for i in range(n):
            while st and st[-1] >= nums[i]:
                st.pop()
            if st:
                res[i] = st[-1]
            st.append(nums[i])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && st.peek() >= nums[i]) {
                st.pop();
            }
            res[i] = st.isEmpty() ? -1 : st.peek();
            st.push(nums[i]);
        }
        return res;""",
        "visible": [
            {"nums": [4, 5, 2, 10, 8]},
            {"nums": [3, 2, 1]},
            {"nums": [1, 2, 3]},
        ],
        "hidden": [
            {"nums": [99]},
            {"nums": [7, 7, 7]},
            {"nums": [-5, -2, -1, -10]},
            {"nums": [10, 4, 5, 90, 120, 80]},
            {"nums": [2, 5, 3, 7, 8, 1]},
            {"nums": [5, 4, 6, 3, 7, 2, 8, 1]},
            {"nums": [100, 200, 300, 250, 150]},
            {"nums": [-10, -20, -5, 0, -3]},
            {"nums": [random.Random(151).randint(-1000, 1000) for _ in range(400)]},
            {"nums": [random.Random(152).randint(-10000, 10000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "16-final-prices-with-a-special-discount",
        "title": "Final Prices With a Special Discount in a Shop",
        "difficulty": "Easy",
        "subtopic": "Next Greater Element",
        "companies": ["Amazon", "Apple", "Salesforce"],
        "desc": (
            "You are given an integer array `prices` where `prices[i]` is the price of the `i`-th item in a shop.\n\n"
            "There is a special discount for items in the shop. If you buy the `i`-th item, then you will receive a discount equivalent to `prices[j]` where `j` is the minimum index such that `j > i` and `prices[j] <= prices[i]`. If no such `j` exists, you will not receive any discount at all.\n\n"
            "Return an integer array `answer` where `answer[i]` is the final price you will pay for the `i`-th item of the shop, considering the special discount."
        ),
        "cons": [
            "1 <= prices.length <= 500",
            "1 <= prices[i] <= 1000"
        ],
        "hints": [
            "This asks for the next smaller or equal element for each index.",
            "Use a monotonic increasing stack storing index values."
        ],
        "explanations": [
            "For [8,4,6,2,3], 8 gets discount 4 (pays 4), 4 gets discount 2 (pays 2), 6 gets discount 2 (pays 4), 2 gets no discount (pays 2), 3 pays 3. Total [4,2,4,2,3].",
            "For [1,2,3,4,5], no element has a smaller or equal element to its right, so prices are unchanged."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "finalPrices",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        ans = list(prices)
        st = []
        for i in range(len(prices)):
            while st and prices[st[-1]] >= prices[i]:
                idx = st.pop()
                ans[idx] -= prices[i]
            st.append(i)
        return ans""",
        "java": """        int[] ans = prices.clone();
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < prices.length; i++) {
            while (!st.isEmpty() && prices[st.peek()] >= prices[i]) {
                ans[st.pop()] -= prices[i];
            }
            st.push(i);
        }
        return ans;""",
        "visible": [
            {"prices": [8, 4, 6, 2, 3]},
            {"prices": [1, 2, 3, 4, 5]},
            {"prices": [10, 1, 1, 6]},
        ],
        "hidden": [
            {"prices": [100]},
            {"prices": [5, 5, 5, 5]},
            {"prices": [9, 8, 7, 6, 5]},
            {"prices": [2, 5, 3, 1, 4]},
            {"prices": [10, 20, 10, 5, 2]},
            {"prices": [50, 40, 30, 20, 10]},
            {"prices": [12, 15, 12, 10, 8]},
            {"prices": [1, 10, 2, 9, 3, 8]},
            {"prices": [random.Random(161).randint(1, 1000) for _ in range(250)]},
            {"prices": [random.Random(162).randint(1, 1000) for _ in range(500)]},
        ]
    },
    {
        "slug": "17-sum-of-subarray-ranges",
        "title": "Sum of Subarray Ranges",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given an integer array `nums`. The range of a subarray of `nums` is the difference between the largest and smallest element in the subarray.\n\n"
            "Return the sum of all subarray ranges of `nums`.\n\n"
            "A subarray is a contiguous non-empty sequence of elements within an array."
        ),
        "cons": [
            "1 <= nums.length <= 1000",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Sum of (max - min) over all subarrays equals (sum of subarray maximums) - (sum of subarray minimums).",
            "Calculate both using monotonic stacks in O(n) time."
        ],
        "explanations": [
            "For [1, 2, 3], subarrays are [1] (range 0), [2] (0), [3] (0), [1,2] (1), [2,3] (1), [1,2,3] (2). Sum = 4.",
            "For [1, 3, 3], ranges are 0, 0, 0, 2, 0, 2. Total is 4."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "subArrayRanges",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        n = len(nums)
        min_sum = 0
        st = []
        for i in range(n + 1):
            cur = -float('inf') if i == n else nums[i]
            while st and nums[st[-1]] > cur:
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                min_sum += nums[mid] * left * right
            st.append(i)
        max_sum = 0
        st = []
        for i in range(n + 1):
            cur = float('inf') if i == n else nums[i]
            while st and nums[st[-1]] < cur:
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                max_sum += nums[mid] * left * right
            st.append(i)
        return max_sum - min_sum""",
        "java": """        int n = nums.length;
        long minSum = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= n; i++) {
            long cur = (i == n) ? Long.MIN_VALUE : nums[i];
            while (!st.isEmpty() && (i == n || nums[st.peek()] > cur)) {
                int mid = st.pop();
                long left = mid - (st.isEmpty() ? -1 : st.peek());
                long right = i - mid;
                minSum += (long) nums[mid] * left * right;
            }
            st.push(i);
        }
        st.clear();
        long maxSum = 0;
        for (int i = 0; i <= n; i++) {
            long cur = (i == n) ? Long.MAX_VALUE : nums[i];
            while (!st.isEmpty() && (i == n || nums[st.peek()] < cur)) {
                int mid = st.pop();
                long left = mid - (st.isEmpty() ? -1 : st.peek());
                long right = i - mid;
                maxSum += (long) nums[mid] * left * right;
            }
            st.push(i);
        }
        return maxSum - minSum;""",
        "visible": [
            {"nums": [1, 2, 3]},
            {"nums": [1, 3, 3]},
            {"nums": [4, -2, -3, 4, 1]},
        ],
        "hidden": [
            {"nums": [10]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [-1, -2, -3]},
            {"nums": [10, 5, 8]},
            {"nums": [100, -100]},
            {"nums": [3, 1, 2, 4]},
            {"nums": [1, 4, 2, 5, 3]},
            {"nums": [7, 6, 5, 4, 3, 2, 1]},
            {"nums": [random.Random(171).randint(-100, 100) for _ in range(200)]},
            {"nums": [random.Random(172).randint(-1000, 1000) for _ in range(500)]},
        ]
    },
    {
        "slug": "18-sum-of-subarray-maximums",
        "title": "Sum of Subarray Maximums",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "Given an array of integers `nums`, find the sum of `max(b)`, where `b` ranges over every (contiguous) subarray of `nums`.\n\n"
            "Since the answer may be large, return the answer modulo `10^9 + 7`."
        ),
        "cons": [
            "1 <= nums.length <= 3 * 10^4",
            "1 <= nums[i] <= 3 * 10^4"
        ],
        "hints": [
            "Each element nums[i] acts as the maximum in subarrays spanning from its previous greater element to its next greater element.",
            "Use a monotonic stack to determine these boundaries in linear time."
        ],
        "explanations": [
            "For [3, 1, 2, 4], subarrays: [3]->3, [1]->1, [2]->2, [4]->4, [3,1]->3, [1,2]->2, [2,4]->4, [3,1,2]->3, [1,2,4]->4, [3,1,2,4]->4. Sum = 30.",
            "For [11, 81, 94, 43, 3], total sum of maximums is 444."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "sumSubarrayMaxs",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        n = len(nums)
        MOD = 1_000_000_007
        total = 0
        st = []
        for i in range(n + 1):
            cur = float('inf') if i == n else nums[i]
            while st and nums[st[-1]] < cur:
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                total = (total + nums[mid] * left * right) % MOD
            st.append(i)
        return total""",
        "java": """        int n = nums.length;
        long mod = 1_000_000_007L;
        long total = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i <= n; i++) {
            long cur = (i == n) ? Long.MAX_VALUE : nums[i];
            while (!st.isEmpty() && (i == n || nums[st.peek()] < cur)) {
                int mid = st.pop();
                long left = mid - (st.isEmpty() ? -1 : st.peek());
                long right = i - mid;
                total = (total + (long) nums[mid] * left % mod * right % mod) % mod;
            }
            st.push(i);
        }
        return total;""",
        "visible": [
            {"nums": [3, 1, 2, 4]},
            {"nums": [11, 81, 94, 43, 3]},
            {"nums": [5]},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [10, 20, 10, 20]},
            {"nums": [100, 50, 200, 25]},
            {"nums": [4, 2, 1, 3, 5]},
            {"nums": [9, 3, 1, 2, 4, 8]},
            {"nums": [1, 1000, 1, 1000]},
            {"nums": [random.Random(181).randint(1, 1000) for _ in range(300)]},
            {"nums": [random.Random(182).randint(1, 10000) for _ in range(800)]},
        ]
    },
    {
        "slug": "19-maximum-width-ramp",
        "title": "Maximum Width Ramp",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Google", "Bloomberg", "Amazon"],
        "desc": (
            "A ramp in an integer array `nums` is a pair `(i, j)` for which `i < j` and `nums[i] <= nums[j]`. The width of such a ramp is `j - i`.\n\n"
            "Given an integer array `nums`, return the maximum width of a ramp in `nums`. If there is no ramp in `nums`, return `0`."
        ),
        "cons": [
            "2 <= nums.length <= 5 * 10^4",
            "0 <= nums[i] <= 5 * 10^4"
        ],
        "hints": [
            "Build a strictly decreasing stack of candidate starting indices from left to right.",
            "Scan from right to left with j, popping indices from the stack while nums[stack[-1]] <= nums[j]."
        ],
        "explanations": [
            "For [6,0,8,2,1,5], maximum width ramp is achieved at (i, j) = (1, 5): nums[1] = 0 and nums[5] = 5, width = 4.",
            "For [9,8,1,0,1,9,4,0,4,1], maximum width ramp is achieved at (i, j) = (2, 9): nums[2] = 1 and nums[9] = 1, width = 7."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "maxWidthRamp",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        st = []
        for i, x in enumerate(nums):
            if not st or nums[st[-1]] > x:
                st.append(i)
        ans = 0
        for j in range(len(nums) - 1, -1, -1):
            while st and nums[st[-1]] <= nums[j]:
                ans = max(ans, j - st.pop())
        return ans""",
        "java": """        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < nums.length; i++) {
            if (st.isEmpty() || nums[st.peek()] > nums[i]) {
                st.push(i);
            }
        }
        int ans = 0;
        for (int j = nums.length - 1; j >= 0; j--) {
            while (!st.isEmpty() && nums[st.peek()] <= nums[j]) {
                ans = Math.max(ans, j - st.pop());
            }
        }
        return ans;""",
        "visible": [
            {"nums": [6, 0, 8, 2, 1, 5]},
            {"nums": [9, 8, 1, 0, 1, 9, 4, 0, 4, 1]},
            {"nums": [5, 4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [5, 5, 5, 5, 5]},
            {"nums": [10, 1]},
            {"nums": [1, 10]},
            {"nums": [3, 8, 2, 0, 5]},
            {"nums": [6, 1, 2, 3, 4, 5]},
            {"nums": [10, 9, 8, 7, 6, 11]},
            {"nums": [0, 10, 0, 10, 0, 10]},
            {"nums": [random.Random(191).randint(0, 1000) for _ in range(400)]},
            {"nums": [random.Random(192).randint(0, 5000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "20-car-fleet",
        "title": "Car Fleet",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Google", "Amazon", "Uber"],
        "desc": (
            "There are `n` cars at given miles away from the starting mile `0`, traveling to reach the destination mile `target`.\n\n"
            "You are given two integer arrays `position` and `speed`, both of length `n`, where `position[i]` is the position of the `i`-th car and `speed[i]` is the speed of the `i`-th car (in miles per hour).\n\n"
            "A car can never pass another car ahead of it, but it can catch up to it and drive bumper to bumper at the same speed. The faster car will slow down to match the slower car's speed. The distance between these two cars is ignored (i.e., they are assumed to have the same position).\n\n"
            "A car fleet is some non-empty set of cars driving at the same position and same speed. Note that a single car is also a car fleet.\n\n"
            "If a car catches up to a car fleet right at the destination point, it will still be considered as one car fleet.\n\n"
            "Return the number of car fleets that will arrive at the destination."
        ),
        "cons": [
            "n == position.length == speed.length",
            "1 <= n <= 10^5",
            "0 < target <= 10^6",
            "0 <= position[i] < target",
            "All the values of position are unique.",
            "0 < speed[i] <= 10^6"
        ],
        "hints": [
            "Sort the cars by position in descending order (closest to target first).",
            "Calculate arrival time (target - position) / speed. If a car takes less or equal time than the fleet in front, it joins that fleet."
        ],
        "explanations": [
            "For target = 12, position = [10,8,0,5,3], speed = [2,4,1,1,3], cars form 3 fleets: [10], [8, 5, 3], and [0].",
            "For target = 10, position = [3], speed = [3], only 1 car so 1 fleet."
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "kind": "function",
        "method": "carFleet",
        "params": [("target", "int"), ("position", "int[]"), ("speed", "int[]")],
        "ret": "int",
        "py": """        cars = sorted(zip(position, speed), reverse=True)
        times = [(target - p) / s for p, s in cars]
        st = []
        for t in times:
            if not st or t > st[-1]:
                st.append(t)
        return len(st)""",
        "java": """        int n = position.length;
        if (n == 0) return 0;
        int[][] cars = new int[n][2];
        for (int i = 0; i < n; i++) {
            cars[i][0] = position[i];
            cars[i][1] = speed[i];
        }
        Arrays.sort(cars, (a, b) -> Integer.compare(b[0], a[0]));
        int fleets = 0;
        double maxTime = 0.0;
        for (int i = 0; i < n; i++) {
            double time = (double)(target - cars[i][0]) / cars[i][1];
            if (time > maxTime) {
                maxTime = time;
                fleets++;
            }
        }
        return fleets;""",
        "visible": [
            {"target": 12, "position": [10, 8, 0, 5, 3], "speed": [2, 4, 1, 1, 3]},
            {"target": 10, "position": [3], "speed": [3]},
            {"target": 100, "position": [0, 2, 4], "speed": [4, 2, 1]},
        ],
        "hidden": [
            {"target": 10, "position": [0, 4, 2], "speed": [2, 1, 3]},
            {"target": 20, "position": [6, 2, 17], "speed": [3, 9, 2]},
            {"target": 15, "position": [1, 2, 3, 4, 5], "speed": [5, 4, 3, 2, 1]},
            {"target": 50, "position": [10, 20, 30, 40], "speed": [1, 1, 1, 1]},
            {"target": 1000, "position": [100, 200, 300], "speed": [10, 20, 30]},
            {"target": 100, "position": [10, 30, 50, 70, 90], "speed": [9, 7, 5, 3, 1]},
            {"target": 25, "position": [1, 5, 10, 15, 20], "speed": [10, 5, 4, 2, 1]},
            {"target": 1000, "position": list(range(0, 900, 50)), "speed": [random.Random(201).randint(1, 20) for _ in range(18)]},
            {"target": 5000, "position": sorted(random.Random(202).sample(range(1, 4999), 100)), "speed": [random.Random(203).randint(1, 50) for _ in range(100)]},
            {"target": 10000, "position": sorted(random.Random(204).sample(range(1, 9999), 200)), "speed": [random.Random(205).randint(1, 100) for _ in range(200)]},
        ]
    },
    {
        "slug": "21-remove-k-digits",
        "title": "Remove K Digits",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Microsoft", "Google", "Amazon"],
        "desc": (
            "Given string `num` representing a non-negative integer, and an integer `k`, return the smallest possible integer after removing `k` digits from `num`.\n\n"
            "The returned integer should not contain leading zeroes, except when the result itself is `0`."
        ),
        "cons": [
            "1 <= k <= num.length <= 10^5",
            "num consists of only digits.",
            "num does not have any leading zeros except for the zero itself."
        ],
        "hints": [
            "To make a number smaller, replace larger digits at earlier positions with smaller subsequent digits.",
            "Use a monotonic increasing stack of digits; pop whenever the current digit is smaller than the stack top and k > 0."
        ],
        "explanations": [
            "Remove digits 4, 3, 2 from '1432219' to get '1219'.",
            "Remove '1' from '10200' to get '0200' which strips leading zeros to '200'.",
            "Remove all digits from '10' with k = 2 to get '0'."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "removeKdigits",
        "params": [("num", "String"), ("k", "int")],
        "ret": "String",
        "py": """        st = []
        for digit in num:
            while k > 0 and st and st[-1] > digit:
                st.pop()
                k -= 1
            st.append(digit)
        if k > 0:
            st = st[:-k]
        res = "".join(st).lstrip("0")
        return res if res else "0" """,
        "java": """        Deque<Character> st = new ArrayDeque<>();
        for (char c : num.toCharArray()) {
            while (k > 0 && !st.isEmpty() && st.peek() > c) {
                st.pop();
                k--;
            }
            st.push(c);
        }
        while (k > 0 && !st.isEmpty()) {
            st.pop();
            k--;
        }
        StringBuilder sb = new StringBuilder();
        while (!st.isEmpty()) {
            sb.append(st.pollLast());
        }
        while (sb.length() > 1 && sb.charAt(0) == '0') {
            sb.deleteCharAt(0);
        }
        return sb.length() == 0 ? "0" : sb.toString();""",
        "visible": [
            {"num": "1432219", "k": 3},
            {"num": "10200", "k": 1},
            {"num": "10", "k": 2},
        ],
        "hidden": [
            {"num": "9", "k": 1},
            {"num": "112", "k": 1},
            {"num": "123456", "k": 3},
            {"num": "654321", "k": 3},
            {"num": "10001", "k": 1},
            {"num": "10001", "k": 4},
            {"num": "4958372615", "k": 4},
            {"num": "9999999999", "k": 5},
            {"num": "".join(str(random.Random(211).randint(1, 9)) for _ in range(200)), "k": 50},
            {"num": "".join(str(random.Random(212).randint(0, 9)) for _ in range(500)), "k": 100},
        ]
    },
    {
        "slug": "22-remove-duplicate-letters",
        "title": "Remove Duplicate Letters",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "Given a string `s`, remove duplicate letters so that every letter appears once and only once. You must make sure your result is the smallest in lexicographical order among all possible results.\n\n"
            "Return the resulting string."
        ),
        "cons": [
            "1 <= s.length <= 10^4",
            "s consists of lowercase English letters."
        ],
        "hints": [
            "Keep track of the last occurrence of each character.",
            "Use a monotonic increasing stack; if a character is smaller than stack top and the stack top appears again later, pop it."
        ],
        "explanations": [
            "For 'bcabc', the unique characters are 'a', 'b', 'c'. The lexicographically smallest ordering is 'abc'.",
            "For 'cbacdcbc', the smallest string keeping relative order is 'acdb'."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "removeDuplicateLetters",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        last = {c: i for i, c in enumerate(s)}
        st = []
        seen = set()
        for i, c in enumerate(s):
            if c in seen:
                continue
            while st and st[-1] > c and last[st[-1]] > i:
                seen.remove(st.pop())
            st.append(c)
            seen.add(c)
        return "".join(st)""",
        "java": """        int[] last = new int[26];
        for (int i = 0; i < s.length(); i++) {
            last[s.charAt(i) - 'a'] = i;
        }
        boolean[] seen = new boolean[26];
        Deque<Character> st = new ArrayDeque<>();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            if (seen[c - 'a']) continue;
            while (!st.isEmpty() && st.peek() > c && last[st.peek() - 'a'] > i) {
                seen[st.pop() - 'a'] = false;
            }
            st.push(c);
            seen[c - 'a'] = true;
        }
        StringBuilder sb = new StringBuilder();
        while (!st.isEmpty()) {
            sb.append(st.pollLast());
        }
        return sb.toString();""",
        "visible": [
            {"s": "bcabc"},
            {"s": "cbacdcbc"},
            {"s": "z"},
        ],
        "hidden": [
            {"s": "abacb"},
            {"s": "bbcaac"},
            {"s": "leetcode"},
            {"s": "thequickbrownfoxjumpsoverthelazydog"},
            {"s": "edebcba"},
            {"s": "mitlgbram"},
            {"s": "rusnnvcywzgdrwbqhhphqnkn"},
            {"s": "zyxwvutsrqponmlkjihgfedcba"},
            {"s": "".join(random.Random(221).choice("abcdefghijklm") for _ in range(400))},
            {"s": "".join(random.Random(222).choice("abcdefghijklmnopqrstuvwxyz") for _ in range(1000))},
        ]
    },
    {
        "slug": "23-trapping-rain-water-stack",
        "title": "Trapping Rain Water via Stack",
        "difficulty": "Hard",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "Given `n` non-negative integers representing an elevation map where the width of each bar is `1`, compute how much water it can trap after raining.\n\n"
            "Implement this computation using a monotonic decreasing stack."
        ),
        "cons": [
            "n == height.length",
            "1 <= n <= 2 * 10^4",
            "0 <= height[i] <= 10^5"
        ],
        "hints": [
            "A monotonic stack can calculate horizontal water slices.",
            "When current height > stack top, a bounded pit is formed between current bar and the element below the stack top."
        ],
        "explanations": [
            "Elevation map [0,1,0,2,1,0,1,3,2,1,2,1] traps 6 units of water.",
            "Elevation map [4,2,0,3,2,5] traps 9 units of water."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "trap",
        "params": [("height", "int[]")],
        "ret": "int",
        "py": """        ans = 0
        st = []
        for i, h in enumerate(height):
            while st and height[st[-1]] < h:
                bottom = st.pop()
                if not st:
                    break
                left = st[-1]
                bounded_h = min(height[left], h) - height[bottom]
                distance = i - left - 1
                ans += bounded_h * distance
            st.append(i)
        return ans""",
        "java": """        int ans = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < height.length; i++) {
            while (!st.isEmpty() && height[st.peek()] < height[i]) {
                int bottom = st.pop();
                if (st.isEmpty()) break;
                int left = st.peek();
                int boundedH = Math.min(height[left], height[i]) - height[bottom];
                int distance = i - left - 1;
                ans += boundedH * distance;
            }
            st.push(i);
        }
        return ans;""",
        "visible": [
            {"height": [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]},
            {"height": [4, 2, 0, 3, 2, 5]},
            {"height": [3]},
        ],
        "hidden": [
            {"height": [1, 2, 3, 4, 5]},
            {"height": [5, 4, 3, 2, 1]},
            {"height": [2, 0, 2]},
            {"height": [3, 0, 0, 2, 0, 4]},
            {"height": [5, 2, 1, 2, 1, 5]},
            {"height": [4, 2, 3]},
            {"height": [0, 0, 0, 0]},
            {"height": [10, 0, 10]},
            {"height": [random.Random(231).randint(0, 100) for _ in range(300)]},
            {"height": [random.Random(232).randint(0, 500) for _ in range(800)]},
        ]
    },
    {
        "slug": "24-buildings-with-an-ocean-view",
        "title": "Buildings With an Ocean View",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "There are `n` buildings in a line. You are given an integer array `heights` of size `n` that represents the heights of the buildings in the line.\n\n"
            "The ocean is to the right of the buildings. A building has an ocean view if the building can see the ocean without obstructions. Formally, a building had an ocean view if all the buildings to its right have a smaller height.\n\n"
            "Return a list of indices (0-indexed) of buildings that have an ocean view, sorted in increasing order."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9"
        ],
        "hints": [
            "Iterate from right to left, keeping track of the maximum height seen so far.",
            "Alternatively, use a monotonic decreasing stack from left to right."
        ],
        "explanations": [
            "For [4, 2, 3, 1], building 0 (4), building 2 (3), and building 3 (1) have ocean views. Output is [0, 2, 3].",
            "For [4, 3, 2, 1], all buildings have an ocean view, output is [0, 1, 2, 3].",
            "For [1, 3, 2, 4], only building 3 (4) has an ocean view, output is [3]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "findBuildings",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for i in range(len(heights) - 1, -1, -1):
            if not st or heights[i] > heights[st[-1]]:
                st.append(i)
        return st[::-1]""",
        "java": """        List<Integer> list = new ArrayList<>();
        int maxH = 0;
        for (int i = heights.length - 1; i >= 0; i--) {
            if (heights[i] > maxH) {
                list.add(i);
                maxH = heights[i];
            }
        }
        int[] res = new int[list.size()];
        for (int i = 0; i < list.size(); i++) {
            res[i] = list.get(list.size() - 1 - i);
        }
        return res;""",
        "visible": [
            {"heights": [4, 2, 3, 1]},
            {"heights": [4, 3, 2, 1]},
            {"heights": [1, 3, 2, 4]},
        ],
        "hidden": [
            {"heights": [10]},
            {"heights": [5, 5, 5, 5]},
            {"heights": [2, 2, 2, 3]},
            {"heights": [10, 2, 8, 4, 6, 1]},
            {"heights": [1, 2, 3, 4, 5]},
            {"heights": [100, 90, 80, 95]},
            {"heights": [7, 1, 5, 3, 6, 4]},
            {"heights": [3, 1, 2, 1, 4, 1]},
            {"heights": [random.Random(241).randint(1, 1000) for _ in range(400)]},
            {"heights": [random.Random(242).randint(1, 10000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "25-find-the-most-competitive-subsequence",
        "title": "Find the Most Competitive Subsequence",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Amazon", "Google", "Adobe"],
        "desc": (
            "Given an integer array `nums` and a positive integer `k`, return the most competitive subsequence of `nums` of size `k`.\n\n"
            "An array's subsequence is a resulting sequence obtained by erasing some (possibly zero) elements from the array.\n\n"
            "We define that a subsequence `a` is more competitive than a subsequence `b` (of the same length) if in the first position where `a` and `b` differ, subsequence `a` has a number less than the corresponding number in `b`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "0 <= nums[i] <= 10^9",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Maintain a monotonic increasing stack.",
            "You can pop from the stack as long as remaining elements in nums can still fill the stack to size k."
        ],
        "explanations": [
            "For [3,5,2,6] and k = 2, competitive subsequences of length 2 include [3,2], [3,6], [2,6]. The most competitive is [2,6].",
            "For [2,4,3,3,5,4,9,6] and k = 4, the most competitive is [2,3,3,4]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "mostCompetitive",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        st = []
        n = len(nums)
        for i, x in enumerate(nums):
            while st and st[-1] > x and len(st) + (n - i) > k:
                st.pop()
            if len(st) < k:
                st.append(x)
        return st""",
        "java": """        int n = nums.length;
        int[] st = new int[k];
        int top = 0;
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (top > 0 && st[top - 1] > x && top + (n - i) > k) {
                top--;
            }
            if (top < k) {
                st[top++] = x;
            }
        }
        return st;""",
        "visible": [
            {"nums": [3, 5, 2, 6], "k": 2},
            {"nums": [2, 4, 3, 3, 5, 4, 9, 6], "k": 4},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [10], "k": 1},
            {"nums": [7, 7, 7, 7], "k": 2},
            {"nums": [84, 10, 100, 20, 5], "k": 3},
            {"nums": [9, 8, 7, 6, 5, 4, 3, 2, 1], "k": 5},
            {"nums": [1, 3, 5, 2, 4, 6], "k": 4},
            {"nums": [10, 20, 30, 40, 50], "k": 5},
            {"nums": [50, 40, 30, 20, 10], "k": 1},
            {"nums": [random.Random(251).randint(1, 1000) for _ in range(400)], "k": 50},
            {"nums": [random.Random(252).randint(1, 10000) for _ in range(1000)], "k": 200},
        ]
    },
    {
        "slug": "26-asteroid-collision",
        "title": "Asteroid Collision",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Uber", "Google", "Amazon", "Meta"],
        "desc": (
            "We are given an array `asteroids` of integers representing asteroids in a row.\n\n"
            "For each asteroid, the absolute value represents its size, and the sign represents its direction (positive meaning right, negative meaning left). Each asteroid moves at the same speed.\n\n"
            "Find out the state of the asteroids after all collisions. If two asteroids meet, the smaller one will explode. If both are the same size, both will explode. Two asteroids moving in the same direction will never meet."
        ),
        "cons": [
            "2 <= asteroids.length <= 10^4",
            "-1000 <= asteroids[i] <= 1000",
            "asteroids[i] != 0"
        ],
        "hints": [
            "A collision occurs only when an asteroid moves left (< 0) and the previous asteroid moves right (> 0).",
            "Use a stack to simulate collisions one by one."
        ],
        "explanations": [
            "For [5, 10, -5], 10 and -5 collide resulting in 10. The 5 and 10 never collide. Result is [5, 10].",
            "For [8, -8], both explode, leaving [].",
            "For [10, 2, -5], 2 and -5 collide resulting in -5. Then 10 and -5 collide resulting in 10."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "asteroidCollision",
        "params": [("asteroids", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for ast in asteroids:
            alive = True
            while alive and ast < 0 and st and st[-1] > 0:
                if st[-1] < -ast:
                    st.pop()
                elif st[-1] == -ast:
                    st.pop()
                    alive = False
                else:
                    alive = False
            if alive:
                st.append(ast)
        return st""",
        "java": """        Deque<Integer> st = new ArrayDeque<>();
        for (int ast : asteroids) {
            boolean alive = true;
            while (alive && ast < 0 && !st.isEmpty() && st.peek() > 0) {
                if (st.peek() < -ast) {
                    st.pop();
                } else if (st.peek() == -ast) {
                    st.pop();
                    alive = false;
                } else {
                    alive = false;
                }
            }
            if (alive) {
                st.push(ast);
            }
        }
        int[] res = new int[st.size()];
        for (int i = res.length - 1; i >= 0; i--) {
            res[i] = st.pop();
        }
        return res;""",
        "visible": [
            {"asteroids": [5, 10, -5]},
            {"asteroids": [8, -8]},
            {"asteroids": [10, 2, -5]},
        ],
        "hidden": [
            {"asteroids": [-2, -1, 1, 2]},
            {"asteroids": [-2, -2, -2]},
            {"asteroids": [1, 2, 3, -4]},
            {"asteroids": [-4, 3, 2, 1]},
            {"asteroids": [1, -2, -2, -2]},
            {"asteroids": [5, 4, 3, 2, 1, -1, -2, -3, -4, -5]},
            {"asteroids": [10, -10, 20, -20]},
            {"asteroids": [5, -5, 5, -5]},
            {"asteroids": [random.Random(261).choice([-1, 1]) * random.Random(262).randint(1, 100) for _ in range(200)]},
            {"asteroids": [random.Random(263).choice([-1, 1]) * random.Random(264).randint(1, 500) for _ in range(500)]},
        ]
    },
    {
        "slug": "27-next-greater-element-circular",
        "title": "Next Greater Element in Circular Array Distance",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Microsoft", "Google"],
        "desc": (
            "Given a circular integer array `nums` (i.e., the next element of `nums[nums.length - 1]` is `nums[0]`), return the distance to the next greater number for every element.\n\n"
            "The distance is defined as the number of step indices forward you must travel in the circular array to reach an element strictly greater than `nums[i]`.\n"
            "If no greater element exists in the circular array, return `-1` for that element."
        ),
        "cons": [
            "1 <= nums.length <= 10^4",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Iterate through the array twice (length 2 * n) using modular indexing.",
            "When popping an index from the stack, the distance is current_index - popped_index."
        ],
        "explanations": [
            "For [1, 2, 1], next greater for nums[0]=1 is nums[1]=2 at distance 1. For nums[1]=2, none (-1). For nums[2]=1, next greater is nums[0+3]=nums[1]=2 at distance 2. Output is [1, -1, 2].",
            "For [1, 2, 3, 4, 3], next greater elements are at distances [1, 1, 1, -1, 2]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "nextGreaterDistance",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        res = [-1] * n
        st = []
        for i in range(2 * n):
            idx = i % n
            while st and nums[st[-1]] < nums[idx]:
                prev = st.pop()
                if res[prev] == -1:
                    res[prev] = i - prev
            if i < n:
                st.append(i)
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n];
        Arrays.fill(res, -1);
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < 2 * n; i++) {
            int idx = i % n;
            while (!st.isEmpty() && nums[st.peek()] < nums[idx]) {
                int prev = st.pop();
                if (res[prev] == -1) {
                    res[prev] = i - prev;
                }
            }
            if (i < n) {
                st.push(i);
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 2, 1]},
            {"nums": [1, 2, 3, 4, 3]},
            {"nums": [5]},
        ],
        "hidden": [
            {"nums": [4, 3, 2, 1]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [5, 5, 5]},
            {"nums": [3, 8, 4, 1, 2]},
            {"nums": [-1, -2, 0, -3]},
            {"nums": [10, 5, 2, 8]},
            {"nums": [2, 1, 2, 1, 2]},
            {"nums": [100, 20, 50, 80]},
            {"nums": [random.Random(271).randint(-100, 100) for _ in range(250)]},
            {"nums": [random.Random(272).randint(-1000, 1000) for _ in range(500)]},
        ]
    },
    {
        "slug": "28-maximum-score-of-a-good-subarray",
        "title": "Maximum Score of a Good Subarray",
        "difficulty": "Hard",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given an array of integers `nums` (0-indexed) and an integer `k`.\n\n"
            "The score of a subarray `(i, j)` is defined as `min(nums[i], nums[i+1], ..., nums[j]) * (j - i + 1)`.\n"
            "A good subarray is a subarray where `i <= k <= j`.\n\n"
            "Return the maximum possible score of a good subarray."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 2 * 10^4",
            "0 <= k < nums.length"
        ],
        "hints": [
            "Use monotonic stack to find the left and right boundaries where each nums[i] is the minimum.",
            "Only consider elements whose span covers index k."
        ],
        "explanations": [
            "For nums = [1,4,3,7,4,5], k = 3, optimal subarray is [4,3,7,4,5] with min 3 and length 5, score = 15.",
            "For nums = [5,5,4,5,4,1,1,1], k = 0, optimal subarray is [5,5] with score 10."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "maximumScore",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        n = len(nums)
        left = [-1] * n
        right = [n] * n
        st = []
        for i in range(n):
            while st and nums[st[-1]] >= nums[i]:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] >= nums[i]:
                st.pop()
            if st:
                right[i] = st[-1]
            st.append(i)
        ans = 0
        for i in range(n):
            l = left[i]
            r = right[i]
            if l < k < r:
                ans = max(ans, nums[i] * (r - l - 1))
        return ans""",
        "java": """        int n = nums.length;
        int[] left = new int[n];
        int[] right = new int[n];
        Arrays.fill(left, -1);
        Arrays.fill(right, n);
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && nums[st.peek()] >= nums[i]) {
                st.pop();
            }
            if (!st.isEmpty()) left[i] = st.peek();
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!st.isEmpty() && nums[st.peek()] >= nums[i]) {
                st.pop();
            }
            if (!st.isEmpty()) right[i] = st.peek();
            st.push(i);
        }
        int ans = 0;
        for (int i = 0; i < n; i++) {
            if (left[i] < k && k < right[i]) {
                ans = Math.max(ans, nums[i] * (right[i] - left[i] - 1));
            }
        }
        return ans;""",
        "visible": [
            {"nums": [1, 4, 3, 7, 4, 5], "k": 3},
            {"nums": [5, 5, 4, 5, 4, 1, 1, 1], "k": 0},
            {"nums": [10], "k": 0},
        ],
        "hidden": [
            {"nums": [2, 3, 4, 5, 6], "k": 2},
            {"nums": [6, 5, 4, 3, 2], "k": 2},
            {"nums": [7, 7, 7, 7], "k": 1},
            {"nums": [10, 1, 10, 10], "k": 2},
            {"nums": [1, 2, 3, 2, 1], "k": 2},
            {"nums": [4, 5, 6, 4, 2, 7], "k": 3},
            {"nums": [100, 200, 300, 400], "k": 3},
            {"nums": [50, 25, 100, 10, 80], "k": 2},
            {"nums": [random.Random(281).randint(1, 1000) for _ in range(300)], "k": 150},
            {"nums": [random.Random(282).randint(1, 5000) for _ in range(800)], "k": 400},
        ]
    },
    {
        "slug": "29-minimum-cost-tree-from-leaf-values",
        "title": "Minimum Cost Tree From Leaf Values",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Given an array `arr` of positive integers, consider the (binary) trees such that:\n"
            "- Each node has either `0` or `2` children.\n"
            "- The values of `arr` correspond to the values of each leaf in an in-order traversal of the tree.\n"
            "- The value of each non-leaf node is equal to the product of the largest leaf value in its left and right subtree, respectively.\n\n"
            "Among all possible binary trees, return the smallest possible sum of the values of each non-leaf node."
        ),
        "cons": [
            "2 <= arr.length <= 40",
            "1 <= arr[i] <= 15"
        ],
        "hints": [
            "Repeatedly multiply the smallest leaf with the smaller of its two neighbors to eliminate it.",
            "Use a monotonic decreasing stack to find the smaller neighbor in O(n) time."
        ],
        "explanations": [
            "For arr = [6, 2, 4], optimal tree has non-leaf sum 2*4 + 6*4 = 32.",
            "For arr = [4, 11], single non-leaf node has value 4 * 11 = 44."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "mctFromLeafValues",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        st = [float('inf')]
        ans = 0
        for x in arr:
            while st[-1] <= x:
                mid = st.pop()
                ans += mid * min(st[-1], x)
            st.append(x)
        while len(st) > 2:
            ans += st.pop() * st[-1]
        return ans""",
        "java": """        Deque<Integer> st = new ArrayDeque<>();
        st.push(Integer.MAX_VALUE);
        int ans = 0;
        for (int x : arr) {
            while (st.peek() <= x) {
                int mid = st.pop();
                ans += mid * Math.min(st.peek(), x);
            }
            st.push(x);
        }
        while (st.size() > 2) {
            ans += st.pop() * st.peek();
        }
        return ans;""",
        "visible": [
            {"arr": [6, 2, 4]},
            {"arr": [4, 11]},
            {"arr": [1, 2, 3]},
        ],
        "hidden": [
            {"arr": [7, 1, 2, 4, 9]},
            {"arr": [15, 12, 8, 4]},
            {"arr": [3, 5, 2, 4, 1]},
            {"arr": [2, 2, 2, 2]},
            {"arr": [1, 15, 1, 15]},
            {"arr": [8, 4, 2, 1]},
            {"arr": [1, 2, 4, 8]},
            {"arr": [10, 5, 12, 3, 7]},
            {"arr": [random.Random(291).randint(1, 15) for _ in range(25)]},
            {"arr": [random.Random(292).randint(1, 15) for _ in range(40)]},
        ]
    },
    {
        "slug": "30-online-stock-span-array",
        "title": "Online Stock Span Batch Queries",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "Design an algorithm that collects daily price quotes for some stock and returns the span of that stock's price for each day in a batch.\n\n"
            "The span of the stock's price in day `i` is the maximum number of consecutive days (starting from day `i` and going backward) for which the stock price was less than or equal to the price of that day.\n\n"
            "Given an integer array `prices`, return an integer array `spans` where `spans[i]` is the span of the stock's price on day `i`."
        ),
        "cons": [
            "1 <= prices.length <= 10^5",
            "1 <= prices[i] <= 10^5"
        ],
        "hints": [
            "Use a monotonic decreasing stack storing pairs of (price, span).",
            "Pop pairs with price <= current price and accumulate their spans."
        ],
        "explanations": [
            "For [100, 80, 60, 70, 60, 75, 85], spans are [1, 1, 1, 2, 1, 4, 6].",
            "For [31, 41, 48, 59, 79], prices are strictly increasing, so spans are [1, 2, 3, 4, 5]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "calculateSpans",
        "params": [("prices", "int[]")],
        "ret": "int[]",
        "py": """        ans = []
        st = []
        for i, p in enumerate(prices):
            span = 1
            while st and st[-1][0] <= p:
                span += st.pop()[1]
            st.append((p, span))
            ans.append(span)
        return ans""",
        "java": """        int n = prices.length;
        int[] ans = new int[n];
        Deque<int[]> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            int span = 1;
            while (!st.isEmpty() && st.peek()[0] <= prices[i]) {
                span += st.pop()[1];
            }
            st.push(new int[]{prices[i], span});
            ans[i] = span;
        }
        return ans;""",
        "visible": [
            {"prices": [100, 80, 60, 70, 60, 75, 85]},
            {"prices": [31, 41, 48, 59, 79]},
            {"prices": [50]},
        ],
        "hidden": [
            {"prices": [90, 80, 70, 60, 50]},
            {"prices": [10, 10, 10, 10]},
            {"prices": [25, 20, 25, 20, 25]},
            {"prices": [1, 5, 2, 8, 3, 9]},
            {"prices": [1000, 500, 600, 700, 400, 800]},
            {"prices": [10, 20, 15, 30, 25, 40]},
            {"prices": [5, 4, 3, 2, 1, 10]},
            {"prices": [10, 9, 8, 7, 8, 9, 10]},
            {"prices": [random.Random(301).randint(1, 1000) for _ in range(400)]},
            {"prices": [random.Random(302).randint(1, 5000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "31-steps-to-make-array-non-decreasing",
        "title": "Steps to Make Array Non-decreasing",
        "difficulty": "Medium",
        "subtopic": "Next Greater Element",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given a 0-indexed integer array `nums`. In one step, remove all elements `nums[i]` where `nums[i - 1] > nums[i]` for all `0 < i < nums.length`.\n\n"
            "Return the number of steps performed until `nums` becomes a non-decreasing array."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Iterate from right to left using a monotonic decreasing stack storing (value, steps).",
            "When current value > stack top, it removes stack top in max(steps + 1, stack_top.steps)."
        ],
        "explanations": [
            "For [5, 3, 4, 4, 7, 3, 6, 11, 8, 5, 11]: after step 1 -> [5, 4, 4, 7, 6, 11, 11]; step 2 -> [5, 4, 7, 11, 11]; step 3 -> [5, 7, 11, 11], taking 3 steps.",
            "For [4, 5, 7, 7, 13], already non-decreasing so 0 steps."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "totalSteps",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        st = []
        ans = 0
        for x in reversed(nums):
            steps = 0
            while st and x > st[-1][0]:
                steps = max(steps + 1, st.pop()[1])
            st.append((x, steps))
            ans = max(ans, steps)
        return ans""",
        "java": """        Deque<int[]> st = new ArrayDeque<>();
        int ans = 0;
        for (int i = nums.length - 1; i >= 0; i--) {
            int steps = 0;
            while (!st.isEmpty() && nums[i] > st.peek()[0]) {
                steps = Math.max(steps + 1, st.pop()[1]);
            }
            st.push(new int[]{nums[i], steps});
            ans = Math.max(ans, steps);
        }
        return ans;""",
        "visible": [
            {"nums": [5, 3, 4, 4, 7, 3, 6, 11, 8, 5, 11]},
            {"nums": [4, 5, 7, 7, 13]},
            {"nums": [10]},
        ],
        "hidden": [
            {"nums": [10, 1, 2, 3, 4, 5]},
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [7, 7, 7, 7]},
            {"nums": [10, 2, 5, 3, 6]},
            {"nums": [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]},
            {"nums": [10, 5, 20, 15, 30]},
            {"nums": [100, 50, 60, 40, 50, 30]},
            {"nums": [random.Random(311).randint(1, 1000) for _ in range(300)]},
            {"nums": [random.Random(312).randint(1, 5000) for _ in range(800)]},
        ]
    },
    {
        "slug": "32-count-submatrices-with-all-ones",
        "title": "Count Submatrices With All Ones",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "Given an `m x n` binary matrix `mat`, return the number of submatrices that have all ones."
        ),
        "cons": [
            "1 <= m, n <= 150",
            "mat[i][j] is either 0 or 1."
        ],
        "hints": [
            "Treat each row as a histogram of consecutive 1s above.",
            "Use a monotonic stack to calculate how many submatrices end at each column in O(n) per row."
        ],
        "explanations": [
            "For [[1,0,1],[1,1,0],[1,1,0]], there are 8 submatrices of all 1s (five 1x1, two 1x2, one 2x1, etc., total 13).",
            "For [[0,1,1,0],[0,1,1,1],[1,1,1,0]], total count is 24."
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "kind": "function",
        "method": "numSubmat",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(mat), len(mat[0])
        h = [0] * n
        ans = 0
        for r in range(m):
            for c in range(n):
                h[c] = h[c] + 1 if mat[r][c] == 1 else 0
            st = []
            sum_arr = [0] * n
            for c in range(n):
                while st and h[st[-1]] >= h[c]:
                    st.pop()
                if st:
                    prev = st[-1]
                    sum_arr[c] = sum_arr[prev] + h[c] * (c - prev)
                else:
                    sum_arr[c] = h[c] * (c + 1)
                st.append(c)
                ans += sum_arr[c]
        return ans""",
        "java": """        int m = mat.length, n = mat[0].length;
        int[] h = new int[n];
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                h[c] = (mat[r][c] == 1) ? h[c] + 1 : 0;
            }
            Deque<Integer> st = new ArrayDeque<>();
            int[] sumArr = new int[n];
            for (int c = 0; c < n; c++) {
                while (!st.isEmpty() && h[st.peek()] >= h[c]) {
                    st.pop();
                }
                if (!st.isEmpty()) {
                    int prev = st.peek();
                    sumArr[c] = sumArr[prev] + h[c] * (c - prev);
                } else {
                    sumArr[c] = h[c] * (c + 1);
                }
                st.push(c);
                ans += sumArr[c];
            }
        }
        return ans;""",
        "visible": [
            {"mat": [[1, 0, 1], [1, 1, 0], [1, 1, 0]]},
            {"mat": [[0, 1, 1, 0], [0, 1, 1, 1], [1, 1, 1, 0]]},
            {"mat": [[1]]},
        ],
        "hidden": [
            {"mat": [[0]]},
            {"mat": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"mat": [[1, 0], [0, 1]]},
            {"mat": [[1, 1, 0, 1], [1, 1, 1, 1]]},
            {"mat": [[0, 0, 0], [0, 0, 0]]},
            {"mat": [[1, 1, 1, 1, 1]]},
            {"mat": [[1], [1], [1], [1], [1]]},
            {"mat": [[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]},
            {"mat": [[random.Random(321 + r * 10 + c).randint(0, 1) for c in range(20)] for r in range(20)]},
            {"mat": [[random.Random(322 + r * 10 + c).randint(0, 1) for c in range(40)] for r in range(40)]},
        ]
    },
    {
        "slug": "33-largest-submatrix-with-rearrangements",
        "title": "Largest Submatrix With Column Rearrangements",
        "difficulty": "Medium",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given a binary matrix `matrix` of size `m x n`, and you are allowed to rearrange the columns of the matrix in any order.\n\n"
            "Return the area of the largest submatrix within `matrix` where every element of the submatrix is `1` after reordering the columns optimally."
        ),
        "cons": [
            "m == matrix.length",
            "n == matrix[i].length",
            "1 <= m * n <= 10^5",
            "matrix[i][j] is either 0 or 1."
        ],
        "hints": [
            "For each row, calculate consecutive 1s ending at that cell upwards.",
            "Sorting the column heights in descending order gives the best rectangle for that row."
        ],
        "explanations": [
            "For [[0,0,1],[1,1,1],[1,0,1]], rearranging columns gives a 2x2 submatrix of 1s in rows 1 and 2, area = 4.",
            "For [[1,0,1,0,1]], sorting gives three 1s in a row, area = 3.",
            "For [[1,1,0],[1,0,1]], largest submatrix has area 2."
        ],
        "time": "O(m * n log n)",
        "space": "O(n)",
        "kind": "function",
        "method": "largestSubmatrix",
        "params": [("matrix", "int[][]")],
        "ret": "int",
        "py": """        m, n = len(matrix), len(matrix[0])
        h = [0] * n
        ans = 0
        for r in range(m):
            for c in range(n):
                h[c] = h[c] + 1 if matrix[r][c] == 1 else 0
            row_h = sorted(h, reverse=True)
            for i, val in enumerate(row_h):
                ans = max(ans, val * (i + 1))
        return ans""",
        "java": """        int m = matrix.length, n = matrix[0].length;
        int[] h = new int[n];
        int ans = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                h[c] = (matrix[r][c] == 1) ? h[c] + 1 : 0;
            }
            int[] rowH = h.clone();
            Arrays.sort(rowH);
            for (int i = 0; i < n; i++) {
                ans = Math.max(ans, rowH[i] * (n - i));
            }
        }
        return ans;""",
        "visible": [
            {"matrix": [[0, 0, 1], [1, 1, 1], [1, 0, 1]]},
            {"matrix": [[1, 0, 1, 0, 1]]},
            {"matrix": [[1, 1, 0], [1, 0, 1]]},
        ],
        "hidden": [
            {"matrix": [[0]]},
            {"matrix": [[1]]},
            {"matrix": [[1, 1, 1], [1, 1, 1]]},
            {"matrix": [[0, 0], [0, 0]]},
            {"matrix": [[1, 0, 0], [1, 1, 0], [1, 1, 1]]},
            {"matrix": [[0, 1, 0], [1, 1, 1], [0, 1, 0]]},
            {"matrix": [[1, 1, 1, 1], [0, 1, 1, 0], [0, 0, 1, 0]]},
            {"matrix": [[1, 0], [0, 1], [1, 1]]},
            {"matrix": [[random.Random(331 + r * 10 + c).randint(0, 1) for c in range(25)] for r in range(25)]},
            {"matrix": [[random.Random(332 + r * 10 + c).randint(0, 1) for c in range(50)] for r in range(50)]},
        ]
    },
    {
        "slug": "34-sliding-window-minimum",
        "title": "Sliding Window Minimum",
        "difficulty": "Hard",
        "subtopic": "Sliding Window Max",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given an array of integers `nums`, there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position.\n\n"
            "Return the min sliding window (i.e. the minimum value in each window position)."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Use a monotonic increasing deque storing indices.",
            "Remove indices outside the window from the left and larger elements from the right."
        ],
        "explanations": [
            "For nums = [1,3,-1,-3,5,3,6,7] and k = 3, windows are [1,3,-1]->-1, [3,-1,-3]->-3, [-1,-3,5]->-3, [-3,5,3]->-3, [5,3,6]->3, [3,6,7]->3. Result is [-1,-3,-3,-3,3,3].",
            "For nums = [1], k = 1, output is [1]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "minSlidingWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        dq = deque()
        res = []
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] >= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        Deque<Integer> dq = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }
            while (!dq.isEmpty() && nums[dq.peekLast()] >= nums[i]) {
                dq.pollLast();
            }
            dq.addLast(i);
            if (i >= k - 1) {
                res[i - k + 1] = nums[dq.peekFirst()];
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3},
            {"nums": [1], "k": 1},
            {"nums": [7, 2, 4], "k": 2},
        ],
        "hidden": [
            {"nums": [9, 11], "k": 2},
            {"nums": [4, -2], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [5, 5, 5, 5], "k": 2},
            {"nums": [-5, -10, -3, -1, -8], "k": 3},
            {"nums": [10, 20, 5, 30, 25, 40], "k": 4},
            {"nums": [1, -1, 1, -1, 1], "k": 2},
            {"nums": [random.Random(341).randint(-1000, 1000) for _ in range(400)], "k": 25},
            {"nums": [random.Random(342).randint(-5000, 5000) for _ in range(1000)], "k": 100},
        ]
    },
    {
        "slug": "35-longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit",
        "title": "Longest Subarray Absolute Diff Less Than Limit",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Amazon", "Uber"],
        "desc": (
            "Given an array of integers `nums` and an integer `limit`, return the size of the longest non-empty subarray such that the absolute difference between any two elements of this subarray is less than or equal to `limit`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "0 <= limit <= 10^9"
        ],
        "hints": [
            "Maintain the max and min of the sliding window using two monotonic deques.",
            "Expand right pointer, and shrink left pointer whenever max - min > limit."
        ],
        "explanations": [
            "For [8,2,4,7] and limit = 4, subarrays: [2,4] max diff 2 <= 4; [2,4,7] max diff 5 > 4; [4,7] max diff 3 <= 4. Longest valid size is 2.",
            "For [10,1,2,4,7,2] and limit = 5, [2,4,7,2] has max diff 7 - 2 = 5 <= 5, size = 4.",
            "For [4,2,2,2,4,4,2,2] and limit = 0, longest subarray with 0 diff is [2,2,2], size = 3."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "longestSubarray",
        "params": [("nums", "int[]"), ("limit", "int")],
        "ret": "int",
        "py": """        from collections import deque
        max_dq = deque()
        min_dq = deque()
        l = 0
        ans = 0
        for r, x in enumerate(nums):
            while max_dq and max_dq[-1] < x:
                max_dq.pop()
            max_dq.append(x)
            while min_dq and min_dq[-1] > x:
                min_dq.pop()
            min_dq.append(x)
            while max_dq[0] - min_dq[0] > limit:
                if max_dq[0] == nums[l]:
                    max_dq.popleft()
                if min_dq[0] == nums[l]:
                    min_dq.popleft()
                l += 1
            ans = max(ans, r - l + 1)
        return ans""",
        "java": """        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        int l = 0, ans = 0;
        for (int r = 0; r < nums.length; r++) {
            int x = nums[r];
            while (!maxDq.isEmpty() && maxDq.peekLast() < x) maxDq.pollLast();
            maxDq.addLast(x);
            while (!minDq.isEmpty() && minDq.peekLast() > x) minDq.pollLast();
            minDq.addLast(x);
            while (maxDq.peekFirst() - minDq.peekFirst() > limit) {
                if (maxDq.peekFirst() == nums[l]) maxDq.pollFirst();
                if (minDq.peekFirst() == nums[l]) minDq.pollFirst();
                l++;
            }
            ans = Math.max(ans, r - l + 1);
        }
        return ans;""",
        "visible": [
            {"nums": [8, 2, 4, 7], "limit": 4},
            {"nums": [10, 1, 2, 4, 7, 2], "limit": 5},
            {"nums": [4, 2, 2, 2, 4, 4, 2, 2], "limit": 0},
        ],
        "hidden": [
            {"nums": [1], "limit": 0},
            {"nums": [1, 2, 3, 4, 5], "limit": 2},
            {"nums": [5, 4, 3, 2, 1], "limit": 1},
            {"nums": [10, 20, 30], "limit": 5},
            {"nums": [10, 12, 11, 14, 13], "limit": 3},
            {"nums": [5, 5, 5, 5, 5], "limit": 0},
            {"nums": [1, 100, 2, 99, 3], "limit": 10},
            {"nums": [15, 10, 20, 12, 18, 14], "limit": 6},
            {"nums": [random.Random(351).randint(1, 100) for _ in range(300)], "limit": 15},
            {"nums": [random.Random(352).randint(1, 1000) for _ in range(800)], "limit": 50},
        ]
    },
    {
        "slug": "36-sliding-window-range-difference",
        "title": "Sliding Window Range Amplitude (Max Minus Min)",
        "difficulty": "Medium",
        "subtopic": "Sliding Window Max",
        "companies": ["Google", "Meta"],
        "desc": (
            "Given an integer array `nums` and an integer `k`, return an array `amplitudes` where `amplitudes[i]` is the difference between the maximum and minimum values in the sliding window of size `k` ending at index `i + k - 1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Maintain both a monotonic decreasing deque (for window max) and a monotonic increasing deque (for window min).",
            "At each step i >= k - 1, compute max_dq[0] - min_dq[0]."
        ],
        "explanations": [
            "For [1, 3, 2, 5, 1] and k = 3, windows are [1,3,2] diff 3-1=2; [3,2,5] diff 5-2=3; [2,5,1] diff 5-1=4. Result is [2, 3, 4].",
            "For [4, 4, 4] and k = 2, all elements are equal so amplitudes are [0, 0]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "windowRangeDifference",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        max_dq, min_dq = deque(), deque()
        res = []
        for i, x in enumerate(nums):
            while max_dq and max_dq[0] <= i - k:
                max_dq.popleft()
            while min_dq and min_dq[0] <= i - k:
                min_dq.popleft()
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(i)
            min_dq.append(i)
            if i >= k - 1:
                res.append(nums[max_dq[0]] - nums[min_dq[0]])
        return res""",
        "java": """        int n = nums.length;
        int[] res = new int[n - k + 1];
        Deque<Integer> maxDq = new ArrayDeque<>();
        Deque<Integer> minDq = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!maxDq.isEmpty() && maxDq.peekFirst() <= i - k) maxDq.pollFirst();
            while (!minDq.isEmpty() && minDq.peekFirst() <= i - k) minDq.pollFirst();
            while (!maxDq.isEmpty() && nums[maxDq.peekLast()] <= nums[i]) maxDq.pollLast();
            while (!minDq.isEmpty() && nums[minDq.peekLast()] >= nums[i]) minDq.pollLast();
            maxDq.addLast(i);
            minDq.addLast(i);
            if (i >= k - 1) {
                res[i - k + 1] = nums[maxDq.peekFirst()] - nums[minDq.peekFirst()];
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 3, 2, 5, 1], "k": 3},
            {"nums": [4, 4, 4], "k": 2},
            {"nums": [10], "k": 1},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
            {"nums": [-10, 0, 10, -5], "k": 2},
            {"nums": [100, 20, 50, 30, 90], "k": 3},
            {"nums": [7, 1, 9, 2, 8, 3], "k": 4},
            {"nums": [0, -1, 0, 1, 0], "k": 3},
            {"nums": [15, 25, 35, 45], "k": 2},
            {"nums": [5, 10, 15, 20, 25], "k": 5},
            {"nums": [random.Random(361).randint(-1000, 1000) for _ in range(400)], "k": 30},
            {"nums": [random.Random(362).randint(-5000, 5000) for _ in range(1000)], "k": 80},
        ]
    },
    {
        "slug": "37-count-visible-towers",
        "title": "Count Visible Towers From Each Position",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "You are given an integer array `heights` representing the heights of a row of communication towers.\n\n"
            "From tower `i`, another tower `j` (`j < i` or `j > i`) is visible if all towers strictly between `i` and `j` have heights strictly less than `min(heights[i], heights[j])`.\n\n"
            "Return an array `ans` of length `heights.length` where `ans[i]` is the total number of towers visible from tower `i` (both to its left and right)."
        ),
        "cons": [
            "1 <= heights.length <= 10^5",
            "1 <= heights[i] <= 10^9"
        ],
        "hints": [
            "Process visibility to the left and visibility to the right separately using monotonic stacks.",
            "When traversing left to right, maintaining a strictly decreasing stack of tower heights counts visible towers to the left."
        ],
        "explanations": [
            "For heights = [10, 6, 8, 5, 11]: tower 0 sees 1, 2, 4 (3 towers); tower 1 sees 0, 2 (2 towers); tower 2 sees 0, 1, 3, 4 (4 towers); tower 3 sees 2, 4 (2 towers); tower 4 sees 0, 2, 3 (3 towers). Total visible from each: [3, 2, 4, 2, 3].",
            "For heights = [5, 4, 3, 2, 1], adjacent towers are visible plus each tower sees only immediate taller neighbors."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "visibleTowers",
        "params": [("heights", "int[]")],
        "ret": "int[]",
        "py": """        n = len(heights)
        ans = [0] * n
        st = []
        for i in range(n):
            ans[i] += len(st)
            while st and heights[st[-1]] <= heights[i]:
                st.pop()
            st.append(i)
        st = []
        for i in range(n - 1, -1, -1):
            ans[i] += len(st)
            while st and heights[st[-1]] <= heights[i]:
                st.pop()
            st.append(i)
        return ans""",
        "java": """        int n = heights.length;
        int[] ans = new int[n];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            ans[i] += st.size();
            while (!st.isEmpty() && heights[st.peek()] <= heights[i]) {
                st.pop();
            }
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {
            ans[i] += st.size();
            while (!st.isEmpty() && heights[st.peek()] <= heights[i]) {
                st.pop();
            }
            st.push(i);
        }
        return ans;""",
        "visible": [
            {"heights": [10, 6, 8, 5, 11]},
            {"heights": [5, 4, 3, 2, 1]},
            {"heights": [10]},
        ],
        "hidden": [
            {"heights": [1, 2, 3, 4, 5]},
            {"heights": [7, 7, 7, 7]},
            {"heights": [10, 20, 10, 20]},
            {"heights": [4, 2, 1, 3, 5]},
            {"heights": [100, 50, 20, 80, 120]},
            {"heights": [3, 1, 2, 1, 4]},
            {"heights": [15, 10, 20, 12, 18]},
            {"heights": [2, 4, 6, 8, 10]},
            {"heights": [random.Random(371).randint(1, 1000) for _ in range(300)]},
            {"heights": [random.Random(372).randint(1, 5000) for _ in range(800)]},
        ]
    },
    {
        "slug": "38-remove-adjacent-almost-duplicates",
        "title": "Remove Adjacent Elements Less Than K",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Uber"],
        "desc": (
            "Given an integer array `nums`, you repeatedly eliminate any element that is strictly smaller than a newly arrived element to its right.\n\n"
            "Return the final array of elements that remain after processing all elements in `nums` from left to right."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "This directly describes a monotonic non-increasing stack of elements.",
            "For each element, pop all smaller elements from the stack before pushing."
        ],
        "explanations": [
            "For [5, 3, 4, 2, 6], 3 is eliminated by 4, 4 and 2 eliminated by 6, leaving [6]. Output is [6].",
            "For [10, 8, 6, 4], no element is smaller than an element to its right, so all remain: [10, 8, 6, 4]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "eliminateSmallerAdjacent",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        st = []
        for x in nums:
            while st and st[-1] < x:
                st.pop()
            st.append(x)
        return st""",
        "java": """        Deque<Integer> st = new ArrayDeque<>();
        for (int x : nums) {
            while (!st.isEmpty() && st.peek() < x) {
                st.pop();
            }
            st.push(x);
        }
        int[] res = new int[st.size()];
        for (int i = res.length - 1; i >= 0; i--) {
            res[i] = st.pop();
        }
        return res;""",
        "visible": [
            {"nums": [5, 3, 4, 2, 6]},
            {"nums": [10, 8, 6, 4]},
            {"nums": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"nums": [5, 5, 5, 5]},
            {"nums": [100]},
            {"nums": [20, 10, 15, 5, 8]},
            {"nums": [1, 3, 2, 5, 4]},
            {"nums": [-5, -2, -10, 0, -1]},
            {"nums": [50, 40, 45, 30, 35]},
            {"nums": [10, 9, 8, 7, 12]},
            {"nums": [2, 1, 2, 1, 2, 1]},
            {"nums": [random.Random(381).randint(-1000, 1000) for _ in range(400)]},
            {"nums": [random.Random(382).randint(-5000, 5000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "39-subarray-product-with-monotonic-bounds",
        "title": "Count Subarrays Where Maximum Equals First Element",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Google", "Meta"],
        "desc": (
            "Given an integer array `nums`, return the number of subarrays where the maximum element of the subarray is the first element of that subarray.\n\n"
            "A subarray `nums[i..j]` satisfies the condition if `nums[i] >= nums[k]` for all `i <= k <= j`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "For each index i, nums[i] remains the maximum in subarrays nums[i..j] until the first j > i where nums[j] > nums[i].",
            "Find the next strictly greater element index for each i using a monotonic stack."
        ],
        "explanations": [
            "For [3, 1, 2], valid subarrays: [3], [3,1], [3,1,2] (3 is max in all three); [1]; [2]. Total is 3 + 1 + 1 = 5.",
            "For [1, 2, 3], valid subarrays: [1], [2], [3]. Total is 3."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "countSubarraysMaxAtStart",
        "params": [("nums", "int[]")],
        "ret": "long",
        "py": """        n = len(nums)
        ans = 0
        st = []
        for i in range(n):
            while st and nums[st[-1]] < nums[i]:
                prev = st.pop()
                ans += (i - prev)
            st.append(i)
        while st:
            prev = st.pop()
            ans += (n - prev)
        return ans""",
        "java": """        int n = nums.length;
        long ans = 0;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && nums[st.peek()] < nums[i]) {
                int prev = st.pop();
                ans += (i - prev);
            }
            st.push(i);
        }
        while (!st.isEmpty()) {
            int prev = st.pop();
            ans += (n - prev);
        }
        return ans;""",
        "visible": [
            {"nums": [3, 1, 2]},
            {"nums": [1, 2, 3]},
            {"nums": [4, 3, 2, 1]},
        ],
        "hidden": [
            {"nums": [5]},
            {"nums": [5, 5, 5, 5]},
            {"nums": [10, 20, 10, 20]},
            {"nums": [2, 1, 3, 1, 4]},
            {"nums": [-5, -10, -2, 0]},
            {"nums": [100, 50, 25, 75]},
            {"nums": [1, 5, 3, 4, 2]},
            {"nums": [10, 9, 8, 12, 11]},
            {"nums": [random.Random(391).randint(-1000, 1000) for _ in range(400)]},
            {"nums": [random.Random(392).randint(-5000, 5000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "40-sum-of-subarray-minimum-maximum-products",
        "title": "Total Span of Peak Influences",
        "difficulty": "Medium",
        "subtopic": "Stock Span",
        "companies": ["Amazon", "Microsoft"],
        "desc": (
            "Given an integer array `nums`, define the peak influence span of `nums[i]` as the number of indices `j` such that `nums[i]` is strictly greater than all elements strictly between `i` and `j` (including `j` itself if `nums[i] >= nums[j]`).\n\n"
            "Return an array `spans` where `spans[i]` is the total peak influence span for each `i`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Find the previous strictly greater element and next strictly greater element for each index.",
            "The span extends leftwards until the previous greater element and rightwards until the next greater element."
        ],
        "explanations": [
            "For [2, 1, 3], for 2 span is 2 ([2,1]), for 1 span is 1 ([1]), for 3 span is 3 ([2,1,3]). Result is [2, 1, 3].",
            "For [5, 5, 5], each element is blocked immediately by equal elements, each span is 1."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "peakInfluenceSpans",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums)
        left = [i + 1 for i in range(n)]
        right = [n - i for i in range(n)]
        st = []
        for i in range(n):
            while st and nums[st[-1]] <= nums[i]:
                st.pop()
            if st:
                left[i] = i - st[-1]
            st.append(i)
        st = []
        for i in range(n - 1, -1, -1):
            while st and nums[st[-1]] <= nums[i]:
                st.pop()
            if st:
                right[i] = st[-1] - i
            st.append(i)
        return [left[i] + right[i] - 1 for i in range(n)]""",
        "java": """        int n = nums.length;
        int[] left = new int[n];
        int[] right = new int[n];
        for (int i = 0; i < n; i++) left[i] = i + 1;
        for (int i = 0; i < n; i++) right[i] = n - i;
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && nums[st.peek()] <= nums[i]) {
                st.pop();
            }
            if (!st.isEmpty()) left[i] = i - st.peek();
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!st.isEmpty() && nums[st.peek()] <= nums[i]) {
                st.pop();
            }
            if (!st.isEmpty()) right[i] = st.peek() - i;
            st.push(i);
        }
        int[] res = new int[n];
        for (int i = 0; i < n; i++) res[i] = left[i] + right[i] - 1;
        return res;""",
        "visible": [
            {"nums": [2, 1, 3]},
            {"nums": [5, 5, 5]},
            {"nums": [1, 2, 3, 4, 5]},
        ],
        "hidden": [
            {"nums": [5, 4, 3, 2, 1]},
            {"nums": [10]},
            {"nums": [3, 8, 2, 5, 1]},
            {"nums": [-5, -2, -10, -1]},
            {"nums": [10, 20, 15, 30, 25]},
            {"nums": [4, 1, 2, 1, 5]},
            {"nums": [100, 50, 75, 25, 90]},
            {"nums": [2, 4, 3, 5, 1]},
            {"nums": [random.Random(401).randint(-1000, 1000) for _ in range(400)]},
            {"nums": [random.Random(402).randint(-5000, 5000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "41-maximal-rectangle-area-histogram",
        "title": "Largest Rectangle in Variable Grid",
        "difficulty": "Hard",
        "subtopic": "Histogram Area",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an `m x n` matrix `heights` of non-negative integers representing the height of vertical bars in each row of a grid.\n\n"
            "For each row, the bars form a histogram. Find and return the maximum area of a rectangle that can be formed in any row's histogram."
        ),
        "cons": [
            "m == heights.length",
            "n == heights[i].length",
            "1 <= m, n <= 200",
            "0 <= heights[i][j] <= 10^4"
        ],
        "hints": [
            "For each row, apply the standard monotonic stack algorithm for Largest Rectangle in Histogram.",
            "Take the maximum across all rows in O(m * n) time."
        ],
        "explanations": [
            "For [[2,1,5,6,2,3],[1,2,3,4,5]], row 0 has max rectangle area 10 (bars 5 and 6), row 1 has max area 9. Overall max area is 10.",
            "For [[2,4]], max area is 4 (height 4 width 1 or height 2 width 2)."
        ],
        "time": "O(m * n)",
        "space": "O(n)",
        "kind": "function",
        "method": "maxRectangleInGrid",
        "params": [("heights", "int[][]")],
        "ret": "int",
        "py": """        def max_hist(h):
            st = []
            res = 0
            for i in range(len(h) + 1):
                cur = 0 if i == len(h) else h[i]
                while st and h[st[-1]] > cur:
                    top = st.pop()
                    w = i if not st else i - st[-1] - 1
                    res = max(res, h[top] * w)
                st.append(i)
            return res
        return max(max_hist(row) for row in heights)""",
        "java": """        int maxArea = 0;
        for (int[] row : heights) {
            maxArea = Math.max(maxArea, maxHist(row));
        }
        return maxArea;
    }
    private int maxHist(int[] h) {
        Deque<Integer> st = new ArrayDeque<>();
        int res = 0;
        for (int i = 0; i <= h.length; i++) {
            int cur = (i == h.length) ? 0 : h[i];
            while (!st.isEmpty() && h[st.peek()] > cur) {
                int top = st.pop();
                int w = st.isEmpty() ? i : i - st.peek() - 1;
                res = Math.max(res, h[top] * w);
            }
            st.push(i);
        }
        return res;""",
        "visible": [
            {"heights": [[2, 1, 5, 6, 2, 3], [1, 2, 3, 4, 5]]},
            {"heights": [[2, 4]]},
            {"heights": [[5]]},
        ],
        "hidden": [
            {"heights": [[0, 0, 0]]},
            {"heights": [[1, 1, 1], [2, 2, 2]]},
            {"heights": [[5, 4, 3, 2, 1]]},
            {"heights": [[1, 2, 3, 4, 5]]},
            {"heights": [[6, 2, 5, 4, 5, 1, 6]]},
            {"heights": [[10, 20, 30], [5, 5, 5, 5]]},
            {"heights": [[100, 100], [50, 200]]},
            {"heights": [[1, 3, 2, 1, 2]]},
            {"heights": [[random.Random(411 + r).randint(0, 500) for _ in range(30)] for r in range(15)]},
            {"heights": [[random.Random(412 + r).randint(0, 1000) for _ in range(50)] for r in range(25)]},
        ]
    }
]


def main() -> None:
    BASE.mkdir(parents=True, exist_ok=True)
    for p in TASKS:
        folder = BASE / p["slug"]
        folder.mkdir(parents=True, exist_ok=True)

        assert p["subtopic"] in ALLOWED_SUBTOPICS, f"Invalid subtopic: {p['subtopic']}"
        for c in p["companies"]:
            assert c in ALLOWED_COMPANIES, f"Invalid company: {c}"

        sig = {
            "kind": "function",
            "method": p["method"],
            "params": [{"name": n, "type": t} for n, t in p["params"]],
            "returns": p["ret"],
        }
        pyparams = "".join(f", {n}: {py_type(t)}" for n, t in p["params"])
        py_src = (
            f"class Solution:\n"
            f"    def {p['method']}(self{pyparams}) -> {py_type(p['ret'])}:\n"
            + p["py"]
            + "\n"
        )
        jparams = ", ".join(f"{t} {n}" for n, t in p["params"])
        java_src = (
            f"class Solution {{\n"
            f"    public {p['ret']} {p['method']}({jparams}) {{\n"
            + p["java"]
            + "\n    }\n}\n"
        )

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
        (folder / "solution.py").write_text(py_src, encoding="utf-8")
        (folder / "Solution.java").write_text(java_src, encoding="utf-8")

        vis_code = repr([{"in": x} for x in p["visible"]])
        hid_code = repr([{"in": x} for x in p["hidden"]])
        (folder / "tests.py").write_text(
            f"def visible():\n    return {vis_code}\n\ndef hidden():\n    return {hid_code}\n",
            encoding="utf-8",
        )

    print(f"Generated {len(TASKS)} monotonic-stack problems (12-41) in {BASE}")


if __name__ == "__main__":
    main()
