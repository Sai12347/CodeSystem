#!/usr/bin/env python3
"""Generate queues-deques problems 51-75 (Batch 4) for AlgoPlay."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" / "queues-deques"

ALLOWED_SUBTOPICS = {
    "Circular Queue",
    "Deque Operations",
    "Task Scheduler",
    "Queue via Stacks",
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
        "slug": "51-rearrange-string-k-distance-apart",
        "title": "Rearrange String K Distance Apart Feasibility",
        "difficulty": "Hard",
        "subtopic": "Task Scheduler",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Given a string `s` and a non-negative integer `k`, determine if it is possible to rearrange `s` such that the same characters are at least distance `k` from each other.\n\n"
            "Return `true` if such a rearrangement exists, or `false` otherwise."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of only lowercase English letters.",
            "0 <= k <= s.length"
        ],
        "hints": [
            "Count frequencies of all characters.",
            "Use a max heap and a cooldown queue of length k.",
            "If the max frequency element cannot be placed without violating the distance k constraint, return false."
        ],
        "explanations": [
            "s = 'aabbcc', k = 3 -> 'abcabc' works -> true.",
            "s = 'aaabc', k = 3 -> impossible -> false.",
            "s = 'aaadbbcc', k = 2 -> 'abacabcd' works -> true."
        ],
        "time": "O(n log 26) = O(n)",
        "space": "O(26) = O(1)",
        "kind": "function",
        "method": "canRearrangeStringKDistance",
        "params": [("s", "String"), ("k", "int")],
        "ret": "boolean",
        "py": """        if k <= 1:
            return True
        from collections import Counter, deque
        import heapq
        counts = Counter(s)
        pq = [(-cnt, ch) for ch, cnt in counts.items()]
        heapq.heapify(pq)
        wait_q = deque()
        placed = 0
        while pq or wait_q:
            if wait_q and placed - wait_q[0][2] >= k:
                cnt, ch, _ = wait_q.popleft()
                heapq.heappush(pq, (-cnt, ch))
            if not pq:
                return False
            neg_cnt, ch = heapq.heappop(pq)
            placed += 1
            if -neg_cnt > 1:
                wait_q.append((-neg_cnt - 1, ch, placed))
        return placed == len(s)""",
        "java": """        if (k <= 1) return true;
        Map<Character, Integer> counts = new HashMap<>();
        for (char c : s.toCharArray()) counts.put(c, counts.getOrDefault(c, 0) + 1);
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> Integer.compare(b[0], a[0]));
        for (Map.Entry<Character, Integer> e : counts.entrySet()) {
            pq.offer(new int[]{e.getValue(), e.getKey()});
        }
        Queue<int[]> waitQ = new ArrayDeque<>();
        int placed = 0;
        int n = s.length();
        while (!pq.isEmpty() || !waitQ.isEmpty()) {
            if (!waitQ.isEmpty() && placed - waitQ.peek()[2] >= k) {
                int[] ready = waitQ.poll();
                pq.offer(new int[]{ready[0], ready[1]});
            }
            if (pq.isEmpty()) return false;
            int[] cur = pq.poll();
            placed++;
            if (cur[0] > 1) {
                waitQ.offer(new int[]{cur[0] - 1, cur[1], placed});
            }
        }
        return placed == n;""",
        "visible": [
            {"s": "aabbcc", "k": 3},
            {"s": "aaabc", "k": 3},
            {"s": "aaadbbcc", "k": 2},
        ],
        "hidden": [
            {"s": "a", "k": 0},
            {"s": "a", "k": 2},
            {"s": "aaaa", "k": 2},
            {"s": "abacaba", "k": 2},
            {"s": "abcdef", "k": 4},
            {"s": "aabb", "k": 2},
            {"s": "aaabbb", "k": 2},
            {"s": "aaabbb", "k": 3},
            {"s": "abcdeabcde", "k": 5},
            {"s": "zzzzzz", "k": 1},
        ],
    },
    {
        "slug": "52-circular-deque-design-dynamic",
        "title": "Design Circular Buffer Stream with Resizing",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Amazon", "Microsoft", "Apple"],
        "desc": (
            "Design a dynamic circular buffer `DynamicCircularQueue` that can store elements and double its internal capacity whenever full.\n\n"
            "Implement the `DynamicCircularQueue` class:\n"
            "- `DynamicCircularQueue(int initialCapacity)` Initializes the circular queue with initial capacity.\n"
            "- `void push(int val)` Inserts `val` at the rear of the circular queue, doubling capacity if full.\n"
            "- `int pop()` Removes and returns the front element, or returns `-1` if empty.\n"
            "- `int front()` Returns the front element without removing it, or `-1` if empty.\n"
            "- `int size()` Returns the number of elements currently stored.\n"
            "- `boolean isEmpty()` Returns `true` if the queue is empty, `false` otherwise."
        ),
        "cons": [
            "1 <= initialCapacity <= 1000",
            "-10^4 <= val <= 10^4",
            "At most 1000 calls to push, pop, front, size, and isEmpty."
        ],
        "hints": [
            "Maintain an array, front pointer, and size count.",
            "When size reaches current capacity, allocate an array of double the size and copy elements in order from front."
        ],
        "explanations": [
            "initialCapacity = 2. push(1), push(2). Full. push(3) doubles capacity to 4. front() -> 1, pop() -> 1, size() -> 2."
        ],
        "time": "O(1) amortized push, O(1) pop/front/size/isEmpty",
        "space": "O(capacity)",
        "kind": "design",
        "className": "DynamicCircularQueue",
        "ctorParams": [("initialCapacity", "int")],
        "methods": [
            ("push", [("val", "int")], "void"),
            ("pop", [], "int"),
            ("front", [], "int"),
            ("size", [], "int"),
            ("isEmpty", [], "boolean"),
        ],
        "py_class": """class DynamicCircularQueue:
    def __init__(self, initialCapacity: int) -> None:
        self.cap = max(1, initialCapacity)
        self.data = [0] * self.cap
        self.head = 0
        self.count = 0

    def push(self, val: int) -> None:
        if self.count == self.cap:
            new_cap = self.cap * 2
            new_data = [0] * new_cap
            for i in range(self.count):
                new_data[i] = self.data[(self.head + i) % self.cap]
            self.data = new_data
            self.head = 0
            self.cap = new_cap
        idx = (self.head + self.count) % self.cap
        self.data[idx] = val
        self.count += 1

    def pop(self) -> int:
        if self.count == 0:
            return -1
        val = self.data[self.head]
        self.head = (self.head + 1) % self.cap
        self.count -= 1
        return val

    def front(self) -> int:
        if self.count == 0:
            return -1
        return self.data[self.head]

    def size(self) -> int:
        return self.count

    def isEmpty(self) -> bool:
        return self.count == 0
""",
        "java_class": """class DynamicCircularQueue {
    private int[] data;
    private int cap;
    private int head;
    private int count;

    public DynamicCircularQueue(int initialCapacity) {
        this.cap = Math.max(1, initialCapacity);
        this.data = new int[this.cap];
        this.head = 0;
        this.count = 0;
    }

    public void push(int val) {
        if (count == cap) {
            int newCap = cap * 2;
            int[] newData = new int[newCap];
            for (int i = 0; i < count; i++) {
                newData[i] = data[(head + i) % cap];
            }
            data = newData;
            head = 0;
            cap = newCap;
        }
        int idx = (head + count) % cap;
        data[idx] = val;
        count++;
    }

    public int pop() {
        if (count == 0) return -1;
        int val = data[head];
        head = (head + 1) % cap;
        count--;
        return val;
    }

    public int front() {
        if (count == 0) return -1;
        return data[head];
    }

    public int size() {
        return count;
    }

    public boolean isEmpty() {
        return count == 0;
    }
}
""",
        "visible": [
            {
                "ops": ["DynamicCircularQueue", "push", "push", "push", "front", "pop", "size"],
                "args": [[2], [1], [2], [3], [], [], []],
            },
            {
                "ops": ["DynamicCircularQueue", "isEmpty", "pop", "front"],
                "args": [[5], [], [], []],
            },
        ],
        "hidden": [
            {"ops": ["DynamicCircularQueue", "push", "pop", "push", "pop"], "args": [[1], [10], [], [20], []]},
            {"ops": ["DynamicCircularQueue", "push", "push", "push", "push", "pop", "pop"], "args": [[2], [1], [2], [3], [4], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "front", "push", "front", "size"], "args": [[3], [5], [], [10], [], []]},
            {"ops": ["DynamicCircularQueue", "isEmpty", "push", "isEmpty", "pop", "isEmpty"], "args": [[2], [], [99], [], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "push", "pop", "push", "pop", "pop"], "args": [[2], [1], [2], [], [3], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "push", "push", "size", "pop", "size"], "args": [[1], [7], [8], [9], [], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "pop", "pop"], "args": [[1], [42], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "push", "push", "push", "push", "front"], "args": [[2], [1], [2], [3], [4], [5], []]},
            {"ops": ["DynamicCircularQueue", "size", "front", "pop"], "args": [[10], [], [], []]},
            {"ops": ["DynamicCircularQueue", "push", "push", "pop", "front"], "args": [[4], [100], [200], [], []]},
        ],
    },
    {
        "slug": "53-maximum-sum-circular-subarray",
        "title": "Maximum Sum Circular Subarray",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Amazon", "Microsoft", "Google"],
        "desc": (
            "Given a circular integer array `nums` of length `n`, return the maximum possible sum of a non-empty subarray of `nums`.\n\n"
            "A circular array means the end of the array connects to the beginning of the array."
        ),
        "cons": [
            "n == nums.length",
            "1 <= n <= 3 * 10^4",
            "-3 * 10^4 <= nums[i] <= 3 * 10^4"
        ],
        "hints": [
            "The maximum circular subarray is either entirely within nums (standard Kadane's algorithm), or it wraps around.",
            "Wrapping around equals total sum minus the minimum subarray sum, unless all numbers are negative."
        ],
        "explanations": [
            "nums = [1,-2,3,-2] -> subarray [3] has max sum 3.",
            "nums = [5,-3,5] -> circular subarray [5, 5] has max sum 10.",
            "nums = [-3,-2,-3] -> max sum is -2."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "maxSubarraySumCircular",
        "params": [("nums", "int[]")],
        "ret": "int",
        "py": """        total = sum(nums)
        max_sum = nums[0]
        cur_max = 0
        min_sum = nums[0]
        cur_min = 0
        for x in nums:
            cur_max = max(cur_max + x, x)
            max_sum = max(max_sum, cur_max)
            cur_min = min(cur_min + x, x)
            min_sum = min(min_sum, cur_min)
        if max_sum < 0:
            return max_sum
        return max(max_sum, total - min_sum)""",
        "java": """        int total = 0;
        int maxSum = nums[0], curMax = 0;
        int minSum = nums[0], curMin = 0;
        for (int x : nums) {
            total += x;
            curMax = Math.max(curMax + x, x);
            maxSum = Math.max(maxSum, curMax);
            curMin = Math.min(curMin + x, x);
            minSum = Math.min(minSum, curMin);
        }
        if (maxSum < 0) return maxSum;
        return Math.max(maxSum, total - minSum);""",
        "visible": [
            {"nums": [1, -2, 3, -2]},
            {"nums": [5, -3, 5]},
            {"nums": [-3, -2, -3]},
        ],
        "hidden": [
            {"nums": [3, -1, 2, -1]},
            {"nums": [3, -2, 2, -3]},
            {"nums": [-2]},
            {"nums": [5]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [-1, -2, -3, -4]},
            {"nums": [2, -2, 2, 7, 8, 0]},
            {"nums": [10, -5, -5, 10]},
            {"nums": [-10, 20, -10, 20]},
            {"nums": [1, -2, 3, -4, 5, -6, 7, -8, 9]},
        ],
    },
    {
        "slug": "54-defuse-the-bomb-circular",
        "title": "Defuse the Bomb Circular Sum",
        "difficulty": "Easy",
        "subtopic": "Circular Queue",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You have a bomb to defuse, and your informer gave you a circular array `code` of length `n` and a key `k`.\n\n"
            "To decrypt the code, you must replace every number according to `k`:\n"
            "- If `k > 0`, replace the `i`-th number with the sum of the next `k` numbers.\n"
            "- If `k < 0`, replace the `i`-th number with the sum of the previous `|k|` numbers.\n"
            "- If `k == 0`, replace the `i`-th number with `0`.\n\n"
            "As `code` is circular, the next element of `code[n-1]` is `code[0]`, and the previous element of `code[0]` is `code[n-1]`.\n\n"
            "Return the decrypted code to defuse the bomb!"
        ),
        "cons": [
            "n == code.length",
            "1 <= n <= 100",
            "1 <= code[i] <= 100",
            "-(n - 1) <= k <= n - 1"
        ],
        "hints": [
            "For k == 0, return all zeros.",
            "Use a sliding window of size |k| on the circular array with modulo arithmetic."
        ],
        "explanations": [
            "code = [5,7,1,4], k = 3 -> [12, 10, 16, 13].",
            "code = [1,2,3,4], k = 0 -> [0, 0, 0, 0].",
            "code = [2,4,9,3], k = -2 -> [12, 5, 6, 13]."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "decrypt",
        "params": [("code", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        n = len(code)
        res = [0] * n
        if k == 0:
            return res
        start, end = (1, k) if k > 0 else (n + k, n - 1)
        cur = sum(code[i % n] for i in range(start, end + 1))
        for i in range(n):
            res[i] = cur
            cur -= code[start % n]
            start += 1
            end += 1
            cur += code[end % n]
        return res""",
        "java": """        int n = code.length;
        int[] res = new int[n];
        if (k == 0) return res;
        int start = k > 0 ? 1 : n + k;
        int end = k > 0 ? k : n - 1;
        int cur = 0;
        for (int i = start; i <= end; i++) cur += code[i % n];
        for (int i = 0; i < n; i++) {
            res[i] = cur;
            cur -= code[start % n];
            start++;
            end++;
            cur += code[end % n];
        }
        return res;""",
        "visible": [
            {"code": [5, 7, 1, 4], "k": 3},
            {"code": [1, 2, 3, 4], "k": 0},
            {"code": [2, 4, 9, 3], "k": -2},
        ],
        "hidden": [
            {"code": [1], "k": 0},
            {"code": [10, 20], "k": 1},
            {"code": [10, 20], "k": -1},
            {"code": [1, 2, 3, 4, 5], "k": 2},
            {"code": [1, 2, 3, 4, 5], "k": -2},
            {"code": [3, 1, 4, 1, 5, 9], "k": 3},
            {"code": [3, 1, 4, 1, 5, 9], "k": -3},
            {"code": [5, 5, 5, 5], "k": 2},
            {"code": [1, 2, 3], "k": 1},
            {"code": [9, 8, 7, 6], "k": -1},
        ],
    },
    {
        "slug": "55-sliding-window-maximum-sum-subarray-size-k",
        "title": "Maximum Sum Subarray of Fixed Size K",
        "difficulty": "Easy",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "Given an array of integers `nums` and a positive integer `k`, find the maximum sum of any contiguous subarray of size `k`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Compute the sum of the first k elements.",
            "Slide the window by subtracting the leftmost element and adding the new rightmost element."
        ],
        "explanations": [
            "nums = [2, 1, 5, 1, 3, 2], k = 3 -> subarray [5, 1, 3] gives sum 9.",
            "nums = [2, 3, 4, 1, 5], k = 2 -> [3, 4] gives sum 7."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "maxSubarraySum",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        cur = sum(nums[:k])
        max_s = cur
        for i in range(k, len(nums)):
            cur += nums[i] - nums[i - k]
            if cur > max_s:
                max_s = cur
        return max_s""",
        "java": """        int cur = 0;
        for (int i = 0; i < k; i++) cur += nums[i];
        int maxS = cur;
        for (int i = k; i < nums.length; i++) {
            cur += nums[i] - nums[i - k];
            if (cur > maxS) maxS = cur;
        }
        return maxS;""",
        "visible": [
            {"nums": [2, 1, 5, 1, 3, 2], "k": 3},
            {"nums": [2, 3, 4, 1, 5], "k": 2},
        ],
        "hidden": [
            {"nums": [5], "k": 1},
            {"nums": [-1, -2, -3, -4], "k": 2},
            {"nums": [1, 4, 2, 10, 23, 3, 1, 0, 20], "k": 4},
            {"nums": [-5, 10, -5, 10, -5], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 5},
            {"nums": [10, -10, 10, -10], "k": 2},
            {"nums": [100, 200, 300, 400], "k": 1},
            {"nums": [0, 0, 0, 0], "k": 3},
            {"nums": [i for i in range(30)], "k": 5},
            {"nums": [-i for i in range(30)], "k": 4},
        ],
    },
    {
        "slug": "56-shortest-subarray-with-sum-at-least-k",
        "title": "Shortest Subarray with Sum at Least K",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Given an integer array `nums` and an integer `k`, return the length of the shortest non-empty subarray of `nums` with a sum of at least `k`.\n\n"
            "If there is no such subarray, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^5 <= nums[i] <= 10^5",
            "1 <= k <= 10^9"
        ],
        "hints": [
            "Maintain prefix sums.",
            "Use a monotonic deque storing prefix sum indices in increasing order.",
            "When current prefix sum minus front of deque >= k, record window length and pop front.",
            "Pop back while prefix sum at back >= current prefix sum to maintain monotonicity."
        ],
        "explanations": [
            "nums = [1], k = 1 -> length 1.",
            "nums = [1, 2], k = 4 -> return -1.",
            "nums = [2, -1, 2], k = 3 -> subarray [2, -1, 2] has length 3."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "shortestSubarray",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        q = deque()
        min_len = n + 1
        for i in range(n + 1):
            while q and prefix[i] - prefix[q[0]] >= k:
                min_len = min(min_len, i - q.popleft())
            while q and prefix[i] <= prefix[q[-1]]:
                q.pop()
            q.append(i)
        return min_len if min_len <= n else -1""",
        "java": """        int n = nums.length;
        long[] prefix = new long[n + 1];
        for (int i = 0; i < n; i++) prefix[i + 1] = prefix[i] + nums[i];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int minLen = n + 1;
        for (int i = 0; i <= n; i++) {
            while (!q.isEmpty() && prefix[i] - prefix[q.peekFirst()] >= k) {
                minLen = Math.min(minLen, i - q.pollFirst());
            }
            while (!q.isEmpty() && prefix[i] <= prefix[q.peekLast()]) {
                q.pollLast();
            }
            q.offerLast(i);
        }
        return minLen <= n ? minLen : -1;""",
        "visible": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2], "k": 4},
            {"nums": [2, -1, 2], "k": 3},
        ],
        "hidden": [
            {"nums": [84, -37, 32, 40, 95], "k": 167},
            {"nums": [17, 85, 93, -45, -21], "k": 150},
            {"nums": [-28, 81, -20, 28, -29], "k": 89},
            {"nums": [5, 5, 5, 5], "k": 10},
            {"nums": [1, 1, 1, 1, 1], "k": 3},
            {"nums": [-1, -2, -3], "k": 1},
            {"nums": [10, -5, 10], "k": 15},
            {"nums": [4, -1, 3, 2, -2, 5], "k": 7},
            {"nums": [100], "k": 101},
            {"nums": [100], "k": 100},
        ],
    },
    {
        "slug": "57-constrained-subsequence-sum-deque",
        "title": "Constrained Subsequence Sum Using Monotonic Deque",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "Given an integer array `nums` and an integer `k`, return the maximum sum of a non-empty subsequence of that array such that for every two consecutive integers in the subsequence, `nums[i]` and `nums[j]`, where `i < j`, the condition `j - i <= k` is satisfied."
        ),
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4"
        ],
        "hints": [
            "Let dp[i] be the maximum subsequence sum ending at index i.",
            "dp[i] = nums[i] + max(0, max(dp[j])) for j in [i - k, i - 1].",
            "Maintain the sliding window maximum of dp values using a monotonic decreasing deque."
        ],
        "explanations": [
            "nums = [10,2,-10,5,20], k = 2 -> subsequence [10, 2, 5, 20] has sum 37.",
            "nums = [-1,-2,-3], k = 1 -> subsequence [-1] has sum -1.",
            "nums = [10,-2,-10,-5,20], k = 2 -> subsequence [10, -2, -5, 20] has sum 23."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "constrainedSubsetSum",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(nums)
        dp = [0] * n
        q = deque()
        ans = nums[0]
        for i in range(n):
            if q and q[0] < i - k:
                q.popleft()
            max_prev = dp[q[0]] if q else 0
            dp[i] = nums[i] + max(0, max_prev)
            ans = max(ans, dp[i])
            while q and dp[q[-1]] <= dp[i]:
                q.pop()
            q.append(i)
        return ans""",
        "java": """        int n = nums.length;
        int[] dp = new int[n];
        ArrayDeque<Integer> q = new ArrayDeque<>();
        int ans = nums[0];
        for (int i = 0; i < n; i++) {
            if (!q.isEmpty() && q.peekFirst() < i - k) {
                q.pollFirst();
            }
            int maxPrev = !q.isEmpty() ? dp[q.peekFirst()] : 0;
            dp[i] = nums[i] + Math.max(0, maxPrev);
            ans = Math.max(ans, dp[i]);
            while (!q.isEmpty() && dp[q.peekLast()] <= dp[i]) {
                q.pollLast();
            }
            q.offerLast(i);
        }
        return ans;""",
        "visible": [
            {"nums": [10, 2, -10, 5, 20], "k": 2},
            {"nums": [-1, -2, -3], "k": 1},
            {"nums": [10, -2, -10, -5, 20], "k": 2},
        ],
        "hidden": [
            {"nums": [5], "k": 1},
            {"nums": [1, -5, 1, -5, 1], "k": 2},
            {"nums": [1, -1, 2, -2, 3, -3], "k": 3},
            {"nums": [-10, 10, -10, 10], "k": 1},
            {"nums": [-10, 10, -10, 10], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [-5, -4, -3, -2, -1], "k": 2},
            {"nums": [10, -100, 10, -100, 10], "k": 2},
            {"nums": [10, -100, 10, -100, 10], "k": 1},
            {"nums": [5, -1, -1, -1, 5], "k": 4},
        ],
    },
    {
        "slug": "58-maximum-subsequence-score-queue",
        "title": "Maximum Subsequence Score Using Priority Queue",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given two 0-indexed integer arrays `nums1` and `nums2` of equal length `n` and a positive integer `k`.\n\n"
            "You must choose a subsequence of indices from `nums1` of length `k` such that the score defined as:\n"
            "`(sum of nums1 elements in subsequence) * (minimum of nums2 elements in subsequence)`\n"
            "is maximized.\n\n"
            "Return the maximum possible score."
        ),
        "cons": [
            "n == nums1.length == nums2.length",
            "1 <= n <= 10^5",
            "0 <= nums1[i] <= 10^5",
            "1 <= nums2[i] <= 10^5",
            "1 <= k <= n"
        ],
        "hints": [
            "Sort pairs (nums2[i], nums1[i]) in descending order of nums2.",
            "Iterate through the sorted pairs. Each nums2[i] acts as the candidate minimum for the chosen subset.",
            "Maintain the k largest nums1 elements using a min-heap."
        ],
        "explanations": [
            "nums1 = [1,3,3,2], nums2 = [2,1,3,4], k = 3 -> indices 0, 2, 3 have nums1 sum = 1+3+2 = 6, min nums2 = min(2,3,4) = 2, score = 12.",
            "nums1 = [4,2,3,1,1], nums2 = [7,5,10,9,6], k = 1 -> score 3 * 10 = 30."
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "kind": "function",
        "method": "maxScore",
        "params": [("nums1", "int[]"), ("nums2", "int[]"), ("k", "int")],
        "ret": "long",
        "py": """        import heapq
        pairs = sorted(zip(nums2, nums1), reverse=True)
        pq = []
        cur_sum = 0
        max_score = 0
        for n2, n1 in pairs:
            heapq.heappush(pq, n1)
            cur_sum += n1
            if len(pq) > k:
                cur_sum -= heapq.heappop(pq)
            if len(pq) == k:
                max_score = max(max_score, cur_sum * n2)
        return max_score""",
        "java": """        int n = nums1.length;
        int[][] pairs = new int[n][2];
        for (int i = 0; i < n; i++) {
            pairs[i][0] = nums2[i];
            pairs[i][1] = nums1[i];
        }
        Arrays.sort(pairs, (a, b) -> Integer.compare(b[0], a[0]));
        PriorityQueue<Integer> pq = new PriorityQueue<>(k);
        long curSum = 0;
        long maxScore = 0;
        for (int[] p : pairs) {
            pq.offer(p[1]);
            curSum += p[1];
            if (pq.size() > k) {
                curSum -= pq.poll();
            }
            if (pq.size() == k) {
                maxScore = Math.max(maxScore, curSum * (long) p[0]);
            }
        }
        return maxScore;""",
        "visible": [
            {"nums1": [1, 3, 3, 2], "nums2": [2, 1, 3, 4], "k": 3},
            {"nums1": [4, 2, 3, 1, 1], "nums2": [7, 5, 10, 9, 6], "k": 1},
        ],
        "hidden": [
            {"nums1": [2, 1, 14, 12], "nums2": [11, 7, 13, 6], "k": 3},
            {"nums1": [5], "nums2": [5], "k": 1},
            {"nums1": [1, 2, 3], "nums2": [3, 2, 1], "k": 2},
            {"nums1": [10, 20, 30], "nums2": [5, 5, 5], "k": 2},
            {"nums1": [10, 10, 10], "nums2": [1, 2, 3], "k": 3},
            {"nums1": [100, 200], "nums2": [2, 1], "k": 1},
            {"nums1": [5, 10, 15, 20], "nums2": [4, 3, 2, 1], "k": 2},
            {"nums1": [1, 2, 3, 4, 5], "nums2": [5, 4, 3, 2, 1], "k": 3},
            {"nums1": [0, 0, 0], "nums2": [1, 2, 3], "k": 2},
            {"nums1": [10, 20, 30, 40], "nums2": [40, 30, 20, 10], "k": 4},
        ],
    },
    {
        "slug": "59-kth-largest-element-in-a-stream",
        "title": "Kth Largest Element in a Stream Design",
        "difficulty": "Easy",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Meta", "Google"],
        "desc": (
            "Design a class to find the `k`-th largest element in a stream. Note that it is the `k`-th largest element in the sorted order, not the `k`-th distinct element.\n\n"
            "Implement `KthLargest` class:\n"
            "- `KthLargest(int k, int[] nums)` Initializes the object with the integer `k` and the stream of integers `nums`.\n"
            "- `int add(int val)` Appends the integer `val` to the stream and returns the element representing the `k`-th largest element in the stream."
        ),
        "cons": [
            "1 <= k <= 10^4",
            "0 <= nums.length <= 10^4",
            "-10^4 <= nums[i] <= 10^4",
            "-10^4 <= val <= 10^4",
            "At most 10^4 calls will be made to add."
        ],
        "hints": [
            "Use a min-heap of fixed size k.",
            "The top of the min-heap always contains the k-th largest element."
        ],
        "explanations": [
            "k = 3, nums = [4, 5, 8, 2]. add(3) -> 4, add(5) -> 5, add(10) -> 5, add(9) -> 8, add(4) -> 8."
        ],
        "time": "O(log k) per add",
        "space": "O(k)",
        "kind": "design",
        "className": "KthLargest",
        "ctorParams": [("k", "int"), ("nums", "int[]")],
        "methods": [("add", [("val", "int")], "int")],
        "py_class": """import heapq
class KthLargest:
    def __init__(self, k: int, nums: List[int]) -> None:
        self.k = k
        self.heap = []
        for x in nums:
            self.add(x)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        return self.heap[0]
""",
        "java_class": """class KthLargest {
    private int k;
    private PriorityQueue<Integer> pq;

    public KthLargest(int k, int[] nums) {
        this.k = k;
        this.pq = new PriorityQueue<>(k);
        for (int x : nums) {
            add(x);
        }
    }

    public int add(int val) {
        pq.offer(val);
        if (pq.size() > k) {
            pq.poll();
        }
        return pq.peek();
    }
}
""",
        "visible": [
            {
                "ops": ["KthLargest", "add", "add", "add", "add", "add"],
                "args": [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]],
            },
            {
                "ops": ["KthLargest", "add", "add"],
                "args": [[1, []], [-3], [-2]],
            },
        ],
        "hidden": [
            {"ops": ["KthLargest", "add", "add", "add"], "args": [[1, [10]], [5], [15], [20]]},
            {"ops": ["KthLargest", "add", "add"], "args": [[2, [0]], [-1], [1]]},
            {"ops": ["KthLargest", "add", "add", "add", "add"], "args": [[2, [3, 2, 1]], [4], [5], [6], [7]]},
            {"ops": ["KthLargest", "add", "add"], "args": [[3, [1, 2, 3, 4, 5]], [6], [7]]},
            {"ops": ["KthLargest", "add", "add", "add"], "args": [[4, [7, 7, 7, 7]], [7], [7], [7]]},
            {"ops": ["KthLargest", "add", "add"], "args": [[1, [100]], [50], [150]]},
            {"ops": ["KthLargest", "add", "add", "add"], "args": [[3, [5, -1]], [2], [1], [0]]},
            {"ops": ["KthLargest", "add"], "args": [[1, [2]], [1]]},
            {"ops": ["KthLargest", "add", "add", "add"], "args": [[2, [-10, -20, -30]], [-5], [-2], [-1]]},
            {"ops": ["KthLargest", "add", "add"], "args": [[5, [1, 2, 3, 4]], [5], [6]]},
        ],
    },
    {
        "slug": "60-minimum-number-of-k-consecutive-bit-flips",
        "title": "Minimum Number of K Consecutive Bit Flips",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given a binary array `nums` and an integer `k`.\n\n"
            "A `k`-bit flip is choosing a contiguous subarray of length `k` from `nums` and simultaneously changing every `0` in the subarray to `1`, and every `1` to `0`.\n\n"
            "Return the minimum number of `k`-bit flips required so that there is no `0` in the array. If it is impossible, return `-1`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "nums[i] is either 0 or 1."
        ],
        "hints": [
            "Greedily flip whenever the current effective bit is 0.",
            "Use a queue of flip end-indices (or sliding window count) to track how many active flips cover the current position."
        ],
        "explanations": [
            "nums = [0,1,0], k = 1 -> flip at 0 and 2 -> 2 flips.",
            "nums = [1,1,0], k = 2 -> impossible, return -1.",
            "nums = [0,0,0,1,0,1,1,0], k = 3 -> 3 flips."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "minKBitFlips",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        from collections import deque
        q = deque()
        flips = 0
        for i, x in enumerate(nums):
            while q and q[0] <= i - k:
                q.popleft()
            if (x + len(q)) % 2 == 0:
                if i + k > len(nums):
                    return -1
                flips += 1
                q.append(i)
        return flips""",
        "java": """        ArrayDeque<Integer> q = new ArrayDeque<>();
        int flips = 0;
        int n = nums.length;
        for (int i = 0; i < n; i++) {
            while (!q.isEmpty() && q.peekFirst() <= i - k) {
                q.pollFirst();
            }
            if ((nums[i] + q.size()) % 2 == 0) {
                if (i + k > n) return -1;
                flips++;
                q.offerLast(i);
            }
        }
        return flips;""",
        "visible": [
            {"nums": [0, 1, 0], "k": 1},
            {"nums": [1, 1, 0], "k": 2},
            {"nums": [0, 0, 0, 1, 0, 1, 1, 0], "k": 3},
        ],
        "hidden": [
            {"nums": [0], "k": 1},
            {"nums": [1], "k": 1},
            {"nums": [0, 0], "k": 2},
            {"nums": [0, 1], "k": 2},
            {"nums": [1, 0, 1], "k": 2},
            {"nums": [0, 0, 0], "k": 2},
            {"nums": [1, 1, 1], "k": 3},
            {"nums": [0, 1, 0, 1], "k": 2},
            {"nums": [0, 0, 1, 0, 1, 0], "k": 3},
            {"nums": [1, 0, 0, 1, 0, 1, 0, 1, 1], "k": 4},
        ],
    },
    {
        "slug": "61-sliding-window-median-odd-even",
        "title": "Sliding Window Median Computation",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "The median is the middle value in an ordered integer list. If the size of the list is even, there is no middle value and the median is the mean of the two middle values.\n\n"
            "Given an integer array `nums` and an integer `k`, return an array of medians for each sliding window of size `k`."
        ),
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-2^31 <= nums[i] <= 2^31 - 1"
        ],
        "hints": [
            "Use two heaps (or bisect insort on small k) to maintain the balance of elements in each window of size k."
        ],
        "explanations": [
            "nums = [1,3,-1,-3,5,3,6,7], k = 3 -> [1.0, -1.0, -1.0, 3.0, 5.0, 6.0]."
        ],
        "time": "O(n * k)",
        "space": "O(k)",
        "compare": "float",
        "kind": "function",
        "method": "medianSlidingWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "double[]",
        "py": """        import bisect
        win = sorted(nums[:k])
        res = []
        is_odd = (k % 2 == 1)
        mid = k // 2
        for i in range(k, len(nums) + 1):
            if is_odd:
                res.append(float(win[mid]))
            else:
                res.append((win[mid - 1] + win[mid]) / 2.0)
            if i < len(nums):
                old = nums[i - k]
                idx = bisect.bisect_left(win, old)
                win.pop(idx)
                bisect.insort(win, nums[i])
        return res""",
        "java": """        int n = nums.length;
        double[] res = new double[n - k + 1];
        List<Double> win = new ArrayList<>();
        for (int i = 0; i < k; i++) win.add((double) nums[i]);
        Collections.sort(win);
        boolean isOdd = (k % 2 == 1);
        int mid = k / 2;
        for (int i = k; i <= n; i++) {
            if (isOdd) {
                res[i - k] = win.get(mid);
            } else {
                res[i - k] = (win.get(mid - 1) + win.get(mid)) / 2.0;
            }
            if (i < n) {
                double old = (double) nums[i - k];
                int idx = Collections.binarySearch(win, old);
                if (idx < 0) idx = -idx - 1;
                win.remove(idx);
                double incoming = (double) nums[i];
                int ins = Collections.binarySearch(win, incoming);
                if (ins < 0) ins = -ins - 1;
                win.add(ins, incoming);
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3},
            {"nums": [1, 2, 3, 4, 2, 3, 1, 4, 2], "k": 3},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2], "k": 2},
            {"nums": [5, 2, 8, 1, 9], "k": 2},
            {"nums": [5, 2, 8, 1, 9], "k": 4},
            {"nums": [1, 1, 1, 1], "k": 2},
            {"nums": [1, 1, 1, 1], "k": 3},
            {"nums": [-5, -10, -3, -8, -1], "k": 3},
            {"nums": [10, 20, 30, 40, 50], "k": 5},
            {"nums": [1, 3, 5, 7, 9, 2, 4, 6, 8], "k": 4},
            {"nums": [0, 0, 0, 0], "k": 1},
        ],
    },
    {
        "slug": "62-task-scheduler-minimum-idle-slots",
        "title": "Task Scheduler Minimum Idle Slots",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Meta", "Google", "Microsoft"],
        "desc": (
            "Given a characters array `tasks`, representing CPU tasks (from 'A' to 'Z'), and an integer `n` as cooling interval between identical tasks.\n\n"
            "Return the total number of idle intervals the CPU must spend to complete all tasks."
        ),
        "cons": [
            "1 <= tasks.length <= 10^4",
            "tasks[i] is uppercase English letter.",
            "0 <= n <= 100"
        ],
        "hints": [
            "Find the maximum frequency task count.",
            "Calculate idle slots = max(0, total_intervals - len(tasks))."
        ],
        "explanations": [
            "tasks = ['A','A','A','B','B','B'], n = 2: total time 8 (6 tasks + 2 idle) -> 2 idle slots.",
            "tasks = ['A','C','A','B','D','B'], n = 1: total time 6 (6 tasks + 0 idle) -> 0 idle slots."
        ],
        "time": "O(tasks.length)",
        "space": "O(1)",
        "kind": "function",
        "method": "minIdleSlots",
        "params": [("tasks", "char[]"), ("n", "int")],
        "ret": "int",
        "py": """        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for v in counts.values() if v == max_f)
        part_count = max_f - 1
        part_length = n - (max_count - 1)
        empty_slots = part_count * part_length
        available_tasks = len(tasks) - max_f * max_count
        idles = max(0, empty_slots - available_tasks)
        return idles""",
        "java": """        int[] count = new int[26];
        int maxF = 0;
        for (char c : tasks) {
            count[c - 'A']++;
            maxF = Math.max(maxF, count[c - 'A']);
        }
        int maxCount = 0;
        for (int v : count) {
            if (v == maxF) maxCount++;
        }
        int partCount = maxF - 1;
        int partLength = n - (maxCount - 1);
        int emptySlots = partCount * partLength;
        int availableTasks = tasks.length - maxF * maxCount;
        int idles = Math.max(0, emptySlots - availableTasks);
        return idles;""",
        "visible": [
            {"tasks": ["A", "A", "A", "B", "B", "B"], "n": 2},
            {"tasks": ["A", "C", "A", "B", "D", "B"], "n": 1},
        ],
        "hidden": [
            {"tasks": ["A"], "n": 2},
            {"tasks": ["A", "A", "A"], "n": 2},
            {"tasks": ["A", "B", "C"], "n": 2},
            {"tasks": ["A", "A", "A", "B", "B", "C"], "n": 2},
            {"tasks": ["A", "A", "A", "A", "B", "C", "D", "E"], "n": 2},
            {"tasks": ["A", "B", "A", "B"], "n": 0},
            {"tasks": ["A", "A", "B", "B", "C", "C", "D", "D"], "n": 2},
            {"tasks": ["A", "A", "A", "B", "B", "B", "C", "C", "C", "D", "D", "E"], "n": 2},
            {"tasks": ["Z", "Z", "Z", "Z"], "n": 3},
            {"tasks": ["A", "B", "C", "D", "E", "F"], "n": 5},
        ],
    },
    {
        "slug": "63-course-schedule-kahn-bfs",
        "title": "Course Schedule Feasibility Kahn Queue BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`.\n\n"
            "You are given an array `prerequisites` where `prerequisites[i] = [a_i, b_i]` indicates that you must take course `b_i` first if you want to take course `a_i`.\n\n"
            "Return `true` if you can finish all courses. Otherwise, return `false`."
        ),
        "cons": [
            "1 <= numCourses <= 2000",
            "0 <= prerequisites.length <= 5000",
            "prerequisites[i].length == 2",
            "0 <= a_i, b_i < numCourses",
            "All prerequisite pairs are unique."
        ],
        "hints": [
            "Build an in-degree array and an adjacency list.",
            "Use a queue initialized with all courses having in-degree 0.",
            "Whenever a course is completed, decrement in-degree of its dependent courses; if 0, push to queue."
        ],
        "explanations": [
            "numCourses = 2, prerequisites = [[1,0]] -> Take 0 then 1 -> true.",
            "numCourses = 2, prerequisites = [[1,0],[0,1]] -> Cycle exists -> false."
        ],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "kind": "function",
        "method": "canFinish",
        "params": [("numCourses", "int"), ("prerequisites", "int[][]")],
        "ret": "boolean",
        "py": """        from collections import deque, defaultdict
        in_degree = [0] * numCourses
        graph = defaultdict(list)
        for dest, src in prerequisites:
            graph[src].append(dest)
            in_degree[dest] += 1
        q = deque([i for i in range(numCourses) if in_degree[i] == 0])
        count = 0
        while q:
            node = q.popleft()
            count += 1
            for nxt in graph[node]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    q.append(nxt)
        return count == numCourses""",
        "java": """        int[] inDegree = new int[numCourses];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] p : prerequisites) {
            graph.get(p[1]).add(p[0]);
            inDegree[p[0]]++;
        }
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        int count = 0;
        while (!q.isEmpty()) {
            int node = q.poll();
            count++;
            for (int nxt : graph.get(node)) {
                if (--inDegree[nxt] == 0) {
                    q.offer(nxt);
                }
            }
        }
        return count == numCourses;""",
        "visible": [
            {"numCourses": 2, "prerequisites": [[1, 0]]},
            {"numCourses": 2, "prerequisites": [[1, 0], [0, 1]]},
        ],
        "hidden": [
            {"numCourses": 1, "prerequisites": []},
            {"numCourses": 3, "prerequisites": [[0, 1], [0, 2], [1, 2]]},
            {"numCourses": 3, "prerequisites": [[1, 0], [2, 1], [0, 2]]},
            {"numCourses": 4, "prerequisites": [[1, 0], [2, 0], [3, 1], [3, 2]]},
            {"numCourses": 5, "prerequisites": [[1, 0], [2, 1], [3, 2], [4, 3]]},
            {"numCourses": 4, "prerequisites": [[0, 1], [2, 3], [1, 2], [3, 0]]},
            {"numCourses": 4, "prerequisites": [[2, 0], [1, 0], [3, 1], [3, 2], [1, 3]]},
            {"numCourses": 5, "prerequisites": []},
            {"numCourses": 6, "prerequisites": [[3, 0], [3, 1], [4, 1], [4, 2], [5, 3], [5, 4]]},
            {"numCourses": 3, "prerequisites": [[1, 0]]},
        ],
    },
    {
        "slug": "64-course-schedule-ii-order",
        "title": "Course Schedule II Topological Order Kahn BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "There are a total of `numCourses` courses you have to take, labeled from `0` to `numCourses - 1`.\n\n"
            "You are given an array `prerequisites` where `prerequisites[i] = [a_i, b_i]` indicates that you must take course `b_i` first if you want to take course `a_i`.\n\n"
            "Return the ordering of courses you should take to finish all courses. If there are many valid answers, return the lexicographically smallest ordering (i.e. at any step, choose the available course with smallest index). If it is impossible to finish all courses, return an empty array."
        ),
        "cons": [
            "1 <= numCourses <= 2000",
            "0 <= prerequisites.length <= numCourses * (numCourses - 1)",
            "prerequisites[i].length == 2",
            "0 <= a_i, b_i < numCourses",
            "a_i != b_i",
            "All pairs [a_i, b_i] are distinct."
        ],
        "hints": [
            "Use Kahn's algorithm with a min-heap instead of a standard queue to guarantee deterministic lexicographically smallest ordering."
        ],
        "explanations": [
            "numCourses = 2, prerequisites = [[1,0]] -> [0, 1].",
            "numCourses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]] -> [0, 1, 2, 3].",
            "numCourses = 1, prerequisites = [] -> [0]."
        ],
        "time": "O(V log V + E)",
        "space": "O(V + E)",
        "kind": "function",
        "method": "findOrder",
        "params": [("numCourses", "int"), ("prerequisites", "int[][]")],
        "ret": "int[]",
        "py": """        import heapq
        from collections import defaultdict
        in_degree = [0] * numCourses
        graph = defaultdict(list)
        for dest, src in prerequisites:
            graph[src].append(dest)
            in_degree[dest] += 1
        pq = [i for i in range(numCourses) if in_degree[i] == 0]
        heapq.heapify(pq)
        order = []
        while pq:
            node = heapq.heappop(pq)
            order.append(node)
            for nxt in graph[node]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    heapq.heappush(pq, nxt)
        return order if len(order) == numCourses else []""",
        "java": """        int[] inDegree = new int[numCourses];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < numCourses; i++) graph.add(new ArrayList<>());
        for (int[] p : prerequisites) {
            graph.get(p[1]).add(p[0]);
            inDegree[p[0]]++;
        }
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        for (int i = 0; i < numCourses; i++) {
            if (inDegree[i] == 0) pq.offer(i);
        }
        int[] order = new int[numCourses];
        int idx = 0;
        while (!pq.isEmpty()) {
            int node = pq.poll();
            order[idx++] = node;
            for (int nxt : graph.get(node)) {
                if (--inDegree[nxt] == 0) {
                    pq.offer(nxt);
                }
            }
        }
        return idx == numCourses ? order : new int[0];""",
        "visible": [
            {"numCourses": 2, "prerequisites": [[1, 0]]},
            {"numCourses": 4, "prerequisites": [[1, 0], [2, 0], [3, 1], [3, 2]]},
            {"numCourses": 1, "prerequisites": []},
        ],
        "hidden": [
            {"numCourses": 2, "prerequisites": [[1, 0], [0, 1]]},
            {"numCourses": 3, "prerequisites": [[0, 2], [1, 2], [2, 0]]},
            {"numCourses": 3, "prerequisites": [[1, 0], [2, 1]]},
            {"numCourses": 3, "prerequisites": [[0, 1], [0, 2]]},
            {"numCourses": 4, "prerequisites": [[3, 0], [0, 1]]},
            {"numCourses": 5, "prerequisites": [[1, 4], [2, 4], [3, 1], [3, 2]]},
            {"numCourses": 4, "prerequisites": [[1, 0], [2, 0], [3, 1], [3, 2], [0, 3]]},
            {"numCourses": 6, "prerequisites": [[1, 0], [2, 0], [3, 1], [4, 2], [5, 3], [5, 4]]},
            {"numCourses": 4, "prerequisites": []},
            {"numCourses": 3, "prerequisites": [[2, 1], [1, 0]]},
        ],
    },
    {
        "slug": "65-all-paths-from-source-to-target-bfs",
        "title": "All Paths From Source to Target BFS Queue",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Given a directed acyclic graph (DAG) of `n` nodes labeled from `0` to `n - 1`, find all possible paths from node `0` to node `n - 1` and return them in any order.\n\n"
            "The graph is given as follows: `graph[i]` is a list of all nodes you can visit from node `i` (i.e., there is a directed edge from node `i` to node `graph[i][j]`)."
        ),
        "cons": [
            "n == graph.length",
            "2 <= n <= 15",
            "0 <= graph[i][j] < n",
            "graph[i][j] != i (no self-loops)",
            "All elements of graph[i] are unique.",
            "The input graph is guaranteed to be a DAG."
        ],
        "hints": [
            "Use BFS with a queue of paths.",
            "Start the queue with [[0]]. Pop a path, explore outgoing edges, and append extended paths."
        ],
        "explanations": [
            "graph = [[1,2],[3],[3],[]] -> paths [[0,1,3],[0,2,3]].",
            "graph = [[4,3,1],[3,2,4],[3],[4],[]] -> paths [[0,4],[0,3,4],[0,1,3,4],[0,1,2,3,4],[0,1,4]]."
        ],
        "time": "O(2^n * n)",
        "space": "O(2^n * n)",
        "compare": "sortedDeep",
        "kind": "function",
        "method": "allPathsSourceTarget",
        "params": [("graph", "int[][]")],
        "ret": "List<List<Integer>>",
        "py": """        from collections import deque
        n = len(graph)
        res = []
        q = deque([[0]])
        while q:
            path = q.popleft()
            node = path[-1]
            if node == n - 1:
                res.append(path)
            else:
                for nxt in graph[node]:
                    q.append(path + [nxt])
        return res""",
        "java": """        int n = graph.length;
        List<List<Integer>> res = new ArrayList<>();
        Queue<List<Integer>> q = new ArrayDeque<>();
        q.offer(Collections.singletonList(0));
        while (!q.isEmpty()) {
            List<Integer> path = q.poll();
            int node = path.get(path.size() - 1);
            if (node == n - 1) {
                res.add(path);
            } else {
                for (int nxt : graph[node]) {
                    List<Integer> nxtPath = new ArrayList<>(path);
                    nxtPath.add(nxt);
                    q.offer(nxtPath);
                }
            }
        }
        return res;""",
        "visible": [
            {"graph": [[1, 2], [3], [3], []]},
            {"graph": [[4, 3, 1], [3, 2, 4], [3], [4], []]},
        ],
        "hidden": [
            {"graph": [[1], []]},
            {"graph": [[1, 2, 3], [2, 3], [3], []]},
            {"graph": [[1, 3], [2], [3], []]},
            {"graph": [[1, 2], [3], [3], [4], []]},
            {"graph": [[2], [2], []]},
            {"graph": [[1, 4], [2, 3, 4], [3], [4], []]},
            {"graph": [[1, 2, 3], [], [], []]},
            {"graph": [[1], [2], [3], [4], []]},
            {"graph": [[1, 2, 3, 4], [2, 3, 4], [3, 4], [4], []]},
            {"graph": [[1, 2], [2], []]},
        ],
    },
    {
        "slug": "66-shortest-path-with-alternating-colors",
        "title": "Shortest Path with Alternating Edge Colors",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given an integer `n`, the number of nodes in a directed graph where the nodes are labeled from `0` to `n - 1`. Each edge is red or blue in this graph, and there could be self-edges and parallel edges.\n\n"
            "You are given two arrays `redEdges` and `blueEdges` where:\n"
            "- `redEdges[i] = [a_i, b_i]` indicates a red directed edge from `a_i` to `b_i`.\n"
            "- `blueEdges[j] = [u_j, v_j]` indicates a blue directed edge from `u_j` to `v_j`.\n\n"
            "Return an array `answer` of length `n`, where each `answer[x]` is the length of the shortest path from node `0` to node `x` such that the edge colors alternate along the path, or `-1` if no such path exists."
        ),
        "cons": [
            "1 <= n <= 100",
            "0 <= redEdges.length, blueEdges.length <= 400",
            "redEdges[i].length == blueEdges[j].length == 2",
            "0 <= a_i, b_i, u_j, v_j < n"
        ],
        "hints": [
            "Represent state as (node, last_color_used).",
            "Run BFS starting with both (0, red) and (0, blue) at distance 0.",
            "From last color red, only explore blue edges, and vice-versa."
        ],
        "explanations": [
            "n = 3, redEdges = [[0,1],[1,2]], blueEdges = [] -> node 2 cannot be reached alternating -> [0, 1, -1].",
            "n = 3, redEdges = [[0,1]], blueEdges = [[2,1]] -> [0, 1, -1]."
        ],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "kind": "function",
        "method": "shortestAlternatingPaths",
        "params": [("n", "int"), ("redEdges", "int[][]"), ("blueEdges", "int[][]")],
        "ret": "int[]",
        "py": """        from collections import deque, defaultdict
        red = defaultdict(list)
        blue = defaultdict(list)
        for u, v in redEdges:
            red[u].append(v)
        for u, v in blueEdges:
            blue[u].append(v)

        ans = [-1] * n
        # 0: red, 1: blue
        seen = set([(0, 0), (0, 1)])
        q = deque([(0, 0, 0), (0, 1, 0)])
        while q:
            node, color, d = q.popleft()
            if ans[node] == -1:
                ans[node] = d
            nxt_color = 1 - color
            nbrs = blue[node] if nxt_color == 1 else red[node]
            for nxt in nbrs:
                if (nxt, nxt_color) not in seen:
                    seen.add((nxt, nxt_color))
                    q.append((nxt, nxt_color, d + 1))
        return ans""",
        "java": """        List<List<Integer>> red = new ArrayList<>();
        List<List<Integer>> blue = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            red.add(new ArrayList<>());
            blue.add(new ArrayList<>());
        }
        for (int[] e : redEdges) red.get(e[0]).add(e[1]);
        for (int[] e : blueEdges) blue.get(e[0]).add(e[1]);

        int[] ans = new int[n];
        Arrays.fill(ans, -1);
        boolean[][] seen = new boolean[n][2];
        Queue<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{0, 0, 0});
        q.offer(new int[]{0, 1, 0});
        seen[0][0] = true;
        seen[0][1] = true;

        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int node = cur[0], color = cur[1], d = cur[2];
            if (ans[node] == -1) ans[node] = d;
            int nxtColor = 1 - color;
            List<Integer> nbrs = nxtColor == 1 ? blue.get(node) : red.get(node);
            for (int nxt : nbrs) {
                if (!seen[nxt][nxtColor]) {
                    seen[nxt][nxtColor] = true;
                    q.offer(new int[]{nxt, nxtColor, d + 1});
                }
            }
        }
        return ans;""",
        "visible": [
            {"n": 3, "redEdges": [[0, 1], [1, 2]], "blueEdges": []},
            {"n": 3, "redEdges": [[0, 1]], "blueEdges": [[2, 1]]},
        ],
        "hidden": [
            {"n": 3, "redEdges": [[1, 0]], "blueEdges": [[2, 1]]},
            {"n": 3, "redEdges": [[0, 1]], "blueEdges": [[1, 2]]},
            {"n": 3, "redEdges": [[0, 1], [0, 2]], "blueEdges": [[1, 0]]},
            {"n": 1, "redEdges": [], "blueEdges": []},
            {"n": 2, "redEdges": [[0, 1]], "blueEdges": [[1, 0]]},
            {"n": 4, "redEdges": [[0, 1], [2, 3]], "blueEdges": [[1, 2]]},
            {"n": 5, "redEdges": [[0, 1], [1, 2], [2, 3], [3, 4]], "blueEdges": [[1, 2], [2, 3], [3, 1]]},
            {"n": 3, "redEdges": [[0, 0], [0, 1]], "blueEdges": [[1, 2], [1, 1]]},
            {"n": 4, "redEdges": [[1, 2], [2, 3]], "blueEdges": [[0, 1], [2, 3]]},
            {"n": 2, "redEdges": [[0, 1]], "blueEdges": []},
        ],
    },
    {
        "slug": "67-minimum-cost-to-make-at-least-one-valid-path",
        "title": "Minimum Cost to Make at Least One Valid Path 0-1 BFS",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "Given an `m x n` grid. Each cell `(r, c)` has a sign pointing to the next cell:\n"
            "- `1` points to the cell to the right `(r, c + 1)`\n"
            "- `2` points to the cell to the left `(r, c - 1)`\n"
            "- `3` points to the cell below `(r + 1, c)`\n"
            "- `4` points to the cell above `(r - 1, c)`\n\n"
            "You start at `(0, 0)` and want to reach `(m - 1, n - 1)`. In each step, you can modify the sign to point to any other valid direction with cost `1`.\n\n"
            "Return the minimum cost to make at least one valid path from `(0, 0)` to `(m - 1, n - 1)`."
        ),
        "cons": [
            "m == grid.length",
            "n == grid[i].length",
            "1 <= m, n <= 100",
            "1 <= grid[i][j] <= 4"
        ],
        "hints": [
            "Use 0-1 BFS with a deque: moving in the existing direction costs 0 (push to front), changing direction costs 1 (push to back)."
        ],
        "explanations": [
            "grid = [[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] -> min cost is 3.",
            "grid = [[1,1,3],[3,2,2],[1,1,4]] -> min cost is 0."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "minCost",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(grid), len(grid[0])
        dist = [[float('inf')] * n for _ in range(m)]
        dist[0][0] = 0
        q = deque([(0, 0, 0)])
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # 1: right, 2: left, 3: down, 4: up
        while q:
            r, c, d = q.popleft()
            if r == m - 1 and c == n - 1:
                return d
            if d > dist[r][c]:
                continue
            sign = grid[r][c]
            for idx, (dr, dc) in enumerate(dirs, start=1):
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    cost = 0 if sign == idx else 1
                    if dist[r][c] + cost < dist[nr][nc]:
                        dist[nr][nc] = dist[r][c] + cost
                        if cost == 0:
                            q.appendleft((nr, nc, dist[nr][nc]))
                        else:
                            q.append((nr, nc, dist[nr][nc]))
        return dist[m - 1][n - 1]""",
        "java": """        int m = grid.length, n = grid[0].length;
        int[][] dist = new int[m][n];
        for (int[] row : dist) Arrays.fill(row, Integer.MAX_VALUE);
        dist[0][0] = 0;
        ArrayDeque<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{0, 0, 0});
        int[][] dirs = {{0, 1}, {0, -1}, {1, 0}, {-1, 0}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], d = cur[2];
            if (r == m - 1 && c == n - 1) return d;
            if (d > dist[r][c]) continue;
            int sign = grid[r][c];
            for (int i = 0; i < 4; i++) {
                int nr = r + dirs[i][0], nc = c + dirs[i][1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                    int cost = (sign == i + 1) ? 0 : 1;
                    if (dist[r][c] + cost < dist[nr][nc]) {
                        dist[nr][nc] = dist[r][c] + cost;
                        if (cost == 0) {
                            q.offerFirst(new int[]{nr, nc, dist[nr][nc]});
                        } else {
                            q.offerLast(new int[]{nr, nc, dist[nr][nc]});
                        }
                    }
                }
            }
        }
        return dist[m - 1][n - 1];""",
        "visible": [
            {"grid": [[1, 1, 1, 1], [2, 2, 2, 2], [1, 1, 1, 1], [2, 2, 2, 2]]},
            {"grid": [[1, 1, 3], [3, 2, 2], [1, 1, 4]]},
        ],
        "hidden": [
            {"grid": [[1, 2], [4, 3]]},
            {"grid": [[2, 2, 2], [2, 2, 2]]},
            {"grid": [[4]]},
            {"grid": [[1, 1], [1, 1]]},
            {"grid": [[3, 3], [3, 3]]},
            {"grid": [[1, 3], [2, 3], [4, 1]]},
            {"grid": [[1, 1, 1], [3, 3, 3], [1, 1, 1]]},
            {"grid": [[1, 2, 3, 4], [4, 3, 2, 1]]},
            {"grid": [[1, 3, 1], [1, 3, 1], [1, 1, 1]]},
            {"grid": [[3, 1], [1, 1], [1, 3]]},
        ],
    },
    {
        "slug": "68-trapping-rain-water-2d",
        "title": "Trapping Rain Water II Heightmap Volume",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Given an `m x n` integer matrix `heightMap` representing the height of each unit cell in a 2D elevation map, return the volume of water it can trap after raining."
        ),
        "cons": [
            "m == heightMap.length",
            "n == heightMap[i].length",
            "1 <= m, n <= 200",
            "0 <= heightMap[i][j] <= 2 * 10^4"
        ],
        "hints": [
            "Push all boundary cells into a min-priority queue.",
            "Continually extract the cell with the lowest height, explore its unvisited neighbors, and collect trapped water equal to max(0, boundary_height - neighbor_height)."
        ],
        "explanations": [
            "heightMap = [[1,4,3,1,3,2],[3,2,1,3,2,4],[2,3,3,2,3,1]] -> water trapped is 4.",
            "heightMap = [[3,3,3,3,3],[3,2,2,2,3],[3,2,1,2,3],[3,2,2,2,3],[3,3,3,3,3]] -> water trapped is 10."
        ],
        "time": "O(m * n log(m * n))",
        "space": "O(m * n)",
        "kind": "function",
        "method": "trapRainWater",
        "params": [("heightMap", "int[][]")],
        "ret": "int",
        "py": """        import heapq
        m, n = len(heightMap), len(heightMap[0])
        if m < 3 or n < 3:
            return 0
        visited = [[False] * n for _ in range(m)]
        pq = []
        for r in range(m):
            for c in (0, n - 1):
                heapq.heappush(pq, (heightMap[r][c], r, c))
                visited[r][c] = True
        for c in range(1, n - 1):
            for r in (0, m - 1):
                heapq.heappush(pq, (heightMap[r][c], r, c))
                visited[r][c] = True
        water = 0
        while pq:
            h, r, c = heapq.heappop(pq)
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    water += max(0, h - heightMap[nr][nc])
                    heapq.heappush(pq, (max(h, heightMap[nr][nc]), nr, nc))
        return water""",
        "java": """        int m = heightMap.length, n = heightMap[0].length;
        if (m < 3 || n < 3) return 0;
        boolean[][] visited = new boolean[m][n];
        PriorityQueue<int[]> pq = new PriorityQueue<>(Comparator.comparingInt(a -> a[0]));
        for (int r = 0; r < m; r++) {
            pq.offer(new int[]{heightMap[r][0], r, 0});
            pq.offer(new int[]{heightMap[r][n - 1], r, n - 1});
            visited[r][0] = true;
            visited[r][n - 1] = true;
        }
        for (int c = 1; c < n - 1; c++) {
            pq.offer(new int[]{heightMap[0][c], 0, c});
            pq.offer(new int[]{heightMap[m - 1][c], m - 1, c});
            visited[0][c] = true;
            visited[m - 1][c] = true;
        }
        int water = 0;
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!pq.isEmpty()) {
            int[] cur = pq.poll();
            int h = cur[0], r = cur[1], c = cur[2];
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && !visited[nr][nc]) {
                    visited[nr][nc] = true;
                    water += Math.max(0, h - heightMap[nr][nc]);
                    pq.offer(new int[]{Math.max(h, heightMap[nr][nc]), nr, nc});
                }
            }
        }
        return water;""",
        "visible": [
            {
                "heightMap": [
                    [1, 4, 3, 1, 3, 2],
                    [3, 2, 1, 3, 2, 4],
                    [2, 3, 3, 2, 3, 1],
                ]
            },
            {
                "heightMap": [
                    [3, 3, 3, 3, 3],
                    [3, 2, 2, 2, 3],
                    [3, 2, 1, 2, 3],
                    [3, 2, 2, 2, 3],
                    [3, 3, 3, 3, 3],
                ]
            },
        ],
        "hidden": [
            {"heightMap": [[1, 2], [3, 4]]},
            {"heightMap": [[5, 5, 5], [5, 1, 5], [5, 5, 5]]},
            {"heightMap": [[5, 5, 5], [5, 5, 5], [5, 5, 5]]},
            {"heightMap": [[10, 10, 10, 10], [10, 2, 3, 10], [10, 10, 10, 10]]},
            {"heightMap": [[9, 9, 9, 9], [9, 0, 0, 9], [9, 9, 9, 9]]},
            {"heightMap": [[1, 1, 1], [1, 2, 1], [1, 1, 1]]},
            {"heightMap": [[12, 13, 1, 12], [13, 4, 13, 12], [13, 8, 10, 12], [12, 13, 12, 12], [13, 13, 13, 13]]},
            {"heightMap": [[2, 2, 2], [2, 1, 2], [2, 2, 2]]},
            {"heightMap": [[5, 8, 7, 7], [5, 2, 1, 5], [7, 1, 7, 1], [8, 9, 6, 9], [9, 8, 9, 9]]},
            {"heightMap": [[1]]},
        ],
    },
    {
        "slug": "69-minimum-jumps-to-reach-home",
        "title": "Minimum Jumps to Reach Home BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "A certain bug's home is on the x-axis at position `x`. Help them get there from position `0`.\n\n"
            "The bug jumps according to the following rules:\n"
            "- It can jump exactly `a` positions forward (to the right).\n"
            "- It can jump exactly `b` positions backward (to the left).\n"
            "- It cannot jump backward twice in a row.\n"
            "- It cannot jump to any `forbidden` positions.\n\n"
            "The bug may jump past its home, but cannot jump to negative positions.\n\n"
            "Return the minimum number of jumps needed for the bug to reach home. If there is no possible sequence of jumps, return `-1`."
        ),
        "cons": [
            "1 <= forbidden.length <= 1000",
            "1 <= a, b, forbidden[i] <= 2000",
            "0 <= x <= 2000",
            "All elements in forbidden are distinct.",
            "Position x is not forbidden."
        ],
        "hints": [
            "The maximum coordinate the bug needs to visit is bounded by max(forbidden) + a + b + x (around 6000).",
            "State is (position, can_jump_backward)."
        ],
        "explanations": [
            "forbidden = [14, 4, 18, 1, 15], a = 3, b = 15, x = 9 -> 3 jumps: 0 -> 3 -> 6 -> 9.",
            "forbidden = [8, 3, 16, 6, 12, 20], a = 15, b = 13, x = 11 -> return -1."
        ],
        "time": "O(max_limit)",
        "space": "O(max_limit)",
        "kind": "function",
        "method": "minimumJumps",
        "params": [("forbidden", "int[]"), ("a", "int"), ("b", "int"), ("x", "int")],
        "ret": "int",
        "py": """        from collections import deque
        blocked = set(forbidden)
        limit = max(max(forbidden) + a + b, x + b) + 500
        q = deque([(0, 0, False)])  # pos, steps, jumped_back
        seen = set([(0, False)])
        while q:
            pos, steps, back = q.popleft()
            if pos == x:
                return steps
            # Jump forward
            fwd = pos + a
            if fwd <= limit and fwd not in blocked and (fwd, False) not in seen:
                seen.add((fwd, False))
                q.append((fwd, steps + 1, False))
            # Jump backward
            if not back:
                bwd = pos - b
                if bwd >= 0 and bwd not in blocked and (bwd, True) not in seen:
                    seen.add((bwd, True))
                    q.append((bwd, steps + 1, True))
        return -1""",
        "java": """        Set<Integer> blocked = new HashSet<>();
        int maxF = 0;
        for (int v : forbidden) {
            blocked.add(v);
            maxF = Math.max(maxF, v);
        }
        int limit = Math.max(maxF + a + b, x + b) + 500;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[limit + 1][2];
        q.offer(new int[]{0, 0, 0});
        seen[0][0] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int pos = cur[0], steps = cur[1], back = cur[2];
            if (pos == x) return steps;
            int fwd = pos + a;
            if (fwd <= limit && !blocked.contains(fwd) && !seen[fwd][0]) {
                seen[fwd][0] = true;
                q.offer(new int[]{fwd, steps + 1, 0});
            }
            if (back == 0) {
                int bwd = pos - b;
                if (bwd >= 0 && !blocked.contains(bwd) && !seen[bwd][1]) {
                    seen[bwd][1] = true;
                    q.offer(new int[]{bwd, steps + 1, 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {"forbidden": [14, 4, 18, 1, 15], "a": 3, "b": 15, "x": 9},
            {"forbidden": [8, 3, 16, 6, 12, 20], "a": 15, "b": 13, "x": 11},
        ],
        "hidden": [
            {"forbidden": [1, 6, 2, 14, 5, 17, 4], "a": 16, "b": 9, "x": 7},
            {"forbidden": [1998], "a": 1999, "b": 2000, "x": 2000},
            {"forbidden": [1], "a": 2, "b": 1, "x": 3},
            {"forbidden": [2], "a": 3, "b": 1, "x": 0},
            {"forbidden": [5], "a": 2, "b": 3, "x": 4},
            {"forbidden": [10, 20], "a": 5, "b": 3, "x": 15},
            {"forbidden": [4, 7], "a": 2, "b": 1, "x": 6},
            {"forbidden": [13, 15], "a": 7, "b": 6, "x": 14},
            {"forbidden": [3, 5], "a": 4, "b": 2, "x": 8},
            {"forbidden": [100], "a": 10, "b": 5, "x": 50},
        ],
    },
    {
        "slug": "70-open-lock-with-avoidance",
        "title": "Three-Wheel Circular Combination Lock",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Meta", "Google"],
        "desc": (
            "You have a 3-wheel combination lock where each wheel has digits `0` to `9` arranged circularly.\n\n"
            "Given `start = [d1, d2, d3]` and `target = [t1, t2, t3]`, and a list of `forbidden` combinations, return the minimum number of turns to reach `target` from `start` without ever landing on any forbidden combination.\n\n"
            "If it is impossible, return `-1`."
        ),
        "cons": [
            "start.length == 3",
            "target.length == 3",
            "0 <= d_i, t_i <= 9",
            "0 <= forbidden.length <= 100",
            "forbidden[i].length == 3"
        ],
        "hints": [
            "Use BFS. Each of the 3 dials can be turned +1 or -1 modulo 10 (6 neighbors per state)."
        ],
        "explanations": [
            "start = [0,0,0], target = [0,0,2], forbidden = [[0,0,1]] -> turn other dials or wrap around: [0,0,0] -> [0,0,9] -> [0,0,8] -> ... -> [0,0,2] takes 8 turns."
        ],
        "time": "O(10^3 * 6) = O(1)",
        "space": "O(10^3) = O(1)",
        "kind": "function",
        "method": "minMovesToTargetLock",
        "params": [("start", "int[]"), ("target", "int[]"), ("forbidden", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        start_t = tuple(start)
        target_t = tuple(target)
        blocked = {tuple(f) for f in forbidden}
        if start_t in blocked or target_t in blocked:
            return -1
        if start_t == target_t:
            return 0
        q = deque([(start_t, 0)])
        seen = {start_t}
        while q:
            cur, d = q.popleft()
            if cur == target_t:
                return d
            for i in range(3):
                digit = cur[i]
                for delta in (-1, 1):
                    nxt_digit = (digit + delta) % 10
                    nxt = list(cur)
                    nxt[i] = nxt_digit
                    nxt_t = tuple(nxt)
                    if nxt_t not in blocked and nxt_t not in seen:
                        seen.add(nxt_t)
                        q.append((nxt_t, d + 1))
        return -1""",
        "java": """        int sVal = start[0] * 100 + start[1] * 10 + start[2];
        int tVal = target[0] * 100 + target[1] * 10 + target[2];
        boolean[] blocked = new boolean[1000];
        for (int[] f : forbidden) {
            blocked[f[0] * 100 + f[1] * 10 + f[2]] = true;
        }
        if (blocked[sVal] || blocked[tVal]) return -1;
        if (sVal == tVal) return 0;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[] seen = new boolean[1000];
        q.offer(new int[]{sVal, 0});
        seen[sVal] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int v = cur[0], d = cur[1];
            if (v == tVal) return d;
            int d0 = v / 100, d1 = (v / 10) % 10, d2 = v % 10;
            int[] digits = {d0, d1, d2};
            for (int i = 0; i < 3; i++) {
                int orig = digits[i];
                for (int delta : new int[]{-1, 1}) {
                    digits[i] = (orig + delta + 10) % 10;
                    int nxtVal = digits[0] * 100 + digits[1] * 10 + digits[2];
                    if (!blocked[nxtVal] && !seen[nxtVal]) {
                        seen[nxtVal] = true;
                        q.offer(new int[]{nxtVal, d + 1});
                    }
                }
                digits[i] = orig;
            }
        }
        return -1;""",
        "visible": [
            {"start": [0, 0, 0], "target": [0, 0, 2], "forbidden": [[0, 0, 1]]},
            {"start": [0, 0, 0], "target": [1, 1, 1], "forbidden": []},
        ],
        "hidden": [
            {"start": [1, 2, 3], "target": [1, 2, 3], "forbidden": []},
            {"start": [0, 0, 0], "target": [0, 0, 0], "forbidden": [[0, 0, 0]]},
            {"start": [0, 0, 0], "target": [9, 9, 9], "forbidden": []},
            {"start": [5, 5, 5], "target": [4, 5, 6], "forbidden": [[4, 5, 5], [5, 5, 6]]},
            {"start": [1, 2, 3], "target": [3, 2, 1], "forbidden": [[2, 2, 2]]},
            {"start": [0, 0, 0], "target": [5, 5, 5], "forbidden": []},
            {"start": [0, 0, 0], "target": [0, 5, 0], "forbidden": [[0, 1, 0], [0, 9, 0]]},
            {"start": [1, 1, 1], "target": [2, 2, 2], "forbidden": []},
            {"start": [9, 0, 1], "target": [1, 0, 9], "forbidden": []},
            {"start": [0, 0, 0], "target": [1, 0, 0], "forbidden": [[1, 0, 0]]},
        ],
    },
    {
        "slug": "71-reorganize-digits-no-adjacent-equal",
        "title": "Reorganize Digits Without Adjacent Duplicates",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "Given an array of single-digit integers `digits`, determine whether it is possible to rearrange the digits such that no two adjacent digits are equal.\n\n"
            "Return `true` if such a rearrangement exists, or `false` otherwise."
        ),
        "cons": [
            "1 <= digits.length <= 10^5",
            "0 <= digits[i] <= 9"
        ],
        "hints": [
            "A rearrangement is possible if and only if the most frequent digit appears at most (n + 1) // 2 times."
        ],
        "explanations": [
            "digits = [1, 1, 2] -> [1, 2, 1] has no adjacent duplicates -> true.",
            "digits = [1, 1, 1] -> impossible -> false.",
            "digits = [1, 2, 3, 4] -> true."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "canReorganizeDigits",
        "params": [("digits", "int[]")],
        "ret": "boolean",
        "py": """        from collections import Counter
        counts = Counter(digits)
        max_f = max(counts.values())
        return max_f <= (len(digits) + 1) // 2""",
        "java": """        int[] count = new int[10];
        int maxF = 0;
        for (int d : digits) {
            count[d]++;
            maxF = Math.max(maxF, count[d]);
        }
        return maxF <= (digits.length + 1) / 2;""",
        "visible": [
            {"digits": [1, 1, 2]},
            {"digits": [1, 1, 1]},
            {"digits": [1, 2, 3, 4]},
        ],
        "hidden": [
            {"digits": [5]},
            {"digits": [9, 9]},
            {"digits": [9, 8]},
            {"digits": [1, 1, 1, 2, 2]},
            {"digits": [1, 1, 1, 2, 2, 2]},
            {"digits": [1, 1, 1, 1, 2, 2]},
            {"digits": [0, 0, 0, 1, 2, 3, 4]},
            {"digits": [0, 1, 0, 1, 0, 1, 0]},
            {"digits": [0, 1, 0, 1, 0, 1, 0, 0]},
            {"digits": [7, 7, 8, 8, 9, 9]},
        ],
    },
    {
        "slug": "72-sliding-window-product-less-than-k",
        "title": "Subarray Product Less Than K Sliding Window",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "Given an array of integers `nums` and an integer `k`, return the number of contiguous subarrays where the product of all the elements in the subarray is strictly less than `k`."
        ),
        "cons": [
            "1 <= nums.length <= 3 * 10^4",
            "1 <= nums[i] <= 1000",
            "0 <= k <= 10^6"
        ],
        "hints": [
            "If k <= 1, return 0 because all elements are positive.",
            "Maintain a sliding window [left, right] whose product is < k.",
            "Each valid window ending at right adds (right - left + 1) subarrays."
        ],
        "explanations": [
            "nums = [10,5,2,6], k = 100 -> 8 subarrays: [10], [5], [2], [6], [10,5], [5,2], [2,6], [5,2,6].",
            "nums = [1,2,3], k = 0 -> 0."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "numSubarrayProductLessThanK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        if k <= 1:
            return 0
        prod = 1
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            prod *= val
            while prod >= k and left <= right:
                prod //= nums[left]
                left += 1
            ans += right - left + 1
        return ans""",
        "java": """        if (k <= 1) return 0;
        int prod = 1;
        int left = 0;
        int ans = 0;
        for (int right = 0; right < nums.length; right++) {
            prod *= nums[right];
            while (prod >= k && left <= right) {
                prod /= nums[left++];
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [10, 5, 2, 6], "k": 100},
            {"nums": [1, 2, 3], "k": 0},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1], "k": 2},
            {"nums": [1, 1, 1], "k": 2},
            {"nums": [1, 1, 1], "k": 1},
            {"nums": [5, 10, 15], "k": 50},
            {"nums": [2, 3, 4, 5], "k": 20},
            {"nums": [100, 200, 300], "k": 1000},
            {"nums": [2, 2, 2, 2, 2], "k": 16},
            {"nums": [3, 3, 3], "k": 100},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 50},
        ],
    },
    {
        "slug": "73-sliding-window-count-subarrays-with-k-distinct",
        "title": "Subarrays with K Different Integers",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "Given an integer array `nums` and an integer `k`, return the number of good subarrays of `nums`.\n\n"
            "A good array is an array where the number of different integers in that array is exactly `k`."
        ),
        "cons": [
            "1 <= nums.length <= 2 * 10^4",
            "1 <= nums[i], k <= nums.length"
        ],
        "hints": [
            "Exactly k distinct == atMost(k) - atMost(k - 1).",
            "atMost(k) can be computed using standard sliding window with a frequency map."
        ],
        "explanations": [
            "nums = [1,2,1,2,3], k = 2 -> 7 subarrays: [1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2].",
            "nums = [1,2,1,3,4], k = 3 -> 3 subarrays: [1,2,1,3], [2,1,3], [1,3,4]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "subarraysWithKDistinct",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        from collections import defaultdict
        def at_most(m):
            if m <= 0:
                return 0
            count = defaultdict(int)
            left = 0
            ans = 0
            for right in range(len(nums)):
                count[nums[right]] += 1
                while len(count) > m:
                    count[nums[left]] -= 1
                    if count[nums[left]] == 0:
                        del count[nums[left]]
                    left += 1
                ans += right - left + 1
            return ans
        return at_most(k) - at_most(k - 1)""",
        "java": """        return atMost(nums, k) - atMost(nums, k - 1);
    }

    private int atMost(int[] nums, int m) {
        if (m <= 0) return 0;
        Map<Integer, Integer> count = new HashMap<>();
        int left = 0, ans = 0;
        for (int right = 0; right < nums.length; right++) {
            count.put(nums[right], count.getOrDefault(nums[right], 0) + 1);
            while (count.size() > m) {
                int c = count.get(nums[left]);
                if (c == 1) count.remove(nums[left]);
                else count.put(nums[left], c - 1);
                left++;
            }
            ans += right - left + 1;
        }
        return ans;""",
        "visible": [
            {"nums": [1, 2, 1, 2, 3], "k": 2},
            {"nums": [1, 2, 1, 3, 4], "k": 3},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2], "k": 1},
            {"nums": [1, 2, 3], "k": 3},
            {"nums": [1, 1, 1, 1], "k": 1},
            {"nums": [1, 2, 1, 2, 1], "k": 2},
            {"nums": [2, 1, 2, 1, 2], "k": 1},
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [3, 1, 2, 2, 3], "k": 3},
            {"nums": [5, 5, 5, 4, 4, 3], "k": 2},
            {"nums": [1, 2, 3, 2, 1, 4], "k": 3},
        ],
    },
    {
        "slug": "74-design-circular-buffer-stream-reader",
        "title": "Design Fixed-Size Circular Stream Buffer",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Apple", "Google", "Microsoft"],
        "desc": (
            "Design a fixed-size circular stream buffer `CircularStreamReader`.\n\n"
            "Implement the `CircularStreamReader` class:\n"
            "- `CircularStreamReader(int capacity)` Initializes the circular buffer with fixed size `capacity`.\n"
            "- `boolean write(int val)` Writes an integer to the buffer. Returns `true` if successful, or `false` if the buffer is full.\n"
            "- `int read()` Reads and consumes the oldest unread integer from the buffer. Returns `-1` if empty.\n"
            "- `int size()` Returns the number of unread items currently in the buffer.\n"
            "- `boolean isFull()` Returns `true` if full, `false` otherwise.\n"
            "- `boolean isEmpty()` Returns `true` if empty, `false` otherwise."
        ),
        "cons": [
            "1 <= capacity <= 1000",
            "-10^4 <= val <= 10^4",
            "At most 1000 calls to write, read, size, isFull, and isEmpty."
        ],
        "hints": [
            "Maintain an array of size capacity, a read pointer, a write pointer, and an element count."
        ],
        "explanations": [
            "capacity = 2: write(1) -> true, write(2) -> true, write(3) -> false (full). read() -> 1, write(3) -> true."
        ],
        "time": "O(1) per operation",
        "space": "O(capacity)",
        "kind": "design",
        "className": "CircularStreamReader",
        "ctorParams": [("capacity", "int")],
        "methods": [
            ("write", [("val", "int")], "boolean"),
            ("read", [], "int"),
            ("size", [], "int"),
            ("isFull", [], "boolean"),
            ("isEmpty", [], "boolean"),
        ],
        "py_class": """class CircularStreamReader:
    def __init__(self, capacity: int) -> None:
        self.cap = capacity
        self.buf = [0] * capacity
        self.r = 0
        self.w = 0
        self.count = 0

    def write(self, val: int) -> bool:
        if self.count == self.cap:
            return False
        self.buf[self.w] = val
        self.w = (self.w + 1) % self.cap
        self.count += 1
        return True

    def read(self) -> int:
        if self.count == 0:
            return -1
        val = self.buf[self.r]
        self.r = (self.r + 1) % self.cap
        self.count -= 1
        return val

    def size(self) -> int:
        return self.count

    def isFull(self) -> bool:
        return self.count == self.cap

    def isEmpty(self) -> bool:
        return self.count == 0
""",
        "java_class": """class CircularStreamReader {
    private int cap;
    private int[] buf;
    private int r;
    private int w;
    private int count;

    public CircularStreamReader(int capacity) {
        this.cap = capacity;
        this.buf = new int[capacity];
        this.r = 0;
        this.w = 0;
        this.count = 0;
    }

    public boolean write(int val) {
        if (count == cap) return false;
        buf[w] = val;
        w = (w + 1) % cap;
        count++;
        return true;
    }

    public int read() {
        if (count == 0) return -1;
        int val = buf[r];
        r = (r + 1) % cap;
        count--;
        return val;
    }

    public int size() {
        return count;
    }

    public boolean isFull() {
        return count == cap;
    }

    public boolean isEmpty() {
        return count == 0;
    }
}
""",
        "visible": [
            {
                "ops": ["CircularStreamReader", "write", "write", "write", "read", "write", "isFull"],
                "args": [[2], [1], [2], [3], [], [3], []],
            },
            {
                "ops": ["CircularStreamReader", "read", "isEmpty", "isFull"],
                "args": [[3], [], [], []],
            },
        ],
        "hidden": [
            {"ops": ["CircularStreamReader", "write", "read"], "args": [[1], [42], []]},
            {"ops": ["CircularStreamReader", "write", "write", "size"], "args": [[2], [10], [20], []]},
            {"ops": ["CircularStreamReader", "write", "write", "isFull", "read", "isFull"], "args": [[2], [5], [6], [], [], []]},
            {"ops": ["CircularStreamReader", "write", "read", "write", "read", "isEmpty"], "args": [[1], [1], [], [2], [], []]},
            {"ops": ["CircularStreamReader", "write", "write", "write", "read", "read", "read", "read"], "args": [[3], [1], [2], [3], [], [], [], []]},
            {"ops": ["CircularStreamReader", "write", "write", "write", "write"], "args": [[3], [1], [2], [3], [4]]},
            {"ops": ["CircularStreamReader", "isEmpty", "write", "isEmpty"], "args": [[5], [], [100], []]},
            {"ops": ["CircularStreamReader", "write", "read", "size"], "args": [[5], [7], [], []]},
            {"ops": ["CircularStreamReader", "write", "write", "read", "write", "read", "read"], "args": [[2], [1], [2], [], [3], [], []]},
            {"ops": ["CircularStreamReader", "size", "isFull", "isEmpty"], "args": [[10], [], [], []]},
        ],
    },
    {
        "slug": "75-stack-using-two-queues-pop-costly",
        "title": "Implement Stack Using Two Queues (Pop-Costly)",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Microsoft", "Apple"],
        "desc": (
            "Implement a last-in-first-out (LIFO) stack using two standard queues.\n\n"
            "Implement the `StackViaQueues` class:\n"
            "- `void push(int x)` Pushes element `x` onto the stack.\n"
            "- `int pop()` Removes the element on top of the stack and returns it.\n"
            "- `int top()` Get the top element.\n"
            "- `boolean empty()` Returns `true` if the stack is empty, `false` otherwise."
        ),
        "cons": [
            "1 <= x <= 1000",
            "At most 100 calls to push, pop, top, and empty.",
            "All calls to pop and top are valid."
        ],
        "hints": [
            "On push, simply append to q1.",
            "On pop/top, transfer n - 1 elements from q1 to q2 to isolate the last element."
        ],
        "explanations": [
            "push(1), push(2), top() -> 2, pop() -> 2, empty() -> false."
        ],
        "time": "O(1) push, O(n) pop/top",
        "space": "O(n)",
        "kind": "design",
        "className": "StackViaQueues",
        "ctorParams": [],
        "methods": [
            ("push", [("x", "int")], "void"),
            ("pop", [], "int"),
            ("top", [], "int"),
            ("empty", [], "boolean"),
        ],
        "py_class": """from collections import deque
class StackViaQueues:
    def __init__(self) -> None:
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q1.append(x)

    def pop(self) -> int:
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())
        res = self.q1.popleft()
        self.q1, self.q2 = self.q2, self.q1
        return res

    def top(self) -> int:
        while len(self.q1) > 1:
            self.q2.append(self.q1.popleft())
        res = self.q1.popleft()
        self.q2.append(res)
        self.q1, self.q2 = self.q2, self.q1
        return res

    def empty(self) -> bool:
        return len(self.q1) == 0
""",
        "java_class": """class StackViaQueues {
    private Queue<Integer> q1 = new ArrayDeque<>();
    private Queue<Integer> q2 = new ArrayDeque<>();

    public StackViaQueues() {}

    public void push(int x) {
        q1.offer(x);
    }

    public int pop() {
        while (q1.size() > 1) {
            q2.offer(q1.poll());
        }
        int res = q1.poll();
        Queue<Integer> tmp = q1;
        q1 = q2;
        q2 = tmp;
        return res;
    }

    public int top() {
        while (q1.size() > 1) {
            q2.offer(q1.poll());
        }
        int res = q1.poll();
        q2.offer(res);
        Queue<Integer> tmp = q1;
        q1 = q2;
        q2 = tmp;
        return res;
    }

    public boolean empty() {
        return q1.isEmpty();
    }
}
""",
        "visible": [
            {
                "ops": ["StackViaQueues", "push", "push", "top", "pop", "empty"],
                "args": [[], [1], [2], [], [], []],
            },
            {
                "ops": ["StackViaQueues", "push", "pop", "empty"],
                "args": [[], [5], [], []],
            },
        ],
        "hidden": [
            {"ops": ["StackViaQueues", "push", "push", "push", "pop", "pop", "pop"], "args": [[], [1], [2], [3], [], [], []]},
            {"ops": ["StackViaQueues", "empty"], "args": [[], []]},
            {"ops": ["StackViaQueues", "push", "top", "push", "top"], "args": [[], [10], [], [20], []]},
            {"ops": ["StackViaQueues", "push", "push", "pop", "push", "pop", "pop"], "args": [[], [1], [2], [], [3], [], []]},
            {"ops": ["StackViaQueues", "push", "pop", "push", "top", "empty"], "args": [[], [7], [], [8], [], []]},
            {"ops": ["StackViaQueues", "push", "push", "push", "push", "pop", "top"], "args": [[], [4], [3], [2], [1], [], []]},
            {"ops": ["StackViaQueues", "push", "push", "top", "pop", "top"], "args": [[], [100], [200], [], [], []]},
            {"ops": ["StackViaQueues", "push", "empty", "pop", "empty"], "args": [[], [42], [], [], []]},
            {"ops": ["StackViaQueues", "push", "push", "push", "empty", "top"], "args": [[], [5], [6], [7], [], []]},
            {"ops": ["StackViaQueues", "push", "push", "pop", "top", "pop", "empty"], "args": [[], [9], [11], [], [], [], []]},
        ],
    },
]


def main() -> None:
    BASE.mkdir(parents=True, exist_ok=True)
    for p in TASKS:
        folder = BASE / p["slug"]
        folder.mkdir(parents=True, exist_ok=True)

        assert p["subtopic"] in ALLOWED_SUBTOPICS, f"Invalid subtopic: {p['subtopic']}"
        for c in p["companies"]:
            assert c in ALLOWED_COMPANIES, f"Invalid company: {c}"

        if p["kind"] == "function":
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
        elif p["kind"] == "design":
            ctor_params = [{"name": n, "type": t} for n, t in p["ctorParams"]]
            methods = [
                {
                    "name": mname,
                    "params": [{"name": pn, "type": pt} for pn, pt in mparams],
                    "returns": mret,
                }
                for mname, mparams, mret in p["methods"]
            ]
            sig = {
                "kind": "design",
                "className": p["className"],
                "constructor": {"params": ctor_params},
                "methods": methods,
            }
            py_src = p["py_class"].rstrip() + "\n"
            java_src = p["java_class"].rstrip() + "\n"
        else:
            raise ValueError(f"Unknown kind {p['kind']}")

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

    print(f"Generated {len(TASKS)} queues-deques problems (51-75) in {BASE}")


if __name__ == "__main__":
    main()
