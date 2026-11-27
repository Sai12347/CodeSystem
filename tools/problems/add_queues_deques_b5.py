#!/usr/bin/env python3
"""Generate queues-deques problems 76-100 (Batch 5) for AlgoPlay."""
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
        "slug": "76-longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit",
        "title": "Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta", "Uber"],
        "desc": (
            "Given an array of integers `nums` and an integer `limit`, return the size of the longest non-empty subarray such that the absolute difference between any two elements of this subarray is less than or equal to `limit`."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= nums[i] <= 10^9",
            "0 <= limit <= 10^9"
        ],
        "hints": [
            "Maintain two monotonic deques for the current window: one decreasing (tracking max) and one increasing (tracking min).",
            "When max_deque[0] - min_deque[0] > limit, slide the left pointer forward until the condition holds."
        ],
        "explanations": [
            "nums = [8,2,4,7], limit = 4 -> [2,4,7] has max diff |7 - 2| = 5 > 4, but [2,4] length 2.",
            "nums = [10,1,2,4,7,2], limit = 5 -> [2,4,7,2] has max diff 5, length 4.",
            "nums = [4,2,2,2,4,4,2,2], limit = 0 -> [2,2,2] length 3."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "longestSubarray",
        "params": [("nums", "int[]"), ("limit", "int")],
        "ret": "int",
        "py": """        from collections import deque
        max_q = deque()
        min_q = deque()
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            while max_q and nums[max_q[-1]] <= x:
                max_q.pop()
            max_q.append(right)
            while min_q and nums[min_q[-1]] >= x:
                min_q.pop()
            min_q.append(right)
            while nums[max_q[0]] - nums[min_q[0]] > limit:
                left += 1
                if max_q[0] < left:
                    max_q.popleft()
                if min_q[0] < left:
                    min_q.popleft()
            ans = max(ans, right - left + 1)
        return ans""",
        "java": """        ArrayDeque<Integer> maxQ = new ArrayDeque<>();
        ArrayDeque<Integer> minQ = new ArrayDeque<>();
        int left = 0, ans = 0;
        for (int right = 0; right < nums.length; right++) {
            int x = nums[right];
            while (!maxQ.isEmpty() && nums[maxQ.peekLast()] <= x) maxQ.pollLast();
            maxQ.offerLast(right);
            while (!minQ.isEmpty() && nums[minQ.peekLast()] >= x) minQ.pollLast();
            minQ.offerLast(right);
            while (nums[maxQ.peekFirst()] - nums[minQ.peekFirst()] > limit) {
                left++;
                if (maxQ.peekFirst() < left) maxQ.pollFirst();
                if (minQ.peekFirst() < left) minQ.pollFirst();
            }
            ans = Math.max(ans, right - left + 1);
        }
        return ans;""",
        "visible": [
            {"nums": [8, 2, 4, 7], "limit": 4},
            {"nums": [10, 1, 2, 4, 7, 2], "limit": 5},
            {"nums": [4, 2, 2, 2, 4, 4, 2, 2], "limit": 0},
        ],
        "hidden": [
            {"nums": [1], "limit": 0},
            {"nums": [1, 5], "limit": 3},
            {"nums": [1, 5], "limit": 4},
            {"nums": [1, 2, 3, 4, 5], "limit": 2},
            {"nums": [5, 4, 3, 2, 1], "limit": 1},
            {"nums": [1, 10, 2, 9, 3, 8], "limit": 2},
            {"nums": [5, 5, 5, 5, 5], "limit": 0},
            {"nums": [1, 100, 100, 100, 1], "limit": 0},
            {"nums": [10, 12, 11, 13, 14, 15, 12], "limit": 3},
            {"nums": [100, 200, 300], "limit": 50},
        ],
    },
    {
        "slug": "77-sliding-window-maximum-index-difference",
        "title": "Sliding Window Max to Min Index Distance",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "Given an integer array `nums` and a window size `k`, for each sliding window of size `k`, find the index of the maximum element and the index of the minimum element, and return `max_idx - min_idx`.\n\n"
            "If there are multiple occurrences of the maximum or minimum element, choose the first occurrence inside that window."
        ),
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4"
        ],
        "hints": [
            "Maintain two monotonic deques storing indices of elements inside the current window of size k.",
            "Record `max_q[0] - min_q[0]` for each complete window."
        ],
        "explanations": [
            "nums = [1, 3, 2], k = 3 -> max is 3 at idx 1, min is 1 at idx 0 -> 1 - 0 = 1.",
            "nums = [5, 1, 3], k = 2 -> window [5,1]: 0 - 1 = -1; window [1,3]: 2 - 1 = 1 -> [-1, 1]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "maxIndexDiffInWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        max_q = deque()
        min_q = deque()
        res = []
        for i, x in enumerate(nums):
            while max_q and nums[max_q[-1]] < x:
                max_q.pop()
            max_q.append(i)
            while min_q and nums[min_q[-1]] > x:
                min_q.pop()
            min_q.append(i)
            if max_q[0] <= i - k:
                max_q.popleft()
            if min_q[0] <= i - k:
                min_q.popleft()
            if i >= k - 1:
                res.append(max_q[0] - min_q[0])
        return res""",
        "java": """        ArrayDeque<Integer> maxQ = new ArrayDeque<>();
        ArrayDeque<Integer> minQ = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            int x = nums[i];
            while (!maxQ.isEmpty() && nums[maxQ.peekLast()] < x) maxQ.pollLast();
            maxQ.offerLast(i);
            while (!minQ.isEmpty() && nums[minQ.peekLast()] > x) minQ.pollLast();
            minQ.offerLast(i);
            if (maxQ.peekFirst() <= i - k) maxQ.pollFirst();
            if (minQ.peekFirst() <= i - k) minQ.pollFirst();
            if (i >= k - 1) {
                res[i - k + 1] = maxQ.peekFirst() - minQ.peekFirst();
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 3, 2], "k": 3},
            {"nums": [5, 1, 3], "k": 2},
        ],
        "hidden": [
            {"nums": [1], "k": 1},
            {"nums": [1, 2, 3, 4], "k": 2},
            {"nums": [4, 3, 2, 1], "k": 2},
            {"nums": [2, 2, 2, 2], "k": 2},
            {"nums": [10, -5, 20, -10], "k": 3},
            {"nums": [5, 1, 5, 1, 5], "k": 3},
            {"nums": [1, 4, 2, 5, 3], "k": 4},
            {"nums": [10, 20, 30, 40, 50], "k": 5},
            {"nums": [50, 40, 30, 20, 10], "k": 5},
            {"nums": [1, 10, 1, 10, 1, 10], "k": 4},
        ],
    },
    {
        "slug": "78-task-scheduler-earliest-idle-free-slots",
        "title": "Check if Tasks Can Run Without CPU Idle Slots",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Meta", "Google", "Microsoft"],
        "desc": (
            "Given an array of CPU task characters `tasks` and an integer cooldown `n`, return `true` if all tasks can be scheduled such that zero idle CPU intervals are needed, and `false` otherwise."
        ),
        "cons": [
            "1 <= tasks.length <= 10^5",
            "tasks[i] is an uppercase English letter.",
            "0 <= n <= 100"
        ],
        "hints": [
            "Calculate the required minimum total intervals for the most frequent task.",
            "Zero idle slots are needed if and only if the total intervals required by the max frequency tasks does not exceed len(tasks)."
        ],
        "explanations": [
            "tasks = ['A','A','A','B','B','B'], n = 2 -> requires 8 intervals for 6 tasks -> 2 idles needed -> false.",
            "tasks = ['A','B','C','D','E','F'], n = 2 -> 6 intervals for 6 tasks -> true."
        ],
        "time": "O(tasks.length)",
        "space": "O(1)",
        "kind": "function",
        "method": "canFinishTasksWithoutIdle",
        "params": [("tasks", "char[]"), ("n", "int")],
        "ret": "boolean",
        "py": """        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for v in counts.values() if v == max_f)
        needed = (max_f - 1) * (n + 1) + max_count
        return needed <= len(tasks)""",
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
        int needed = (maxF - 1) * (n + 1) + maxCount;
        return needed <= tasks.length;""",
        "visible": [
            {"tasks": ["A", "A", "A", "B", "B", "B"], "n": 2},
            {"tasks": ["A", "B", "C", "D", "E", "F"], "n": 2},
        ],
        "hidden": [
            {"tasks": ["A"], "n": 0},
            {"tasks": ["A"], "n": 5},
            {"tasks": ["A", "A"], "n": 1},
            {"tasks": ["A", "A", "B"], "n": 1},
            {"tasks": ["A", "A", "B", "B", "C", "C"], "n": 2},
            {"tasks": ["A", "B", "A", "B"], "n": 1},
            {"tasks": ["A", "A", "A", "B", "C", "D", "E"], "n": 2},
            {"tasks": ["A", "A", "A", "B", "B", "C", "C", "D", "D"], "n": 2},
            {"tasks": ["A", "A", "A", "B", "B", "B", "C", "C", "C"], "n": 2},
            {"tasks": ["X", "Y", "Z"], "n": 10},
        ],
    },
    {
        "slug": "79-design-circular-queue-with-sum",
        "title": "Design Circular Queue with Running Sum",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Amazon", "Apple", "Bloomberg"],
        "desc": (
            "Design a circular queue data structure that additionally maintains the sum of its elements in O(1) time.\n\n"
            "Implement `CircularQueueWithSum`:\n"
            "- `CircularQueueWithSum(int k)` Initializes the queue with capacity `k`.\n"
            "- `boolean enQueue(int value)` Inserts an element into the circular queue. Returns `true` if successful, `false` if full.\n"
            "- `boolean deQueue()` Deletes an element from the circular queue. Returns `true` if successful, `false` if empty.\n"
            "- `int sum()` Returns the sum of all elements currently in the circular queue, or `0` if empty.\n"
            "- `int front()` Gets the front item. Returns `-1` if empty.\n"
            "- `int rear()` Gets the last item. Returns `-1` if empty.\n"
            "- `boolean isEmpty()` Checks whether the queue is empty.\n"
            "- `boolean isFull()` Checks whether the queue is full."
        ),
        "cons": [
            "1 <= k <= 1000",
            "0 <= value <= 1000",
            "At most 1000 calls to all methods."
        ],
        "hints": [
            "Add value to a running sum variable on enQueue.",
            "Subtract value from running sum on deQueue."
        ],
        "explanations": [
            "k = 3: enQueue(1), enQueue(2), sum() -> 3, enQueue(3), sum() -> 6, deQueue() -> true, sum() -> 5."
        ],
        "time": "O(1) for all operations",
        "space": "O(k)",
        "kind": "design",
        "className": "CircularQueueWithSum",
        "ctorParams": [("k", "int")],
        "methods": [
            ("enQueue", [("value", "int")], "boolean"),
            ("deQueue", [], "boolean"),
            ("sum", [], "int"),
            ("front", [], "int"),
            ("rear", [], "int"),
            ("isEmpty", [], "boolean"),
            ("isFull", [], "boolean"),
        ],
        "py_class": """class CircularQueueWithSum:
    def __init__(self, k: int) -> None:
        self.k = k
        self.data = [0] * k
        self.head = 0
        self.count = 0
        self.total = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.k:
            return False
        tail = (self.head + self.count) % self.k
        self.data[tail] = value
        self.count += 1
        self.total += value
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.total -= self.data[self.head]
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return True

    def sum(self) -> int:
        return self.total

    def front(self) -> int:
        return self.data[self.head] if self.count > 0 else -1

    def rear(self) -> int:
        if self.count == 0:
            return -1
        tail = (self.head + self.count - 1) % self.k
        return self.data[tail]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.k
""",
        "java_class": """class CircularQueueWithSum {
    private int[] data;
    private int k;
    private int head;
    private int count;
    private int total;

    public CircularQueueWithSum(int k) {
        this.k = k;
        this.data = new int[k];
        this.head = 0;
        this.count = 0;
        this.total = 0;
    }

    public boolean enQueue(int value) {
        if (count == k) return false;
        int tail = (head + count) % k;
        data[tail] = value;
        count++;
        total += value;
        return true;
    }

    public boolean deQueue() {
        if (count == 0) return false;
        total -= data[head];
        head = (head + 1) % k;
        count--;
        return true;
    }

    public int sum() {
        return total;
    }

    public int front() {
        return count > 0 ? data[head] : -1;
    }

    public int rear() {
        if (count == 0) return -1;
        int tail = (head + count - 1) % k;
        return data[tail];
    }

    public boolean isEmpty() {
        return count == 0;
    }

    public boolean isFull() {
        return count == k;
    }
}
""",
        "visible": [
            {
                "ops": ["CircularQueueWithSum", "enQueue", "enQueue", "sum", "enQueue", "sum", "deQueue", "sum"],
                "args": [[3], [1], [2], [], [3], [], [], []],
            },
            {
                "ops": ["CircularQueueWithSum", "sum", "front", "rear", "isEmpty"],
                "args": [[2], [], [], [], []],
            },
        ],
        "hidden": [
            {"ops": ["CircularQueueWithSum", "enQueue", "deQueue", "sum"], "args": [[1], [10], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "enQueue", "isFull", "front", "rear"], "args": [[2], [5], [10], [], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "enQueue", "enQueue", "sum", "deQueue", "front"], "args": [[3], [10], [20], [30], [], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "deQueue", "deQueue"], "args": [[2], [1], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "enQueue", "deQueue", "enQueue", "sum"], "args": [[2], [4], [6], [], [8], []]},
            {"ops": ["CircularQueueWithSum", "isFull", "isEmpty"], "args": [[5], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "sum", "enQueue", "sum"], "args": [[5], [100], [], [200], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "enQueue", "rear", "front"], "args": [[4], [7], [9], [], []]},
            {"ops": ["CircularQueueWithSum", "enQueue", "enQueue", "enQueue", "enQueue", "isFull"], "args": [[3], [1], [2], [3], [4], []]},
            {"ops": ["CircularQueueWithSum", "sum"], "args": [[10], []]},
        ],
    },
    {
        "slug": "80-queue-using-stack-costly-push",
        "title": "Implement Queue via Stacks with Costly Push",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Microsoft", "Amazon", "Google"],
        "desc": (
            "Implement a FIFO queue using two stacks where the `push` operation is costly (takes O(N) time) and the `pop` and `peek` operations are O(1).\n\n"
            "Implement `QueueCostlyPush`:\n"
            "- `void push(int x)` Pushes element x to the queue by moving elements so x is at the bottom of the main stack.\n"
            "- `int pop()` Removes the front element in O(1) time.\n"
            "- `int peek()` Returns the front element in O(1) time.\n"
            "- `boolean empty()` Returns true if the queue is empty, false otherwise."
        ),
        "cons": [
            "1 <= x <= 1000",
            "At most 100 calls to push, pop, peek, and empty.",
            "All pop and peek calls are valid."
        ],
        "hints": [
            "To make pop O(1), push must ensure the oldest element is always on top of stack 1.",
            "When pushing x: pop all elements from s1 into s2, push x to s1, then pop all from s2 back into s1."
        ],
        "explanations": [
            "push(1), push(2), peek() -> 1, pop() -> 1, empty() -> false."
        ],
        "time": "O(n) push, O(1) pop/peek/empty",
        "space": "O(n)",
        "kind": "design",
        "className": "QueueCostlyPush",
        "ctorParams": [],
        "methods": [
            ("push", [("x", "int")], "void"),
            ("pop", [], "int"),
            ("peek", [], "int"),
            ("empty", [], "boolean"),
        ],
        "py_class": """class QueueCostlyPush:
    def __init__(self) -> None:
        self.s1 = []
        self.s2 = []

    def push(self, x: int) -> None:
        while self.s1:
            self.s2.append(self.s1.pop())
        self.s1.append(x)
        while self.s2:
            self.s1.append(self.s2.pop())

    def pop(self) -> int:
        return self.s1.pop()

    def peek(self) -> int:
        return self.s1[-1]

    def empty(self) -> bool:
        return len(self.s1) == 0
""",
        "java_class": """class QueueCostlyPush {
    private ArrayDeque<Integer> s1 = new ArrayDeque<>();
    private ArrayDeque<Integer> s2 = new ArrayDeque<>();

    public QueueCostlyPush() {}

    public void push(int x) {
        while (!s1.isEmpty()) {
            s2.push(s1.pop());
        }
        s1.push(x);
        while (!s2.isEmpty()) {
            s1.push(s2.pop());
        }
    }

    public int pop() {
        return s1.pop();
    }

    public int peek() {
        return s1.peek();
    }

    public boolean empty() {
        return s1.isEmpty();
    }
}
""",
        "visible": [
            {
                "ops": ["QueueCostlyPush", "push", "push", "peek", "pop", "empty"],
                "args": [[], [1], [2], [], [], []],
            },
            {
                "ops": ["QueueCostlyPush", "push", "pop", "empty"],
                "args": [[], [5], [], []],
            },
        ],
        "hidden": [
            {"ops": ["QueueCostlyPush", "push", "push", "push", "pop", "pop", "pop"], "args": [[], [1], [2], [3], [], [], []]},
            {"ops": ["QueueCostlyPush", "empty"], "args": [[], []]},
            {"ops": ["QueueCostlyPush", "push", "peek", "push", "peek"], "args": [[], [10], [], [20], []]},
            {"ops": ["QueueCostlyPush", "push", "push", "pop", "push", "pop", "pop"], "args": [[], [1], [2], [], [3], [], []]},
            {"ops": ["QueueCostlyPush", "push", "pop", "push", "peek", "empty"], "args": [[], [7], [], [8], [], []]},
            {"ops": ["QueueCostlyPush", "push", "push", "push", "push", "pop", "peek"], "args": [[], [4], [3], [2], [1], [], []]},
            {"ops": ["QueueCostlyPush", "push", "push", "peek", "pop", "peek"], "args": [[], [100], [200], [], [], []]},
            {"ops": ["QueueCostlyPush", "push", "empty", "pop", "empty"], "args": [[], [42], [], [], []]},
            {"ops": ["QueueCostlyPush", "push", "push", "push", "empty", "peek"], "args": [[], [5], [6], [7], [], []]},
            {"ops": ["QueueCostlyPush", "push", "push", "pop", "peek", "pop", "empty"], "args": [[], [9], [11], [], [], [], []]},
        ],
    },
    {
        "slug": "81-minimum-flips-in-binary-matrix-bfs",
        "title": "Minimum Flips to Convert Binary Matrix to Zero Matrix",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "Given an `m x n` binary matrix `mat`. In one step, you can choose one cell and flip it and all the four neighbours of it (the cell itself and any adjacent cell that shares a common edge).\n\n"
            "Return the minimum number of steps required to convert `mat` to a zero matrix or `-1` if you cannot."
        ),
        "cons": [
            "m == mat.length",
            "n == mat[0].length",
            "1 <= m, n <= 3",
            "mat[i][j] is either 0 or 1."
        ],
        "hints": [
            "m * n <= 9, so there are at most 2^9 = 512 possible states.",
            "Represent each state as an integer bitmask and use BFS."
        ],
        "explanations": [
            "mat = [[0,0],[0,1]] -> 3 steps.",
            "mat = [[0]] -> 0 steps.",
            "mat = [[1,0,0],[1,0,0]] -> -1 (impossible)."
        ],
        "time": "O(2^(m * n))",
        "space": "O(2^(m * n))",
        "kind": "function",
        "method": "minFlips",
        "params": [("mat", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(mat), len(mat[0])
        start = 0
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 1:
                    start |= 1 << (r * n + c)
        if start == 0:
            return 0
        q = deque([(start, 0)])
        seen = {start}
        while q:
            state, steps = q.popleft()
            if state == 0:
                return steps
            for r in range(m):
                for c in range(n):
                    nxt = state
                    for dr, dc in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < m and 0 <= nc < n:
                            nxt ^= 1 << (nr * n + nc)
                    if nxt not in seen:
                        seen.add(nxt)
                        q.append((nxt, steps + 1))
        return -1""",
        "java": """        int m = mat.length, n = mat[0].length;
        int start = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 1) {
                    start |= 1 << (r * n + c);
                }
            }
        }
        if (start == 0) return 0;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[] seen = new boolean[1 << (m * n)];
        q.offer(new int[]{start, 0});
        seen[start] = true;
        int[][] dirs = {{0, 0}, {-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int state = cur[0], steps = cur[1];
            if (state == 0) return steps;
            for (int r = 0; r < m; r++) {
                for (int c = 0; c < n; c++) {
                    int nxt = state;
                    for (int[] d : dirs) {
                        int nr = r + d[0], nc = c + d[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                            nxt ^= 1 << (nr * n + nc);
                        }
                    }
                    if (!seen[nxt]) {
                        seen[nxt] = true;
                        q.offer(new int[]{nxt, steps + 1});
                    }
                }
            }
        }
        return -1;""",
        "visible": [
            {"mat": [[0, 0], [0, 1]]},
            {"mat": [[0]]},
            {"mat": [[1, 0, 0], [1, 0, 0]]},
        ],
        "hidden": [
            {"mat": [[1]]},
            {"mat": [[1, 1], [1, 0]]},
            {"mat": [[1, 1, 1], [1, 0, 1], [0, 0, 0]]},
            {"mat": [[0, 1], [1, 0]]},
            {"mat": [[1, 0], [0, 1]]},
            {"mat": [[1, 1], [1, 1]]},
            {"mat": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"mat": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"mat": [[0, 1, 0], [1, 1, 1], [0, 1, 0]]},
            {"mat": [[1, 0, 1], [0, 1, 0], [1, 0, 1]]},
        ],
    },
    {
        "slug": "82-minimum-moves-to-spread-stones-over-grid-bfs",
        "title": "Minimum Moves to Spread Stones Over 3x3 Grid",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given a 0-indexed 2D integer array `grid` of size `3 x 3`, representing the number of stones in each cell. The total number of stones in `grid` is 9.\n\n"
            "In one move, you can place a stone from its current cell to any adjacent cell (sharing an edge).\n\n"
            "Return the minimum number of moves required to place exactly one stone in each cell."
        ),
        "cons": [
            "grid.length == 3",
            "grid[i].length == 3",
            "0 <= grid[i][j] <= 9",
            "sum(grid[i][j]) == 9"
        ],
        "hints": [
            "Find all cells with 0 stones and all cells with > 1 stones.",
            "Use recursion or BFS over the permutations matching excess stones to empty cells with Manhattan distances."
        ],
        "explanations": [
            "grid = [[1,1,0],[1,1,1],[1,2,1]] -> 3 moves.",
            "grid = [[1,3,0],[1,0,0],[1,0,3]] -> 4 moves."
        ],
        "time": "O(9!)",
        "space": "O(9)",
        "kind": "function",
        "method": "minimumMoves",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        zeros = []
        extras = []
        for r in range(3):
            for c in range(3):
                if grid[r][c] == 0:
                    zeros.append((r, c))
                elif grid[r][c] > 1:
                    for _ in range(grid[r][c] - 1):
                        extras.append((r, c))
        if not zeros:
            return 0
        from itertools import permutations
        ans = float('inf')
        for perm in permutations(extras):
            cost = sum(abs(zr - er) + abs(zc - ec) for (zr, zc), (er, ec) in zip(zeros, perm))
            ans = min(ans, cost)
        return ans""",
        "java": """        List<int[]> zeros = new ArrayList<>();
        List<int[]> extras = new ArrayList<>();
        for (int r = 0; r < 3; r++) {
            for (int c = 0; c < 3; c++) {
                if (grid[r][c] == 0) {
                    zeros.add(new int[]{r, c});
                } else if (grid[r][c] > 1) {
                    for (int k = 0; k < grid[r][c] - 1; k++) {
                        extras.add(new int[]{r, c});
                    }
                }
            }
        }
        if (zeros.isEmpty()) return 0;
        int[] minCost = new int[]{Integer.MAX_VALUE};
        boolean[] used = new boolean[extras.size()];
        permute(zeros, extras, 0, 0, used, minCost);
        return minCost[0];
    }

    private void permute(List<int[]> zeros, List<int[]> extras, int idx, int curCost, boolean[] used, int[] minCost) {
        if (curCost >= minCost[0]) return;
        if (idx == zeros.size()) {
            minCost[0] = Math.min(minCost[0], curCost);
            return;
        }
        int[] z = zeros.get(idx);
        for (int i = 0; i < extras.size(); i++) {
            if (!used[i]) {
                used[i] = true;
                int[] e = extras.get(i);
                int dist = Math.abs(z[0] - e[0]) + Math.abs(z[1] - e[1]);
                permute(zeros, extras, idx + 1, curCost + dist, used, minCost);
                used[i] = false;
            }
        }""",
        "visible": [
            {"grid": [[1, 1, 0], [1, 1, 1], [1, 2, 1]]},
            {"grid": [[1, 3, 0], [1, 0, 0], [1, 0, 3]]},
        ],
        "hidden": [
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"grid": [[3, 2, 0], [0, 1, 0], [0, 3, 0]]},
            {"grid": [[0, 0, 9], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[2, 0, 2], [0, 1, 0], [2, 0, 2]]},
            {"grid": [[0, 2, 0], [2, 1, 2], [0, 2, 0]]},
            {"grid": [[4, 0, 0], [0, 1, 0], [0, 0, 4]]},
            {"grid": [[0, 0, 0], [0, 9, 0], [0, 0, 0]]},
            {"grid": [[1, 2, 1], [1, 0, 1], [1, 1, 1]]},
            {"grid": [[0, 3, 1], [1, 1, 1], [1, 1, 0]]},
            {"grid": [[2, 1, 0], [1, 1, 1], [1, 1, 1]]},
        ],
    },
    {
        "slug": "83-shortest-path-visiting-all-nodes-bfs",
        "title": "Shortest Path Visiting All Nodes Multi-Source BFS",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You have an undirected, connected graph of `n` nodes labeled from `0` to `n - 1`. You are given an array `graph` where `graph[i]` is a list of all the nodes connected with node `i` by an edge.\n\n"
            "Return the length of the shortest path that visits every node. You may start and stop at any node, you may revisit nodes multiple times, and you may reuse edges."
        ),
        "cons": [
            "n == graph.length",
            "1 <= n <= 12",
            "0 <= graph[i].length < n",
            "graph[i] does not contain i.",
            "If graph[a] contains b, then graph[b] contains a.",
            "The input graph is connected."
        ],
        "hints": [
            "Use BFS with state (node, visited_bitmask).",
            "Initialize the queue with all nodes at distance 0 with their single-bit masks.",
            "The first state with mask == (1 << n) - 1 gives the shortest path length."
        ],
        "explanations": [
            "graph = [[1,2,3],[0],[0],[0]] -> path 1-0-2-0-3 has length 4.",
            "graph = [[1],[0,2,4],[1,3,4],[2],[1,2]] -> path length 4."
        ],
        "time": "O(n^2 * 2^n)",
        "space": "O(n * 2^n)",
        "kind": "function",
        "method": "shortestPathLength",
        "params": [("graph", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(graph)
        if n <= 1:
            return 0
        target = (1 << n) - 1
        q = deque()
        seen = set()
        for i in range(n):
            mask = 1 << i
            q.append((i, mask, 0))
            seen.add((i, mask))
        while q:
            node, mask, d = q.popleft()
            if mask == target:
                return d
            for nxt in graph[node]:
                nxt_mask = mask | (1 << nxt)
                if (nxt, nxt_mask) not in seen:
                    seen.add((nxt, nxt_mask))
                    q.append((nxt, nxt_mask, d + 1))
        return 0""",
        "java": """        int n = graph.length;
        if (n <= 1) return 0;
        int target = (1 << n) - 1;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[n][1 << n];
        for (int i = 0; i < n; i++) {
            int mask = 1 << i;
            q.offer(new int[]{i, mask, 0});
            seen[i][mask] = true;
        }
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int node = cur[0], mask = cur[1], d = cur[2];
            if (mask == target) return d;
            for (int nxt : graph[node]) {
                int nxtMask = mask | (1 << nxt);
                if (!seen[nxt][nxtMask]) {
                    seen[nxt][nxtMask] = true;
                    q.offer(new int[]{nxt, nxtMask, d + 1});
                }
            }
        }
        return 0;""",
        "visible": [
            {"graph": [[1, 2, 3], [0], [0], [0]]},
            {"graph": [[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]]},
        ],
        "hidden": [
            {"graph": [[]]},
            {"graph": [[1], [0]]},
            {"graph": [[1, 2], [0, 2], [0, 1]]},
            {"graph": [[1], [0, 2], [1, 3], [2]]},
            {"graph": [[1, 3], [0, 2], [1, 3], [0, 2]]},
            {"graph": [[2, 3], [2], [0, 1], [0, 4], [3]]},
            {"graph": [[1, 4], [0, 2], [1, 3], [2, 4], [0, 3]]},
            {"graph": [[1, 2, 3, 4], [0], [0], [0], [0]]},
            {"graph": [[1, 2], [0, 3], [0, 3], [1, 2]]},
            {"graph": [[1], [0, 2], [1]]},
        ],
    },
    {
        "slug": "84-parallel-courses-kahn-bfs",
        "title": "Parallel Courses Minimum Semesters Kahn BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an integer `n`, which indicates that there are `n` courses labeled from `1` to `n`. You are also given an array `relations` where `relations[i] = [prevCourse_i, nextCourse_i]`, representing a prerequisite relationship between course `prevCourse_i` and course `nextCourse_i`.\n\n"
            "In one semester, you can take any number of courses as long as you have taken all the prerequisites in the previous semester for the courses you are taking.\n\n"
            "Return the minimum number of semesters needed to take all courses. If there is no way to take all the courses (due to cycles), return `-1`."
        ),
        "cons": [
            "1 <= n <= 5000",
            "1 <= relations.length <= 5000",
            "relations[i].length == 2",
            "1 <= prevCourse_i, nextCourse_i <= n",
            "prevCourse_i != nextCourse_i",
            "All pairs [prevCourse_i, nextCourse_i] are unique."
        ],
        "hints": [
            "Use Kahn's topological sort level by level using a queue.",
            "Each level in the BFS corresponds to one semester.",
            "Count total studied courses; if count < n, a cycle exists, return -1."
        ],
        "explanations": [
            "n = 3, relations = [[1,3],[2,3]] -> Semester 1: [1, 2], Semester 2: [3] -> 2 semesters.",
            "n = 3, relations = [[1,2],[2,3],[3,1]] -> Cycle exists -> return -1."
        ],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "kind": "function",
        "method": "minimumSemesters",
        "params": [("n", "int"), ("relations", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque, defaultdict
        in_degree = [0] * (n + 1)
        graph = defaultdict(list)
        for u, v in relations:
            graph[u].append(v)
            in_degree[v] += 1
        q = deque([i for i in range(1, n + 1) if in_degree[i] == 0])
        semesters = 0
        taken = 0
        while q:
            semesters += 1
            for _ in range(len(q)):
                node = q.popleft()
                taken += 1
                for nxt in graph[node]:
                    in_degree[nxt] -= 1
                    if in_degree[nxt] == 0:
                        q.append(nxt)
        return semesters if taken == n else -1""",
        "java": """        int[] inDegree = new int[n + 1];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i <= n; i++) graph.add(new ArrayList<>());
        for (int[] r : relations) {
            graph.get(r[0]).add(r[1]);
            inDegree[r[1]]++;
        }
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 1; i <= n; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        int semesters = 0, taken = 0;
        while (!q.isEmpty()) {
            semesters++;
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                int node = q.poll();
                taken++;
                for (int nxt : graph.get(node)) {
                    if (--inDegree[nxt] == 0) {
                        q.offer(nxt);
                    }
                }
            }
        }
        return taken == n ? semesters : -1;""",
        "visible": [
            {"n": 3, "relations": [[1, 3], [2, 3]]},
            {"n": 3, "relations": [[1, 2], [2, 3], [3, 1]]},
        ],
        "hidden": [
            {"n": 1, "relations": []},
            {"n": 2, "relations": [[1, 2]]},
            {"n": 4, "relations": [[1, 2], [2, 3], [3, 4]]},
            {"n": 4, "relations": [[1, 4], [2, 4], [3, 4]]},
            {"n": 4, "relations": [[1, 2], [3, 4]]},
            {"n": 4, "relations": [[1, 2], [2, 3], [3, 1], [4, 1]]},
            {"n": 5, "relations": [[1, 2], [2, 3], [3, 4], [4, 5]]},
            {"n": 5, "relations": [[1, 5], [2, 5], [3, 5], [4, 5]]},
            {"n": 3, "relations": [[1, 2]]},
            {"n": 5, "relations": [[2, 1], [3, 2], [4, 3], [5, 4]]},
        ],
    },
    {
        "slug": "85-minimum-fuel-cost-to-report-to-the-capital-bfs",
        "title": "Minimum Fuel Cost to Report to the Capital Kahn Peeling",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Microsoft", "Amazon", "Google"],
        "desc": (
            "There is a tree (i.e., a connected, undirected graph with no cycles) structure country network consisting of `n` cities numbered from `0` to `n - 1` and exactly `n - 1` roads.\n\n"
            "The capital city is city `0`. There is a representative in every city. Representatives travel towards city 0. Cars at each city have `seats` seats.\n\n"
            "Return the minimum number of liters of fuel to bring all the representatives to city 0."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "roads.length == n - 1",
            "roads[i].length == 2",
            "0 <= a_i, b_i < n",
            "a_i != b_i",
            "1 <= seats <= 10^5",
            "roads represents a valid tree."
        ],
        "hints": [
            "Use topological leaf-peeling BFS starting with all leaves (degree 1) except 0.",
            "Each leaf sends ceil(people / seats) fuel along its road to its parent."
        ],
        "explanations": [
            "n = 3, roads = [[0,1],[0,2]], seats = 2 -> 1 L from city 1 + 1 L from city 2 = 2 liters.",
            "n = 7, roads = [[3,1],[3,2],[1,0],[0,4],[0,5],[4,6]], seats = 2 -> 7 liters."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "minimumFuelCost",
        "params": [("roads", "int[][]"), ("seats", "int")],
        "ret": "long",
        "py": """        n = len(roads) + 1
        if n <= 1:
            return 0
        from collections import deque, defaultdict
        import math
        graph = defaultdict(set)
        for u, v in roads:
            graph[u].add(v)
            graph[v].add(u)
        degree = [len(graph[i]) for i in range(n)]
        q = deque([i for i in range(1, n) if degree[i] == 1])
        people = [1] * n
        fuel = 0
        while q:
            node = q.popleft()
            cars = math.ceil(people[node] / seats)
            fuel += cars
            parent = graph[node].pop()
            graph[parent].remove(node)
            people[parent] += people[node]
            degree[parent] -= 1
            if parent != 0 and degree[parent] == 1:
                q.append(parent)
        return fuel""",
        "java": """        int n = roads.length + 1;
        if (n <= 1) return 0;
        List<Set<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new HashSet<>());
        for (int[] r : roads) {
            graph.get(r[0]).add(r[1]);
            graph.get(r[1]).add(r[0]);
        }
        int[] degree = new int[n];
        for (int i = 0; i < n; i++) degree[i] = graph.get(i).size();
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 1; i < n; i++) {
            if (degree[i] == 1) q.offer(i);
        }
        long[] people = new long[n];
        Arrays.fill(people, 1);
        long fuel = 0;
        while (!q.isEmpty()) {
            int node = q.poll();
            long cars = (people[node] + seats - 1) / seats;
            fuel += cars;
            int parent = graph.get(node).iterator().next();
            graph.get(parent).remove(node);
            people[parent] += people[node];
            degree[parent]--;
            if (parent != 0 && degree[parent] == 1) {
                q.offer(parent);
            }
        }
        return fuel;""",
        "visible": [
            {"roads": [[0, 1], [0, 2]], "seats": 2},
            {"roads": [[3, 1], [3, 2], [1, 0], [0, 4], [0, 5], [4, 6]], "seats": 2},
        ],
        "hidden": [
            {"roads": [], "seats": 1},
            {"roads": [[0, 1]], "seats": 1},
            {"roads": [[0, 1]], "seats": 2},
            {"roads": [[0, 1], [1, 2], [2, 3]], "seats": 5},
            {"roads": [[0, 1], [1, 2], [2, 3]], "seats": 1},
            {"roads": [[0, 1], [0, 2], [0, 3]], "seats": 1},
            {"roads": [[0, 1], [0, 2], [0, 3]], "seats": 3},
            {"roads": [[1, 0], [2, 1], [3, 1], [4, 2]], "seats": 3},
            {"roads": [[0, 1], [1, 2], [1, 3], [3, 4], [4, 5]], "seats": 2},
            {"roads": [[0, 1], [0, 2], [2, 3], [2, 4]], "seats": 4},
        ],
    },
    {
        "slug": "86-loud-and-rich-topological-bfs",
        "title": "Loud and Rich Topological BFS Traversal",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "There is a group of `n` people labeled from `0` to `n - 1` where each person has a different amount of money and a different level of quietness.\n\n"
            "You are given an array `richer` where `richer[i] = [a_i, b_i]` indicates that `a_i` has definitely more money than `b_i`, and an integer array `quiet` where `quiet[i]` is the quietness of the `i`-th person.\n\n"
            "Return an integer array `answer` where `answer[x] = y` if `y` is the person who has equal to or more money than `x` and has the least quietness."
        ),
        "cons": [
            "n == quiet.length",
            "1 <= n <= 500",
            "0 <= quiet[i] < n",
            "All quiet[i] are unique.",
            "0 <= richer.length <= n * (n - 1) / 2",
            "richer[i].length == 2",
            "0 <= a_i, b_i < n",
            "a_i != b_i",
            "The given graph is guaranteed to be a DAG."
        ],
        "hints": [
            "Create directed edges from richer to poorer person.",
            "Use Kahn's algorithm: when visiting node u, propagate the quietest ancestor to node v."
        ],
        "explanations": [
            "richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]], quiet = [3,2,5,4,6,1,7,0] -> answer is [5,5,2,5,4,5,6,7]."
        ],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "kind": "function",
        "method": "loudAndRich",
        "params": [("richer", "int[][]"), ("quiet", "int[]")],
        "ret": "int[]",
        "py": """        from collections import deque, defaultdict
        n = len(quiet)
        in_degree = [0] * n
        graph = defaultdict(list)
        for u, v in richer:
            graph[u].append(v)
            in_degree[v] += 1
        ans = list(range(n))
        q = deque([i for i in range(n) if in_degree[i] == 0])
        while q:
            node = q.popleft()
            for nxt in graph[node]:
                if quiet[ans[node]] < quiet[ans[nxt]]:
                    ans[nxt] = ans[node]
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    q.append(nxt)
        return ans""",
        "java": """        int n = quiet.length;
        int[] inDegree = new int[n];
        List<List<Integer>> graph = new ArrayList<>();
        for (int i = 0; i < n; i++) graph.add(new ArrayList<>());
        for (int[] r : richer) {
            graph.get(r[0]).add(r[1]);
            inDegree[r[1]]++;
        }
        int[] ans = new int[n];
        for (int i = 0; i < n; i++) ans[i] = i;
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (inDegree[i] == 0) q.offer(i);
        }
        while (!q.isEmpty()) {
            int node = q.poll();
            for (int nxt : graph.get(node)) {
                if (quiet[ans[node]] < quiet[ans[nxt]]) {
                    ans[nxt] = ans[node];
                }
                if (--inDegree[nxt] == 0) {
                    q.offer(nxt);
                }
            }
        }
        return ans;""",
        "visible": [
            {
                "richer": [[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]],
                "quiet": [3, 2, 5, 4, 6, 1, 7, 0],
            },
            {"richer": [], "quiet": [0]},
        ],
        "hidden": [
            {"richer": [[0, 1]], "quiet": [1, 0]},
            {"richer": [[0, 1]], "quiet": [0, 1]},
            {"richer": [[0, 1], [1, 2]], "quiet": [2, 1, 0]},
            {"richer": [[0, 1], [1, 2]], "quiet": [0, 1, 2]},
            {"richer": [[0, 2], [1, 2]], "quiet": [2, 1, 0]},
            {"richer": [[0, 1], [0, 2], [0, 3]], "quiet": [0, 1, 2, 3]},
            {"richer": [[1, 2], [2, 3]], "quiet": [0, 3, 2, 1]},
            {"richer": [], "quiet": [2, 1, 0]},
            {"richer": [[0, 1], [2, 3]], "quiet": [3, 2, 1, 0]},
            {"richer": [[2, 0], [2, 1]], "quiet": [0, 1, 2]},
        ],
    },
    {
        "slug": "87-find-eventual-safe-states-kahn-bfs",
        "title": "Find Eventual Safe States Reversed Kahn BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "A directed graph of `n` nodes with labels `0` to `n - 1` is given, where each `graph[i]` is a list of nodes `j` with a directed edge from `i` to `j`.\n\n"
            "A node is a terminal node if there are no outgoing edges. A node is eventually safe if every possible path starting from that node leads to a terminal node (or another safe node).\n\n"
            "Return an array containing all the safe nodes of the graph, sorted in ascending order."
        ),
        "cons": [
            "n == graph.length",
            "1 <= n <= 10^4",
            "0 <= graph[i].length <= n",
            "0 <= graph[i][j] <= n - 1",
            "graph[i] is sorted in a strictly increasing order."
        ],
        "hints": [
            "Reverse all directed edges in the graph.",
            "Initial terminal nodes have in-degree 0 in the reversed graph.",
            "Use Kahn's algorithm on the reversed graph to identify all safe nodes."
        ],
        "explanations": [
            "graph = [[1,2],[2,3],[5],[0],[5],[],[]] -> terminal nodes are 5, 6; safe nodes are [2, 4, 5, 6].",
            "graph = [[1,2,3,4],[1,2],[3,4],[0,4],[]] -> safe node is [4]."
        ],
        "time": "O(V + E)",
        "space": "O(V + E)",
        "compare": "sorted",
        "kind": "function",
        "method": "eventualSafeNodes",
        "params": [("graph", "int[][]")],
        "ret": "List<Integer>",
        "py": """        from collections import deque, defaultdict
        n = len(graph)
        rev = defaultdict(list)
        out_degree = [0] * n
        for u in range(n):
            out_degree[u] = len(graph[u])
            for v in graph[u]:
                rev[v].append(u)
        q = deque([i for i in range(n) if out_degree[i] == 0])
        safe = []
        while q:
            node = q.popleft()
            safe.append(node)
            for prev in rev[node]:
                out_degree[prev] -= 1
                if out_degree[prev] == 0:
                    q.append(prev)
        return sorted(safe)""",
        "java": """        int n = graph.length;
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < n; i++) rev.add(new ArrayList<>());
        int[] outDegree = new int[n];
        for (int u = 0; u < n; u++) {
            outDegree[u] = graph[u].length;
            for (int v : graph[u]) {
                rev.get(v).add(u);
            }
        }
        Queue<Integer> q = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (outDegree[i] == 0) q.offer(i);
        }
        List<Integer> safe = new ArrayList<>();
        while (!q.isEmpty()) {
            int node = q.poll();
            safe.add(node);
            for (int prev : rev.get(node)) {
                if (--outDegree[prev] == 0) {
                    q.offer(prev);
                }
            }
        }
        Collections.sort(safe);
        return safe;""",
        "visible": [
            {"graph": [[1, 2], [2, 3], [5], [0], [5], [], []]},
            {"graph": [[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]},
        ],
        "hidden": [
            {"graph": [[]]},
            {"graph": [[1], []]},
            {"graph": [[1], [0]]},
            {"graph": [[1, 2], [], []]},
            {"graph": [[], [0], [1]]},
            {"graph": [[1], [2], [0]]},
            {"graph": [[1], [2], [3], []]},
            {"graph": [[1], [2], [3], [0]]},
            {"graph": [[0]]},
            {"graph": [[1, 2], [2], [0]]},
        ],
    },
    {
        "slug": "88-maximum-fruits-harvested-after-at-most-k-steps",
        "title": "Maximum Fruits Harvested After at Most K Steps",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "Fruits are available at positions along an infinite number line. You are given a 2D integer array `fruits` where `fruits[i] = [position_i, amount_i]` represents `amount_i` fruits at `position_i`.\n\n"
            "You are initially at `startPos` and can take at most `k` steps. In each step, you can walk 1 unit to the left or right. You can harvest all fruits at any position you visit.\n\n"
            "Return the maximum total number of fruits you can harvest."
        ),
        "cons": [
            "1 <= fruits.length <= 10^5",
            "fruits[i].length == 2",
            "0 <= startPos, position_i, k <= 2 * 10^5",
            "position_i-1 < position_i",
            "1 <= amount_i <= 10^4"
        ],
        "hints": [
            "Any optimal path visits a contiguous range of fruit positions [left, right] covering startPos.",
            "Distance to cover [left, right] from startPos is: (right - left) + min(|startPos - left|, |startPos - right|).",
            "Use a sliding window of fruit positions."
        ],
        "explanations": [
            "fruits = [[2,8],[6,3],[8,6]], startPos = 5, k = 4 -> harvest at pos 2 and 6: 8 + 3 = 11.",
            "fruits = [[0,9],[4,1],[5,7],[6,2],[7,4],[10,9]], startPos = 5, k = 4 -> harvest at 4, 5, 6, 7: 1 + 7 + 2 + 4 = 14."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "maxTotalFruits",
        "params": [("fruits", "int[][]"), ("startPos", "int"), ("k", "int")],
        "ret": "int",
        "py": """        left = 0
        cur_sum = 0
        max_fruits = 0
        def step_cost(l_pos, r_pos):
            return (r_pos - l_pos) + min(abs(startPos - l_pos), abs(startPos - r_pos))

        for right in range(len(fruits)):
            cur_sum += fruits[right][1]
            while left <= right and step_cost(fruits[left][0], fruits[right][0]) > k:
                cur_sum -= fruits[left][1]
                left += 1
            max_fruits = max(max_fruits, cur_sum)
        return max_fruits""",
        "java": """        int left = 0;
        int curSum = 0;
        int maxFruits = 0;
        int n = fruits.length;
        for (int right = 0; right < n; right++) {
            curSum += fruits[right][1];
            while (left <= right) {
                int lPos = fruits[left][0];
                int rPos = fruits[right][0];
                int cost = (rPos - lPos) + Math.min(Math.abs(startPos - lPos), Math.abs(startPos - rPos));
                if (cost <= k) break;
                curSum -= fruits[left][1];
                left++;
            }
            maxFruits = Math.max(maxFruits, curSum);
        }
        return maxFruits;""",
        "visible": [
            {"fruits": [[2, 8], [6, 3], [8, 6]], "startPos": 5, "k": 4},
            {"fruits": [[0, 9], [4, 1], [5, 7], [6, 2], [7, 4], [10, 9]], "startPos": 5, "k": 4},
        ],
        "hidden": [
            {"fruits": [[0, 3], [6, 4], [8, 5]], "startPos": 3, "k": 2},
            {"fruits": [[1, 10]], "startPos": 1, "k": 0},
            {"fruits": [[1, 10]], "startPos": 5, "k": 3},
            {"fruits": [[1, 10]], "startPos": 5, "k": 4},
            {"fruits": [[2, 5], [4, 5], [6, 5]], "startPos": 4, "k": 2},
            {"fruits": [[1, 1], [2, 2], [3, 3], [4, 4]], "startPos": 2, "k": 3},
            {"fruits": [[10, 5], [20, 10], [30, 15]], "startPos": 15, "k": 5},
            {"fruits": [[10, 5], [20, 10], [30, 15]], "startPos": 15, "k": 10},
            {"fruits": [[1, 100]], "startPos": 0, "k": 1},
            {"fruits": [[5, 10], [10, 20]], "startPos": 7, "k": 4},
        ],
    },
    {
        "slug": "89-sliding-window-distinct-colors-count",
        "title": "Sliding Window Distinct Colors Count",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Given an array of integers `colors` where each `colors[i]` denotes the color of the `i`-th item in a row, and an integer `k`, return an array where each entry is the count of distinct colors in each sliding window of size `k`."
        ),
        "cons": [
            "1 <= k <= colors.length <= 10^5",
            "1 <= colors[i] <= 10^5"
        ],
        "hints": [
            "Maintain a frequency map of colors in the current window of size k.",
            "When sliding by 1, decrement frequency of outgoing color (remove if 0) and increment frequency of incoming color."
        ],
        "explanations": [
            "colors = [1, 2, 1, 3, 4], k = 3 -> [2, 3, 3].",
            "colors = [1, 1, 1], k = 2 -> [1, 1]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "distinctColorsInWindows",
        "params": [("colors", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import defaultdict
        freq = defaultdict(int)
        res = []
        for i, c in enumerate(colors):
            freq[c] += 1
            if i >= k:
                old = colors[i - k]
                freq[old] -= 1
                if freq[old] == 0:
                    del freq[old]
            if i >= k - 1:
                res.append(len(freq))
        return res""",
        "java": """        Map<Integer, Integer> freq = new HashMap<>();
        int n = colors.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            freq.put(colors[i], freq.getOrDefault(colors[i], 0) + 1);
            if (i >= k) {
                int old = colors[i - k];
                int count = freq.get(old);
                if (count == 1) freq.remove(old);
                else freq.put(old, count - 1);
            }
            if (i >= k - 1) {
                res[i - k + 1] = freq.size();
            }
        }
        return res;""",
        "visible": [
            {"colors": [1, 2, 1, 3, 4], "k": 3},
            {"colors": [1, 1, 1], "k": 2},
        ],
        "hidden": [
            {"colors": [5], "k": 1},
            {"colors": [1, 2, 3, 4, 5], "k": 2},
            {"colors": [1, 2, 3, 4, 5], "k": 5},
            {"colors": [2, 2, 2, 2], "k": 3},
            {"colors": [1, 2, 2, 3, 1, 4], "k": 4},
            {"colors": [10, 20, 10, 20, 10], "k": 3},
            {"colors": [7, 8, 9, 7, 8, 9], "k": 3},
            {"colors": [1, 2, 1, 2, 1, 2], "k": 2},
            {"colors": [100, 200, 300, 400], "k": 1},
            {"colors": [3, 1, 4, 1, 5, 9, 2, 6], "k": 4},
        ],
    },
    {
        "slug": "90-task-scheduler-with-cooldown-and-penalties",
        "title": "Task Scheduler with In-Order Cooldown Execution Time",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given an array of integer task IDs `tasks` which must be executed strictly in the given order.\n\n"
            "If a task of ID `x` was last completed at time step `t_prev`, it cannot be executed again until time step `t_prev + cooldown + 1`.\n\n"
            "Return the total time taken to execute all tasks in order starting at time step 1."
        ),
        "cons": [
            "1 <= tasks.length <= 10^5",
            "1 <= tasks[i] <= 10^9",
            "0 <= cooldown <= 10^5"
        ],
        "hints": [
            "Keep a hash map storing the last executed time of each task ID.",
            "For each task, cur_time = max(cur_time + 1, last_time[task] + cooldown + 1)."
        ],
        "explanations": [
            "tasks = [1, 2, 1, 2, 3, 1], cooldown = 3 -> time steps: 1(task 1), 2(task 2), 5(task 1), 6(task 2), 7(task 3), 9(task 1) -> 9.",
            "tasks = [5, 8, 8, 5], cooldown = 2 -> 1(5), 2(8), 5(8), 6(5) -> 6."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "minTimeToCompleteTasks",
        "params": [("tasks", "int[]"), ("cooldown", "int")],
        "ret": "int",
        "py": """        last_time = {}
        cur_time = 0
        for t in tasks:
            cur_time += 1
            if t in last_time:
                cur_time = max(cur_time, last_time[t] + cooldown + 1)
            last_time[t] = cur_time
        return cur_time""",
        "java": """        Map<Integer, Integer> lastTime = new HashMap<>();
        int curTime = 0;
        for (int t : tasks) {
            curTime++;
            if (lastTime.containsKey(t)) {
                curTime = Math.max(curTime, lastTime.get(t) + cooldown + 1);
            }
            lastTime.put(t, curTime);
        }
        return curTime;""",
        "visible": [
            {"tasks": [1, 2, 1, 2, 3, 1], "cooldown": 3},
            {"tasks": [5, 8, 8, 5], "cooldown": 2},
        ],
        "hidden": [
            {"tasks": [1], "cooldown": 5},
            {"tasks": [1, 1], "cooldown": 2},
            {"tasks": [1, 2, 3], "cooldown": 5},
            {"tasks": [1, 1, 1], "cooldown": 0},
            {"tasks": [1, 1, 1], "cooldown": 3},
            {"tasks": [4, 4, 4, 4], "cooldown": 1},
            {"tasks": [10, 20, 10, 20], "cooldown": 2},
            {"tasks": [1, 2, 3, 1, 2, 3], "cooldown": 2},
            {"tasks": [1, 2, 3, 1, 2, 3], "cooldown": 3},
            {"tasks": [100, 200, 300, 400], "cooldown": 10},
        ],
    },
    {
        "slug": "91-circular-queue-running-average",
        "title": "Design Circular Queue Running Average Tracker",
        "difficulty": "Easy",
        "subtopic": "Circular Queue",
        "companies": ["Google", "Apple"],
        "desc": (
            "Given a stream of integers and a window size, calculate the moving average of all integers in the sliding window.\n\n"
            "Implement the `CircularMovingAverage` class:\n"
            "- `CircularMovingAverage(int size)` Initializes the entity with the size of the window `size`.\n"
            "- `double next(int val)` Returns the moving average of the last `size` values of the stream."
        ),
        "cons": [
            "1 <= size <= 1000",
            "-10^5 <= val <= 10^5",
            "At most 10^4 calls will be made to next."
        ],
        "hints": [
            "Maintain a circular buffer of capacity size and a running sum."
        ],
        "explanations": [
            "size = 3: next(1) -> 1.0, next(10) -> (1+10)/2 = 5.5, next(3) -> (1+10+3)/3 = 4.66667, next(5) -> (10+3+5)/3 = 6.0."
        ],
        "time": "O(1) per next",
        "space": "O(size)",
        "compare": "float",
        "kind": "design",
        "className": "CircularMovingAverage",
        "ctorParams": [("size", "int")],
        "methods": [("next", [("val", "int")], "double")],
        "py_class": """class CircularMovingAverage:
    def __init__(self, size: int) -> None:
        self.size = size
        self.buf = [0] * size
        self.head = 0
        self.count = 0
        self.total = 0

    def next(self, val: int) -> float:
        if self.count == self.size:
            self.total -= self.buf[self.head]
        else:
            self.count += 1
        self.buf[self.head] = val
        self.total += val
        self.head = (self.head + 1) % self.size
        return self.total / self.count
""",
        "java_class": """class CircularMovingAverage {
    private int[] buf;
    private int size;
    private int head;
    private int count;
    private double total;

    public CircularMovingAverage(int size) {
        this.size = size;
        this.buf = new int[size];
        this.head = 0;
        this.count = 0;
        this.total = 0;
    }

    public double next(int val) {
        if (count == size) {
            total -= buf[head];
        } else {
            count++;
        }
        buf[head] = val;
        total += val;
        head = (head + 1) % size;
        return total / count;
    }
}
""",
        "visible": [
            {
                "ops": ["CircularMovingAverage", "next", "next", "next", "next"],
                "args": [[3], [1], [10], [3], [5]],
            },
            {
                "ops": ["CircularMovingAverage", "next", "next"],
                "args": [[1], [4], [8]],
            },
        ],
        "hidden": [
            {"ops": ["CircularMovingAverage", "next"], "args": [[5], [100]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next"], "args": [[2], [2], [4], [6]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next", "next"], "args": [[4], [1], [2], [3], [4]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next"], "args": [[3], [0], [0], [0]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next"], "args": [[2], [-5], [5], [-5]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next", "next"], "args": [[2], [10], [20], [30], [40]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next"], "args": [[5], [10], [20], [30]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next", "next"], "args": [[1], [7], [14], [21], [28]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next"], "args": [[3], [100], [-100], [50]]},
            {"ops": ["CircularMovingAverage", "next", "next", "next", "next"], "args": [[3], [1], [2], [3], [4]]},
        ],
    },
    {
        "slug": "92-two-stack-deque-implementation",
        "title": "Design Double-Ended Queue Using Two Stacks",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Microsoft", "Google"],
        "desc": (
            "Design a double-ended queue (deque) using two stacks with standard LIFO stack operations.\n\n"
            "Implement `TwoStackDeque`:\n"
            "- `void pushFront(int val)` Inserts `val` at the front.\n"
            "- `void pushBack(int val)` Inserts `val` at the back.\n"
            "- `int popFront()` Removes and returns the front item, or `-1` if empty.\n"
            "- `int popBack()` Removes and returns the back item, or `-1` if empty.\n"
            "- `int getFront()` Returns the front item without removing, or `-1` if empty.\n"
            "- `int getBack()` Returns the back item without removing, or `-1` if empty.\n"
            "- `boolean isEmpty()` Returns `true` if empty, `false` otherwise."
        ),
        "cons": [
            "-10^4 <= val <= 10^4",
            "At most 1000 calls to all methods."
        ],
        "hints": [
            "Use two dynamic stacks (frontStack and backStack).",
            "When one stack becomes empty during pop or peek, rebalance half of the elements from the non-empty stack."
        ],
        "explanations": [
            "pushBack(1), pushBack(2), pushFront(0) -> [0, 1, 2]. getFront() -> 0, getBack() -> 2, popFront() -> 0."
        ],
        "time": "O(1) amortized per operation",
        "space": "O(n)",
        "kind": "design",
        "className": "TwoStackDeque",
        "ctorParams": [],
        "methods": [
            ("pushFront", [("val", "int")], "void"),
            ("pushBack", [("val", "int")], "void"),
            ("popFront", [], "int"),
            ("popBack", [], "int"),
            ("getFront", [], "int"),
            ("getBack", [], "int"),
            ("isEmpty", [], "boolean"),
        ],
        "py_class": """class TwoStackDeque:
    def __init__(self) -> None:
        self.front_st = []
        self.back_st = []

    def pushFront(self, val: int) -> None:
        self.front_st.append(val)

    def pushBack(self, val: int) -> None:
        self.back_st.append(val)

    def _rebalance(self) -> None:
        if not self.front_st and not self.back_st:
            return
        elements = self.front_st[::-1] + self.back_st
        mid = len(elements) // 2
        self.front_st = elements[:mid][::-1]
        self.back_st = elements[mid:]

    def popFront(self) -> int:
        if not self.front_st:
            self._rebalance()
        if not self.front_st:
            return self.back_st.pop() if self.back_st else -1
        return self.front_st.pop()

    def popBack(self) -> int:
        if not self.back_st:
            self._rebalance()
        if not self.back_st:
            return self.front_st.pop() if self.front_st else -1
        return self.back_st.pop()

    def getFront(self) -> int:
        if not self.front_st:
            self._rebalance()
        if not self.front_st:
            return self.back_st[0] if self.back_st else -1
        return self.front_st[-1]

    def getBack(self) -> int:
        if not self.back_st:
            self._rebalance()
        if not self.back_st:
            return self.front_st[0] if self.front_st else -1
        return self.back_st[-1]

    def isEmpty(self) -> bool:
        return len(self.front_st) == 0 and len(self.back_st) == 0
""",
        "java_class": """class TwoStackDeque {
    private List<Integer> frontSt = new ArrayList<>();
    private List<Integer> backSt = new ArrayList<>();

    public TwoStackDeque() {}

    public void pushFront(int val) {
        frontSt.add(val);
    }

    public void pushBack(int val) {
        backSt.add(val);
    }

    private void rebalance() {
        if (frontSt.isEmpty() && backSt.isEmpty()) return;
        List<Integer> all = new ArrayList<>();
        for (int i = frontSt.size() - 1; i >= 0; i--) all.add(frontSt.get(i));
        all.addAll(backSt);
        frontSt.clear();
        backSt.clear();
        int mid = all.size() / 2;
        for (int i = mid - 1; i >= 0; i--) frontSt.add(all.get(i));
        for (int i = mid; i < all.size(); i++) backSt.add(all.get(i));
    }

    public int popFront() {
        if (frontSt.isEmpty()) rebalance();
        if (frontSt.isEmpty()) {
            return backSt.isEmpty() ? -1 : backSt.remove(0);
        }
        return frontSt.remove(frontSt.size() - 1);
    }

    public int popBack() {
        if (backSt.isEmpty()) rebalance();
        if (backSt.isEmpty()) {
            return frontSt.isEmpty() ? -1 : frontSt.remove(0);
        }
        return backSt.remove(backSt.size() - 1);
    }

    public int getFront() {
        if (frontSt.isEmpty()) rebalance();
        if (frontSt.isEmpty()) {
            return backSt.isEmpty() ? -1 : backSt.get(0);
        }
        return frontSt.get(frontSt.size() - 1);
    }

    public int getBack() {
        if (backSt.isEmpty()) rebalance();
        if (backSt.isEmpty()) {
            return frontSt.isEmpty() ? -1 : frontSt.get(0);
        }
        return backSt.get(backSt.size() - 1);
    }

    public boolean isEmpty() {
        return frontSt.isEmpty() && backSt.isEmpty();
    }
}
""",
        "visible": [
            {
                "ops": ["TwoStackDeque", "pushBack", "pushBack", "pushFront", "getFront", "getBack", "popFront"],
                "args": [[], [1], [2], [0], [], [], []],
            },
            {
                "ops": ["TwoStackDeque", "isEmpty", "popFront", "popBack", "getFront", "getBack"],
                "args": [[], [], [], [], [], []],
            },
        ],
        "hidden": [
            {"ops": ["TwoStackDeque", "pushFront", "popFront"], "args": [[], [10], []]},
            {"ops": ["TwoStackDeque", "pushBack", "popBack"], "args": [[], [20], []]},
            {"ops": ["TwoStackDeque", "pushFront", "popBack"], "args": [[], [30], []]},
            {"ops": ["TwoStackDeque", "pushBack", "popFront"], "args": [[], [40], []]},
            {"ops": ["TwoStackDeque", "pushFront", "pushBack", "popFront", "popBack"], "args": [[], [1], [2], [], []]},
            {"ops": ["TwoStackDeque", "pushBack", "pushBack", "pushBack", "popFront", "popFront", "popFront"], "args": [[], [1], [2], [3], [], [], []]},
            {"ops": ["TwoStackDeque", "pushFront", "pushFront", "pushFront", "popBack", "popBack", "popBack"], "args": [[], [1], [2], [3], [], [], []]},
            {"ops": ["TwoStackDeque", "pushFront", "getFront", "pushBack", "getBack"], "args": [[], [5], [], [10], []]},
            {"ops": ["TwoStackDeque", "isEmpty", "pushBack", "isEmpty", "popBack", "isEmpty"], "args": [[], [], [7], [], [], []]},
            {"ops": ["TwoStackDeque", "pushBack", "pushFront", "getBack", "getFront"], "args": [[], [9], [8], [], []]},
        ],
    },
    {
        "slug": "93-as-far-from-water-as-possible-bfs",
        "title": "As Far from Water as Possible Multi-Source BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "Given an `n x n` grid containing only values `0` (water) and `1` (land), find a land cell such that its distance to the nearest water cell is maximized, and return the distance.\n\n"
            "If no water cell or no land cell exists in the grid, return `-1`.\n\n"
            "The distance used here is the Manhattan distance: `|x0 - x1| + |y0 - y1|`."
        ),
        "cons": [
            "n == grid.length",
            "n == grid[i].length",
            "1 <= n <= 100",
            "grid[i][j] is 0 or 1."
        ],
        "hints": [
            "Use multi-source BFS starting with all water cells (0s) in the queue.",
            "Distance increases level by level; find the maximum distance among land cells (1s)."
        ],
        "explanations": [
            "grid = [[1,0,1],[0,0,0],[1,0,1]] -> max distance to water from land is 1.",
            "grid = [[0,0,0],[0,0,0],[0,0,0]] -> only water, return -1."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "maxDistanceToWater",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(grid)
        q = deque()
        water_count = 0
        land_count = 0
        dist = [[-1] * n for _ in range(n)]
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 0:
                    water_count += 1
                    dist[r][c] = 0
                    q.append((r, c))
                else:
                    land_count += 1
        if water_count == 0 or land_count == 0:
            return -1
        max_d = 0
        while q:
            r, c = q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    if grid[nr][nc] == 1:
                        max_d = max(max_d, dist[nr][nc])
                    q.append((nr, nc))
        return max_d""",
        "java": """        int n = grid.length;
        Queue<int[]> q = new ArrayDeque<>();
        int waterCount = 0, landCount = 0;
        int[][] dist = new int[n][n];
        for (int[] row : dist) Arrays.fill(row, -1);
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 0) {
                    waterCount++;
                    dist[r][c] = 0;
                    q.offer(new int[]{r, c});
                } else {
                    landCount++;
                }
            }
        }
        if (waterCount == 0 || landCount == 0) return -1;
        int maxD = 0;
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1];
            for (int[] d : dirs) {
                int nr = r + d[0], nc = c + d[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && dist[nr][nc] == -1) {
                    dist[nr][nc] = dist[r][c] + 1;
                    if (grid[nr][nc] == 1) {
                        maxD = Math.max(maxD, dist[nr][nc]);
                    }
                    q.offer(new int[]{nr, nc});
                }
            }
        }
        return maxD;""",
        "visible": [
            {"grid": [[1, 0, 1], [0, 0, 0], [1, 0, 1]]},
            {"grid": [[0, 0, 0], [0, 0, 0], [0, 0, 0]]},
        ],
        "hidden": [
            {"grid": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"grid": [[0, 1], [1, 1]]},
            {"grid": [[0, 0], [0, 1]]},
            {"grid": [[1, 0], [0, 1]]},
            {"grid": [[0, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]},
            {"grid": [[0, 1, 0], [1, 1, 1], [0, 1, 0]]},
            {"grid": [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]},
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[1, 0, 0], [0, 0, 0], [0, 0, 1]]},
        ],
    },
    {
        "slug": "94-shortest-bridge-between-islands-bfs",
        "title": "Shortest Bridge Between Two Islands BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "You are given an `n x n` binary matrix `grid` where `1` represents land and `0` represents water.\n\n"
            "An island is a 4-directionally connected group of `1`s not connected to any other `1`s. There are exactly two islands in `grid`.\n\n"
            "You may change `0`s to `1`s to connect the two islands to form one island.\n\n"
            "Return the smallest number of `0`s you must flip to connect the two islands."
        ),
        "cons": [
            "2 <= n <= 100",
            "grid.length == n",
            "grid[i].length == n",
            "grid[i][j] is either 0 or 1.",
            "There are exactly two islands in grid."
        ],
        "hints": [
            "Find the first island using DFS and enqueue all of its boundary cells.",
            "Run multi-source BFS expanding outwards from the first island until reaching any cell of the second island."
        ],
        "explanations": [
            "grid = [[0,1],[1,0]] -> 1 flip.",
            "grid = [[0,1,0],[0,0,0],[0,0,1]] -> 2 flips.",
            "grid = [[1,1,1,1,1],[1,0,0,0,1],[1,0,1,0,1],[1,0,0,0,1],[1,1,1,1,1]] -> 1 flip."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "shortestBridge",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(grid), len(grid[0])
        q = deque()
        found = False
        def dfs(r, c):
            grid[r][c] = 2
            q.append((r, c, 0))
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    dfs(nr, nc)

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    dfs(r, c)
                    found = True
                    break
            if found:
                break

        while q:
            r, c, d = q.popleft()
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n:
                    if grid[nr][nc] == 1:
                        return d
                    elif grid[nr][nc] == 0:
                        grid[nr][nc] = 2
                        q.append((nr, nc, d + 1))
        return 0""",
        "java": """        int m = grid.length, n = grid[0].length;
        Queue<int[]> q = new ArrayDeque<>();
        boolean found = false;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) {
                    dfs(grid, r, c, m, n, q);
                    found = true;
                    break;
                }
            }
            if (found) break;
        }
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n) {
                    if (grid[nr][nc] == 1) return d;
                    if (grid[nr][nc] == 0) {
                        grid[nr][nc] = 2;
                        q.offer(new int[]{nr, nc, d + 1});
                    }
                }
            }
        }
        return 0;
    }

    private void dfs(int[][] grid, int r, int c, int m, int n, Queue<int[]> q) {
        grid[r][c] = 2;
        q.offer(new int[]{r, c, 0});
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        for (int[] d : dirs) {
            int nr = r + d[0], nc = c + d[1];
            if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                dfs(grid, nr, nc, m, n, q);
            }
        }""",
        "visible": [
            {"grid": [[0, 1], [1, 0]]},
            {"grid": [[0, 1, 0], [0, 0, 0], [0, 0, 1]]},
            {
                "grid": [
                    [1, 1, 1, 1, 1],
                    [1, 0, 0, 0, 1],
                    [1, 0, 1, 0, 1],
                    [1, 0, 0, 0, 1],
                    [1, 1, 1, 1, 1],
                ]
            },
        ],
        "hidden": [
            {"grid": [[1, 0], [0, 1]]},
            {"grid": [[0, 1, 1], [0, 0, 0], [1, 1, 0]]},
            {"grid": [[1, 0, 0], [0, 0, 0], [0, 0, 1]]},
            {"grid": [[1, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 1, 1]]},
            {"grid": [[1, 0, 0, 1], [1, 0, 0, 1], [1, 0, 0, 1], [1, 0, 0, 1]]},
            {"grid": [[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]},
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]},
            {"grid": [[1, 1, 1], [0, 0, 0], [1, 1, 1]]},
            {"grid": [[1, 0, 0], [0, 0, 0], [0, 1, 1]]},
            {"grid": [[1, 0, 0, 0], [1, 0, 0, 0], [0, 0, 1, 1], [0, 0, 0, 0]]},
        ],
    },
    {
        "slug": "95-minimum-genetic-mutation-bfs",
        "title": "Minimum Genetic Mutation Sequence BFS",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "A gene string can be represented by an 8-character long string, with choices from `'A'`, `'C'`, `'G'`, and `'T'`.\n\n"
            "Suppose we need to investigate a mutation from a gene string `startGene` to a gene string `endGene` where one mutation is defined as one single character changed in the gene string.\n\n"
            "For each mutation, the resulting gene string must exist in the given gene `bank`.\n\n"
            "Return the minimum number of mutations needed to mutate from `startGene` to `endGene`. If there is no such a mutation, return `-1`."
        ),
        "cons": [
            "startGene.length == 8",
            "endGene.length == 8",
            "0 <= bank.length <= 10",
            "bank[i].length == 8",
            "startGene, endGene, and bank[i] consist of only 'A', 'C', 'G', and 'T'."
        ],
        "hints": [
            "Use BFS with a queue starting from startGene.",
            "For each character, try mutating to the other 3 DNA nucleotides. Check if the resulting string is in bank."
        ],
        "explanations": [
            "start = 'AACCGGTT', end = 'AACCGGTA', bank = ['AACCGGTA'] -> 1 mutation.",
            "start = 'AACCGGTT', end = 'AAACGGTA', bank = ['AACCGGTA', 'AACCGCTA', 'AAACGGTA'] -> 2 mutations."
        ],
        "time": "O(B * 8 * 4)",
        "space": "O(B)",
        "kind": "function",
        "method": "minMutation",
        "params": [("startGene", "String"), ("endGene", "String"), ("bank", "String[]")],
        "ret": "int",
        "py": """        from collections import deque
        valid = set(bank)
        if endGene not in valid:
            return -1
        q = deque([(startGene, 0)])
        seen = {startGene}
        while q:
            gene, d = q.popleft()
            if gene == endGene:
                return d
            for i in range(8):
                for ch in "ACGT":
                    if ch != gene[i]:
                        nxt = gene[:i] + ch + gene[i+1:]
                        if nxt in valid and nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, d + 1))
        return -1""",
        "java": """        Set<String> valid = new HashSet<>(Arrays.asList(bank));
        if (!valid.contains(endGene)) return -1;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(startGene);
        seen.add(startGene);
        int d = 0;
        char[] chars = {'A', 'C', 'G', 'T'};
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(endGene)) return d;
                char[] arr = cur.toCharArray();
                for (int i = 0; i < 8; i++) {
                    char orig = arr[i];
                    for (char c : chars) {
                        if (c != orig) {
                            arr[i] = c;
                            String nxt = new String(arr);
                            if (valid.contains(nxt) && seen.add(nxt)) {
                                q.offer(nxt);
                            }
                        }
                    }
                    arr[i] = orig;
                }
            }
            d++;
        }
        return -1;""",
        "visible": [
            {"startGene": "AACCGGTT", "endGene": "AACCGGTA", "bank": ["AACCGGTA"]},
            {"startGene": "AACCGGTT", "endGene": "AAACGGTA", "bank": ["AACCGGTA", "AACCGCTA", "AAACGGTA"]},
        ],
        "hidden": [
            {"startGene": "AAAAACCC", "endGene": "AACCCCCC", "bank": ["AAAACCCC", "AAACCCCC", "AACCCCCC"]},
            {"startGene": "AACCGGTT", "endGene": "AACCGGTA", "bank": []},
            {"startGene": "AACCGGTT", "endGene": "AACCGGTT", "bank": []},
            {"startGene": "AAAAAAAA", "endGene": "CCCCCCCC", "bank": ["CAAAAAAA", "CCAAAAAA"]},
            {"startGene": "AACCGGTT", "endGene": "TTCCGGAA", "bank": ["AACCGGTA", "AACCGCTA", "AAACGGTA"]},
            {"startGene": "TTTTTTTT", "endGene": "TTTTTTTA", "bank": ["TTTTTTTA"]},
            {"startGene": "CCCCCCCC", "endGene": "CCCCCGGG", "bank": ["CCCCCCCG", "CCCCCCGG", "CCCCCGGG"]},
            {"startGene": "GATCGATC", "endGene": "GATCGATA", "bank": ["GATCGATA"]},
            {"startGene": "AACCGGTT", "endGene": "AAACGGTA", "bank": ["AACCGGTA", "AAACGGTA"]},
            {"startGene": "AACCGGTT", "endGene": "AACCGGTT", "bank": ["AACCGGTT"]},
        ],
    },
    {
        "slug": "96-word-ladder-ii-shortest-path-length",
        "title": "Word Ladder II Shortest Path Distance in Steps",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "Given two words, `beginWord` and `endWord`, and a dictionary `wordList`, return the number of edges (transitions) in the shortest transformation sequence from `beginWord` to `endWord`.\n\n"
            "If no such transformation sequence exists, return `-1`."
        ),
        "cons": [
            "1 <= beginWord.length <= 10",
            "endWord.length == beginWord.length",
            "1 <= wordList.length <= 500",
            "wordList[i].length == beginWord.length",
            "beginWord, endWord, and wordList[i] consist of lowercase English letters.",
            "beginWord != endWord",
            "All words in wordList are unique."
        ],
        "hints": [
            "Shortest number of transitions is simply ladderLength - 1.",
            "If endWord is not reachable or not in wordList, return -1."
        ],
        "explanations": [
            "beginWord = 'hit', endWord = 'cog', wordList = ['hot','dot','dog','lot','log','cog'] -> 4 transitions.",
            "beginWord = 'hit', endWord = 'cog', wordList = ['hot','dot','dog','lot','log'] -> -1."
        ],
        "time": "O(N * M * 26)",
        "space": "O(N * M)",
        "kind": "function",
        "method": "minTransformationSteps",
        "params": [("beginWord", "String"), ("endWord", "String"), ("wordList", "List<String>")],
        "ret": "int",
        "py": """        from collections import deque
        words = set(wordList)
        if endWord not in words:
            return -1
        q = deque([(beginWord, 0)])
        seen = {beginWord}
        while q:
            w, steps = q.popleft()
            if w == endWord:
                return steps
            for i in range(len(w)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c != w[i]:
                        nxt = w[:i] + c + w[i+1:]
                        if nxt in words and nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, steps + 1))
        return -1""",
        "java": """        Set<String> words = new HashSet<>(wordList);
        if (!words.contains(endWord)) return -1;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(beginWord);
        seen.add(beginWord);
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(endWord)) return steps;
                char[] arr = cur.toCharArray();
                for (int i = 0; i < arr.length; i++) {
                    char orig = arr[i];
                    for (char c = 'a'; c <= 'z'; c++) {
                        if (c != orig) {
                            arr[i] = c;
                            String nxt = new String(arr);
                            if (words.contains(nxt) && seen.add(nxt)) {
                                q.offer(nxt);
                            }
                        }
                    }
                    arr[i] = orig;
                }
            }
            steps++;
        }
        return -1;""",
        "visible": [
            {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog", "lot", "log", "cog"]},
            {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog", "lot", "log"]},
        ],
        "hidden": [
            {"beginWord": "a", "endWord": "c", "wordList": ["a", "b", "c"]},
            {"beginWord": "red", "endWord": "tax", "wordList": ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]},
            {"beginWord": "hot", "endWord": "dog", "wordList": ["hot", "dog"]},
            {"beginWord": "hot", "endWord": "dog", "wordList": ["hot", "cog", "dog", "tot", "hog", "hop", "pot"]},
            {"beginWord": "game", "endWord": "thee", "wordList": ["fame", "fate", "hate", "have", "thee"]},
            {"beginWord": "ab", "endWord": "cd", "wordList": ["cb", "cd"]},
            {"beginWord": "lead", "endWord": "gold", "wordList": ["load", "goad", "gold"]},
            {"beginWord": "cat", "endWord": "sag", "wordList": ["bat", "bag", "sag"]},
            {"beginWord": "lost", "endWord": "cost", "wordList": ["most", "cost"]},
            {"beginWord": "talk", "endWord": "tail", "wordList": ["tall", "tail"]},
        ],
    },
    {
        "slug": "97-circular-queue-median-finder",
        "title": "Design Circular Buffer Median Tracker",
        "difficulty": "Hard",
        "subtopic": "Circular Queue",
        "companies": ["Apple", "Google", "Amazon"],
        "desc": (
            "Design a circular sliding window data structure `CircularMedianTracker` with a fixed window size that maintains the median of elements.\n\n"
            "Implement `CircularMedianTracker`:\n"
            "- `CircularMedianTracker(int windowSize)` Initializes tracker with maximum window size `windowSize`.\n"
            "- `void add(int val)` Appends `val` to the circular window. If full, the oldest value is evicted.\n"
            "- `double findMedian()` Returns the median of the elements currently in the window. If size is even, return the average of the two middle elements.\n"
            "- `int size()` Returns the number of elements currently in the window."
        ),
        "cons": [
            "1 <= windowSize <= 1000",
            "-10^5 <= val <= 10^5",
            "At most 1000 calls to add, findMedian, and size."
        ],
        "hints": [
            "Maintain a queue of elements for chronological eviction and a sorted list for fast median lookup."
        ],
        "explanations": [
            "windowSize = 3: add(1), add(2), findMedian() -> 1.5, add(3), findMedian() -> 2.0, add(4) (evicts 1) -> window is [2, 3, 4], findMedian() -> 3.0."
        ],
        "time": "O(windowSize) per add, O(1) findMedian",
        "space": "O(windowSize)",
        "compare": "float",
        "kind": "design",
        "className": "CircularMedianTracker",
        "ctorParams": [("windowSize", "int")],
        "methods": [
            ("add", [("val", "int")], "void"),
            ("findMedian", [], "double"),
            ("size", [], "int"),
        ],
        "py_class": """import bisect
from collections import deque
class CircularMedianTracker:
    def __init__(self, windowSize: int) -> None:
        self.k = windowSize
        self.q = deque()
        self.sorted_list = []

    def add(self, val: int) -> None:
        if len(self.q) == self.k:
            old = self.q.popleft()
            idx = bisect.bisect_left(self.sorted_list, old)
            self.sorted_list.pop(idx)
        self.q.append(val)
        bisect.insort(self.sorted_list, val)

    def findMedian(self) -> float:
        n = len(self.sorted_list)
        if n == 0:
            return 0.0
        if n % 2 == 1:
            return float(self.sorted_list[n // 2])
        return (self.sorted_list[n // 2 - 1] + self.sorted_list[n // 2]) / 2.0

    def size(self) -> int:
        return len(self.sorted_list)
""",
        "java_class": """class CircularMedianTracker {
    private int k;
    private ArrayDeque<Integer> q = new ArrayDeque<>();
    private List<Double> sorted = new ArrayList<>();

    public CircularMedianTracker(int windowSize) {
        this.k = windowSize;
    }

    public void add(int val) {
        if (q.size() == k) {
            int old = q.pollFirst();
            int idx = Collections.binarySearch(sorted, (double) old);
            if (idx < 0) idx = -idx - 1;
            sorted.remove(idx);
        }
        q.offerLast(val);
        int ins = Collections.binarySearch(sorted, (double) val);
        if (ins < 0) ins = -ins - 1;
        sorted.add(ins, (double) val);
    }

    public double findMedian() {
        int n = sorted.size();
        if (n == 0) return 0.0;
        if (n % 2 == 1) return sorted.get(n / 2);
        return (sorted.get(n / 2 - 1) + sorted.get(n / 2)) / 2.0;
    }

    public int size() {
        return sorted.size();
    }
}
""",
        "visible": [
            {
                "ops": ["CircularMedianTracker", "add", "add", "findMedian", "add", "findMedian", "add", "findMedian"],
                "args": [[3], [1], [2], [], [3], [], [4], []],
            },
            {
                "ops": ["CircularMedianTracker", "size", "add", "findMedian"],
                "args": [[2], [], [5], []],
            },
        ],
        "hidden": [
            {"ops": ["CircularMedianTracker", "add", "findMedian"], "args": [[1], [10], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "findMedian"], "args": [[2], [4], [8], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "add", "size"], "args": [[2], [1], [2], [3], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "add", "findMedian"], "args": [[3], [10], [20], [30], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "findMedian"], "args": [[5], [-5], [5], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "add", "add", "findMedian"], "args": [[2], [1], [100], [2], [200], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "size", "findMedian"], "args": [[4], [7], [7], [], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "add", "findMedian"], "args": [[3], [9], [1], [5], []]},
            {"ops": ["CircularMedianTracker", "size"], "args": [[10], []]},
            {"ops": ["CircularMedianTracker", "add", "add", "add", "findMedian"], "args": [[2], [3], [1], [2], []]},
        ],
    },
    {
        "slug": "98-task-scheduler-max-unique-streak",
        "title": "Task Scheduler Maximum Subarray of Distinct Tasks",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "Given an array of integer task IDs `tasks`, find the maximum length of a contiguous subarray of tasks such that all tasks in the subarray are distinct."
        ),
        "cons": [
            "1 <= tasks.length <= 10^5",
            "1 <= tasks[i] <= 10^9"
        ],
        "hints": [
            "Use a sliding window [left, right] and a hash set (or last seen index map) to track elements."
        ],
        "explanations": [
            "tasks = [4, 2, 4, 5, 6] -> subarray [2, 4, 5, 6] has length 4.",
            "tasks = [1, 1, 1] -> length 1."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "maxUniqueTaskStreak",
        "params": [("tasks", "int[]")],
        "ret": "int",
        "py": """        seen = {}
        left = 0
        max_len = 0
        for right, t in enumerate(tasks):
            if t in seen and seen[t] >= left:
                left = seen[t] + 1
            seen[t] = right
            max_len = max(max_len, right - left + 1)
        return max_len""",
        "java": """        Map<Integer, Integer> seen = new HashMap<>();
        int left = 0, maxLen = 0;
        for (int right = 0; right < tasks.length; right++) {
            int t = tasks[right];
            if (seen.containsKey(t) && seen.get(t) >= left) {
                left = seen.get(t) + 1;
            }
            seen.put(t, right);
            maxLen = Math.max(maxLen, right - left + 1);
        }
        return maxLen;""",
        "visible": [
            {"tasks": [4, 2, 4, 5, 6]},
            {"tasks": [1, 1, 1]},
        ],
        "hidden": [
            {"tasks": [1]},
            {"tasks": [1, 2, 3, 4, 5]},
            {"tasks": [5, 4, 3, 2, 1]},
            {"tasks": [1, 2, 1, 3, 4, 2, 3]},
            {"tasks": [10, 20, 30, 10, 20, 30]},
            {"tasks": [1, 2, 3, 1, 2, 3, 4]},
            {"tasks": [9, 9, 9, 9, 9]},
            {"tasks": [1, 2, 3, 2, 1]},
            {"tasks": [100, 200, 300, 400, 500, 100]},
            {"tasks": [1, 2, 1, 2, 1, 2]},
        ],
    },
    {
        "slug": "99-minimum-knight-moves-target-obstacle-bfs",
        "title": "Minimum Knight Moves on Grid with Obstacles",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon"],
        "desc": (
            "On an `n x n` chessboard where rows and columns are 0-indexed from `0` to `n - 1`, a knight starts at cell `start = [startRow, startCol]` and wants to reach `target = [targetRow, targetCol]`.\n\n"
            "There are obstacles at given coordinates `obstacles` where `obstacles[i] = [r_i, c_i]`. The knight cannot land on an obstacle.\n\n"
            "Return the minimum number of moves required for the knight to reach `target`, or `-1` if it is impossible."
        ),
        "cons": [
            "2 <= n <= 50",
            "start.length == target.length == 2",
            "0 <= startRow, startCol, targetRow, targetCol < n",
            "0 <= obstacles.length <= 100",
            "obstacles[i].length == 2",
            "start and target will not be on an obstacle."
        ],
        "hints": [
            "Run standard BFS with an ArrayDeque on the n x n board.",
            "Mark visited cells and obstacles to prevent repeated visits."
        ],
        "explanations": [
            "n = 5, start = [0,0], target = [2,1], obstacles = [] -> 1 move.",
            "n = 3, start = [0,0], target = [1,1], obstacles = [] -> impossible on 3x3 board, return -1."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "minKnightMovesWithObstacles",
        "params": [("n", "int"), ("start", "int[]"), ("target", "int[]"), ("obstacles", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        sr, sc = start[0], start[1]
        tr, tc = target[0], target[1]
        if sr == tr and sc == tc:
            return 0
        blocked = {(r, c) for r, c in obstacles}
        q = deque([(sr, sc, 0)])
        seen = {(sr, sc)}
        dirs = [(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
        while q:
            r, c, d = q.popleft()
            if r == tr and c == tc:
                return d
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in blocked and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1""",
        "java": """        int sr = start[0], sc = start[1];
        int tr = target[0], tc = target[1];
        if (sr == tr && sc == tc) return 0;
        boolean[][] blocked = new boolean[n][n];
        for (int[] obs : obstacles) {
            blocked[obs[0]][obs[1]] = true;
        }
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[n][n];
        q.offer(new int[]{sr, sc, 0});
        seen[sr][sc] = true;
        int[][] dirs = {{1,2},{2,1},{2,-1},{1,-2},{-1,-2},{-2,-1},{-2,1},{-1,2}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            if (r == tr && c == tc) return d;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && !blocked[nr][nc] && !seen[nr][nc]) {
                    seen[nr][nc] = true;
                    q.offer(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {"n": 5, "start": [0, 0], "target": [2, 1], "obstacles": []},
            {"n": 3, "start": [0, 0], "target": [1, 1], "obstacles": []},
        ],
        "hidden": [
            {"n": 4, "start": [0, 0], "target": [3, 3], "obstacles": []},
            {"n": 5, "start": [0, 0], "target": [4, 4], "obstacles": []},
            {"n": 5, "start": [0, 0], "target": [2, 1], "obstacles": [[2, 1]]},
            {"n": 6, "start": [0, 0], "target": [5, 5], "obstacles": [[1, 2], [2, 1]]},
            {"n": 8, "start": [0, 0], "target": [7, 7], "obstacles": []},
            {"n": 10, "start": [0, 0], "target": [9, 9], "obstacles": []},
            {"n": 4, "start": [0, 0], "target": [0, 0], "obstacles": []},
            {"n": 5, "start": [1, 1], "target": [3, 3], "obstacles": []},
            {"n": 6, "start": [0, 0], "target": [1, 1], "obstacles": []},
            {"n": 5, "start": [0, 0], "target": [4, 0], "obstacles": []},
        ],
    },
    {
        "slug": "100-sliding-window-subsequence-min-window",
        "title": "Minimum Window Subsequence Length",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "Given strings `s1` and `s2`, return the minimum length of a contiguous substring `w` of `s1`, so that `s2` is a subsequence of `w`.\n\n"
            "If there is no such substring in `s1` that covers all characters in `s2`, return `-1`."
        ),
        "cons": [
            "1 <= s1.length <= 2 * 10^4",
            "1 <= s2.length <= 100",
            "s1 and s2 consist of lowercase English letters."
        ],
        "hints": [
            "Scan s1 to match s2 forward.",
            "Once all characters of s2 are matched at index right, match s2 backwards from right to find the optimal left start position."
        ],
        "explanations": [
            "s1 = 'abcdebdde', s2 = 'bde' -> minimum window substring is 'bcde' or 'bde' of length 3 ('bde').",
            "s1 = 'jmeqforevdlitz', s2 = 'k' -> -1."
        ],
        "time": "O(len(s1) * len(s2))",
        "space": "O(1)",
        "kind": "function",
        "method": "minWindowSubsequenceLength",
        "params": [("s1", "String"), ("s2", "String")],
        "ret": "int",
        "py": """        m, n = len(s1), len(s2)
        min_len = float('inf')
        i = 0
        while i < m:
            j = 0
            while i < m and j < n:
                if s1[i] == s2[j]:
                    j += 1
                i += 1
            if j < n:
                break
            # Backtrack
            end = i - 1
            j = n - 1
            k = end
            while k >= 0 and j >= 0:
                if s1[k] == s2[j]:
                    j -= 1
                k -= 1
            start = k + 1
            min_len = min(min_len, end - start + 1)
            i = start + 1
        return min_len if min_len != float('inf') else -1""",
        "java": """        int m = s1.length(), n = s2.length();
        int minLen = Integer.MAX_VALUE;
        int i = 0;
        while (i < m) {
            int j = 0;
            while (i < m && j < n) {
                if (s1.charAt(i) == s2.charAt(j)) {
                    j++;
                }
                i++;
            }
            if (j < n) break;
            int end = i - 1;
            j = n - 1;
            int k = end;
            while (k >= 0 && j >= 0) {
                if (s1.charAt(k) == s2.charAt(j)) {
                    j--;
                }
                k--;
            }
            int start = k + 1;
            minLen = Math.min(minLen, end - start + 1);
            i = start + 1;
        }
        return minLen == Integer.MAX_VALUE ? -1 : minLen;""",
        "visible": [
            {"s1": "abcdebdde", "s2": "bde"},
            {"s1": "jmeqforevdlitz", "s2": "k"},
        ],
        "hidden": [
            {"s1": "a", "s2": "a"},
            {"s1": "a", "s2": "b"},
            {"s1": "abc", "s2": "ac"},
            {"s1": "aaaaa", "s2": "aa"},
            {"s1": "fgrqsqsnodwmxzkzxwqegkndaa", "s2": "fn"},
            {"s1": "babbbbbbba", "s2": "ba"},
            {"s1": "cnhczmccqouqadqtmjjzl", "s2": "mm"},
            {"s1": "abacaba", "s2": "aba"},
            {"s1": "xyzabcdefxyz", "s2": "abc"},
            {"s1": "programming", "s2": "gram"},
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

    print(f"Generated {len(TASKS)} queues-deques problems (76-100) in {BASE}")


if __name__ == "__main__":
    main()
