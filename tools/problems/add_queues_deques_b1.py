#!/usr/bin/env python3
"""Generate queues-deques problems 11-40 (Batch 1) for AlgoPlay."""
from __future__ import annotations

import json
import random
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
        "slug": "11-task-scheduler",
        "title": "Task Scheduler with Cooldown",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "You are given an array of CPU tasks represented by letters `tasks`, and a cooling interval `n`.\n\n"
            "Each CPU interval is either busy with a task or idle. Identical tasks must be separated by at least `n` intervals due to cooldown.\n\n"
            "Return the minimum number of intervals the CPU will take to finish all the given tasks."
        ),
        "cons": [
            "1 <= tasks.length <= 10^4",
            "tasks[i] is an uppercase English letter.",
            "0 <= n <= 100"
        ],
        "hints": [
            "Count the frequency of each task.",
            "The task with maximum frequency determines the minimum frame size: (max_freq - 1) * (n + 1) + count_of_max_freq_tasks.",
            "If total tasks exceed this frame, no idle intervals are required."
        ],
        "explanations": [
            "For tasks = ['A','A','A','B','B','B'], n = 2: Sequence A -> B -> idle -> A -> B -> idle -> A -> B takes 8 intervals.",
            "For tasks = ['A','C','A','B','D','B'], n = 1: Sequence A -> B -> C -> D -> A -> B takes 6 intervals."
        ],
        "time": "O(m)",
        "space": "O(1)",
        "kind": "function",
        "method": "leastInterval",
        "params": [("tasks", "char[]"), ("n", "int")],
        "ret": "int",
        "py": """        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for c in counts.values() if c == max_f)
        return max(len(tasks), (max_f - 1) * (n + 1) + max_count)""",
        "java": """        int[] freq = new int[26];
        for (char c : tasks) {
            freq[c - 'A']++;
        }
        int maxF = 0;
        for (int f : freq) {
            if (f > maxF) maxF = f;
        }
        int maxCount = 0;
        for (int f : freq) {
            if (f == maxF) maxCount++;
        }
        int partCount = maxF - 1;
        int emptySlots = partCount * (n - (maxCount - 1));
        int availableTasks = tasks.length - maxF * maxCount;
        int idles = Math.max(0, emptySlots - availableTasks);
        return tasks.length + idles;""",
        "visible": [
            {"tasks": ["A", "A", "A", "B", "B", "B"], "n": 2},
            {"tasks": ["A", "C", "A", "B", "D", "B"], "n": 1},
            {"tasks": ["A", "A", "A", "B", "B", "B"], "n": 0},
        ],
        "hidden": [
            {"tasks": ["A"], "n": 5},
            {"tasks": ["A", "B", "C", "D"], "n": 2},
            {"tasks": ["A", "A", "A", "A"], "n": 3},
            {"tasks": ["A", "A", "B", "B", "C", "C", "D", "D"], "n": 2},
            {"tasks": ["A", "B", "A", "B", "A", "C"], "n": 2},
            {"tasks": ["A", "A", "A", "B", "B", "B", "C", "C", "C", "D", "D", "E"], "n": 2},
            {"tasks": ["X", "Y", "Z", "X", "Y", "Z", "X"], "n": 3},
            {"tasks": ["A"] * 20 + ["B"] * 10 + ["C"] * 5, "n": 4},
            {"tasks": [chr(ord('A') + random.Random(111).randint(0, 5)) for _ in range(300)], "n": 3},
            {"tasks": [chr(ord('A') + random.Random(112).randint(0, 10)) for _ in range(1000)], "n": 5},
        ]
    },
    {
        "slug": "12-design-front-middle-back-queue",
        "title": "Design Front Middle Back Queue",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "Design a queue that supports `push` and `pop` operations in the front, middle, and back.\n\n"
            "Implement the `FrontMiddleBackQueue` class:\n"
            "- `FrontMiddleBackQueue()` Initializes the queue.\n"
            "- `void pushFront(int val)` Adds `val` to the front of the queue.\n"
            "- `void pushMiddle(int val)` Adds `val` to the middle of the queue. If there are two middle positions, add it to the front-middle.\n"
            "- `void pushBack(int val)` Adds `val` to the back of the queue.\n"
            "- `int popFront()` Removes the front element and returns it. If the queue is empty, returns `-1`.\n"
            "- `int popMiddle()` Removes the middle element and returns it. If there are two middle positions, remove the front-middle. If the queue is empty, returns `-1`.\n"
            "- `int popBack()` Removes the back element and returns it. If the queue is empty, returns `-1`."
        ),
        "cons": [
            "1 <= val <= 1000",
            "At most 1000 calls will be made to pushFront, pushMiddle, pushBack, popFront, popMiddle, and popBack."
        ],
        "hints": [
            "Use two double-ended queues (deques): left (for the first half) and right (for the second half).",
            "Maintain the invariant: len(left) == len(right) or len(left) == len(right) - 1."
        ],
        "explanations": [
            "Operations execute push and pop at front, middle, and back in O(1) amortized time maintaining balance.",
            "Popping from an empty queue returns -1."
        ],
        "time": "O(1) per operation",
        "space": "O(n)",
        "kind": "design",
        "className": "FrontMiddleBackQueue",
        "ctorParams": [],
        "methods": [
            ("pushFront", [("val", "int")], "void"),
            ("pushMiddle", [("val", "int")], "void"),
            ("pushBack", [("val", "int")], "void"),
            ("popFront", [], "int"),
            ("popMiddle", [], "int"),
            ("popBack", [], "int"),
        ],
        "py_class": """class FrontMiddleBackQueue:
    def __init__(self):
        from collections import deque
        self.left = deque()
        self.right = deque()

    def _balance(self):
        while len(self.left) > len(self.right):
            self.right.appendleft(self.left.pop())
        while len(self.right) > len(self.left) + 1:
            self.left.append(self.right.popleft())

    def pushFront(self, val: int) -> None:
        self.left.appendleft(val)
        self._balance()

    def pushMiddle(self, val: int) -> None:
        if len(self.left) == len(self.right):
            self.right.appendleft(val)
        else:
            self.left.append(val)
        self._balance()

    def pushBack(self, val: int) -> None:
        self.right.append(val)
        self._balance()

    def popFront(self) -> int:
        if not self.left and not self.right:
            return -1
        res = self.left.popleft() if self.left else self.right.popleft()
        self._balance()
        return res

    def popMiddle(self) -> int:
        if not self.left and not self.right:
            return -1
        if len(self.left) == len(self.right):
            res = self.left.pop()
        else:
            res = self.right.popleft()
        self._balance()
        return res

    def popBack(self) -> int:
        if not self.left and not self.right:
            return -1
        res = self.right.pop()
        self._balance()
        return res
""",
        "java_class": """class FrontMiddleBackQueue {
    private Deque<Integer> left = new ArrayDeque<>();
    private Deque<Integer> right = new ArrayDeque<>();

    public FrontMiddleBackQueue() {}

    private void balance() {
        while (left.size() > right.size()) {
            right.addFirst(left.pollLast());
        }
        while (right.size() > left.size() + 1) {
            left.addLast(right.pollFirst());
        }
    }

    public void pushFront(int val) {
        left.addFirst(val);
        balance();
    }

    public void pushMiddle(int val) {
        if (left.size() == right.size()) {
            right.addFirst(val);
        } else {
            left.addLast(val);
        }
        balance();
    }

    public void pushBack(int val) {
        right.addLast(val);
        balance();
    }

    public int popFront() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res = !left.isEmpty() ? left.pollFirst() : right.pollFirst();
        balance();
        return res;
    }

    public int popMiddle() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res;
        if (left.size() == right.size()) {
            res = left.pollLast();
        } else {
            res = right.pollFirst();
        }
        balance();
        return res;
    }

    public int popBack() {
        if (left.isEmpty() && right.isEmpty()) return -1;
        int res = right.pollLast();
        balance();
        return res;
    }
}
""",
        "visible": [
            {
                "ops": ["FrontMiddleBackQueue", "pushFront", "pushBack", "pushMiddle", "pushMiddle", "popFront", "popMiddle", "popMiddle", "popBack", "popFront"],
                "args": [[], [1], [2], [3], [4], [], [], [], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "popFront", "popMiddle", "popBack"],
                "args": [[], [], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "pushBack", "pushBack", "popMiddle"],
                "args": [[], [10], [20], []]
            }
        ],
        "hidden": [
            {
                "ops": ["FrontMiddleBackQueue", "pushFront", "pushFront", "pushFront", "popBack", "popBack", "popBack"],
                "args": [[], [1], [2], [3], [], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "pushMiddle", "pushMiddle", "pushMiddle", "popMiddle", "popMiddle"],
                "args": [[], [1], [2], [3], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "pushBack", "pushFront", "pushMiddle", "popFront", "popBack", "popMiddle"],
                "args": [[], [1], [2], [3], [], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "pushMiddle", "popBack", "popFront", "popMiddle"],
                "args": [[], [5], [], [], []]
            },
            {
                "ops": ["FrontMiddleBackQueue", "pushFront", "pushBack", "pushMiddle", "popMiddle", "pushFront", "popBack"],
                "args": [[], [10], [20], [15], [], [5], []]
            },
            {
                "ops": ["FrontMiddleBackQueue"] + ["pushBack"] * 20 + ["popMiddle"] * 20,
                "args": [[]] + [[i] for i in range(1, 21)] + [[] for _ in range(20)]
            },
            {
                "ops": ["FrontMiddleBackQueue"] + ["pushFront"] * 20 + ["popFront"] * 20,
                "args": [[]] + [[i] for i in range(1, 21)] + [[] for _ in range(20)]
            },
            {
                "ops": ["FrontMiddleBackQueue"] + ["pushMiddle"] * 20 + ["popBack"] * 20,
                "args": [[]] + [[i] for i in range(1, 21)] + [[] for _ in range(20)]
            },
            {
                "ops": ["FrontMiddleBackQueue"] + [random.Random(121).choice(["pushFront", "pushMiddle", "pushBack"]) if i < 100 else random.Random(122).choice(["popFront", "popMiddle", "popBack"]) for i in range(200)],
                "args": [[]] + [[random.Random(123 + i).randint(1, 100)] if i < 100 else [] for i in range(200)]
            },
            {
                "ops": ["FrontMiddleBackQueue"] + [random.Random(124).choice(["pushFront", "pushMiddle", "pushBack", "popFront", "popMiddle", "popBack"]) for _ in range(300)],
                "args": [[]] + [[random.Random(125 + i).randint(1, 500)] if "push" in op else [] for i, op in enumerate([random.Random(124).choice(["pushFront", "pushMiddle", "pushBack", "popFront", "popMiddle", "popBack"]) for _ in range(300)])]
            }
        ]
    },
    {
        "slug": "13-first-unique-character-stream",
        "title": "First Unique Character in a Stream",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "Given a stream of characters represented by string `s`, find the first non-repeating character after reading each character of the stream.\n\n"
            "If at any point there is no non-repeating character, record `'#'` for that point.\n\n"
            "Return a string of the same length as `s` representing the first non-repeating character after each arrival."
        ),
        "cons": [
            "1 <= s.length <= 10^5",
            "s consists of lowercase English letters."
        ],
        "hints": [
            "Use a queue to keep track of the arrival order of characters and an array of frequencies.",
            "Pop from the queue while the front character's frequency > 1."
        ],
        "explanations": [
            "For 'aabc', stream develops: 'a'->'a', 'aa'->'#' (both repeated), 'aab'->'b', 'aabc'->'b'. Result is 'a#bb'.",
            "For 'zz', stream develops: 'z'->'z', 'zz'->'#'. Result is 'z#'."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "firstNonRepeating",
        "params": [("s", "String")],
        "ret": "String",
        "py": """        from collections import deque
        freq = {}
        q = deque()
        res = []
        for c in s:
            freq[c] = freq.get(c, 0) + 1
            q.append(c)
            while q and freq[q[0]] > 1:
                q.popleft()
            res.append(q[0] if q else '#')
        return "".join(res)""",
        "java": """        int[] count = new int[26];
        Deque<Character> q = new ArrayDeque<>();
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            char c = s.charAt(i);
            count[c - 'a']++;
            q.addLast(c);
            while (!q.isEmpty() && count[q.peekFirst() - 'a'] > 1) {
                q.pollFirst();
            }
            sb.append(q.isEmpty() ? '#' : q.peekFirst());
        }
        return sb.toString();""",
        "visible": [
            {"s": "aabc"},
            {"s": "zz"},
            {"s": "abac"},
        ],
        "hidden": [
            {"s": "a"},
            {"s": "abcdef"},
            {"s": "aabbcc"},
            {"s": "zxyxy"},
            {"s": "racecar"},
            {"s": "datastructures"},
            {"s": "antigravity"},
            {"s": "leetcode"},
            {"s": "".join(random.Random(131).choice("abcdefghijklm") for _ in range(400))},
            {"s": "".join(random.Random(132).choice("abcdefghijklmnopqrstuvwxyz") for _ in range(1000))},
        ]
    },
    {
        "slug": "14-moving-average-from-data-stream",
        "title": "Moving Average from Data Stream",
        "difficulty": "Easy",
        "subtopic": "Circular Queue",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "Given a stream of integers and a window size, calculate the moving average of all integers in the sliding window.\n\n"
            "Implement the `MovingAverage` class:\n"
            "- `MovingAverage(int size)` Initializes the object with the size of the window `size`.\n"
            "- `double next(int val)` Returns the moving average of the last `size` values of the stream."
        ),
        "cons": [
            "1 <= size <= 1000",
            "-10^5 <= val <= 10^5",
            "At most 10^4 calls will be made to next."
        ],
        "hints": [
            "Use a queue or circular buffer of fixed capacity.",
            "Keep a running sum: add the incoming value, and subtract the popped value when window exceeds size."
        ],
        "explanations": [
            "MovingAverage(3): next(1) = 1/1 = 1.0; next(10) = (1+10)/2 = 5.5; next(3) = (1+10+3)/3 = 4.66667; next(5) = (10+3+5)/3 = 6.0.",
            "Window of size 1 always returns the value itself."
        ],
        "time": "O(1) per operation",
        "space": "O(size)",
        "compare": "float",
        "kind": "design",
        "className": "MovingAverage",
        "ctorParams": [("size", "int")],
        "methods": [
            ("next", [("val", "int")], "double"),
        ],
        "py_class": """class MovingAverage:
    def __init__(self, size: int):
        from collections import deque
        self.q = deque()
        self.size = size
        self.total = 0.0

    def next(self, val: int) -> float:
        self.q.append(val)
        self.total += val
        if len(self.q) > self.size:
            self.total -= self.q.popleft()
        return self.total / len(self.q)
""",
        "java_class": """class MovingAverage {
    private Deque<Integer> q = new ArrayDeque<>();
    private int size;
    private double sum = 0.0;

    public MovingAverage(int size) {
        this.size = size;
    }

    public double next(int val) {
        q.addLast(val);
        sum += val;
        if (q.size() > size) {
            sum -= q.pollFirst();
        }
        return sum / q.size();
    }
}
""",
        "visible": [
            {
                "ops": ["MovingAverage", "next", "next", "next", "next"],
                "args": [[3], [1], [10], [3], [5]]
            },
            {
                "ops": ["MovingAverage", "next", "next"],
                "args": [[1], [4], [7]]
            },
            {
                "ops": ["MovingAverage", "next", "next", "next"],
                "args": [[2], [10], [20], [30]]
            }
        ],
        "hidden": [
            {
                "ops": ["MovingAverage"] + ["next"] * 5,
                "args": [[5], [1], [2], [3], [4], [5]]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 6,
                "args": [[2], [-1], [1], [-1], [1], [-1], [1]]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 10,
                "args": [[3], [100], [-100], [50], [-50], [25], [-25], [10], [-10], [0], [50]]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 15,
                "args": [[4]] + [[i * 10] for i in range(15)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 20,
                "args": [[10]] + [[random.Random(141 + i).randint(-100, 100)] for i in range(20)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 50,
                "args": [[5]] + [[random.Random(142 + i).randint(-1000, 1000)] for i in range(50)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 100,
                "args": [[20]] + [[random.Random(143 + i).randint(-500, 500)] for i in range(100)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 200,
                "args": [[50]] + [[random.Random(144 + i).randint(-10000, 10000)] for i in range(200)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 300,
                "args": [[1]] + [[i] for i in range(300)]
            },
            {
                "ops": ["MovingAverage"] + ["next"] * 400,
                "args": [[100]] + [[10] for _ in range(400)]
            }
        ]
    },
    {
        "slug": "15-interleave-first-half-queue-with-second-half",
        "title": "Interleave First Half of Queue with Second Half",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "Given a queue of integers of even length `2n`, interleave the first half of the queue with the second half.\n\n"
            "For example, if the queue contains `[11, 12, 13, 14, 15, 16]`, after interleaving it should contain `[11, 14, 12, 15, 13, 16]`.\n\n"
            "Return the interleaved array."
        ),
        "cons": [
            "2 <= nums.length <= 10^5",
            "nums.length is even.",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Divide the elements into two halves: the first half of size n and second half of size n.",
            "Alternately take one element from the first half and one from the second half."
        ],
        "explanations": [
            "For [11, 12, 13, 14, 15, 16], first half is [11, 12, 13] and second half is [14, 15, 16]. Interleaved: [11, 14, 12, 15, 13, 16].",
            "For [1, 2, 3, 4], first half [1, 2], second half [3, 4], interleaved is [1, 3, 2, 4]."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "interleaveQueue",
        "params": [("nums", "int[]")],
        "ret": "int[]",
        "py": """        n = len(nums) // 2
        res = []
        for i in range(n):
            res.append(nums[i])
            res.append(nums[i + n])
        return res""",
        "java": """        int n = nums.length / 2;
        int[] res = new int[nums.length];
        int idx = 0;
        for (int i = 0; i < n; i++) {
            res[idx++] = nums[i];
            res[idx++] = nums[i + n];
        }
        return res;""",
        "visible": [
            {"nums": [11, 12, 13, 14, 15, 16]},
            {"nums": [1, 2, 3, 4]},
            {"nums": [10, 20]},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5, 6, 7, 8]},
            {"nums": [-5, -4, -3, -2]},
            {"nums": [0, 0, 1, 1]},
            {"nums": [100, 200, 300, 400, 500, 600]},
            {"nums": [7, 8, 9, 10, 11, 12, 13, 14]},
            {"nums": [1, 1, 2, 2, 3, 3]},
            {"nums": [10, -10, 20, -20]},
            {"nums": list(range(20))},
            {"nums": [random.Random(151).randint(-1000, 1000) for _ in range(400)]},
            {"nums": [random.Random(152).randint(-10000, 10000) for _ in range(1000)]},
        ]
    },
    {
        "slug": "16-reverse-first-k-elements-of-queue",
        "title": "Reverse First K Elements of Queue",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Microsoft"],
        "desc": (
            "Given an integer array `nums` representing a queue and an integer `k`, reverse the first `k` elements of the queue, leaving the remaining elements in the same relative order.\n\n"
            "Return the resulting array."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "1 <= k <= nums.length",
            "-10^9 <= nums[i] <= 10^9"
        ],
        "hints": [
            "Push the first k elements onto a stack, then dequeue and append them back.",
            "Then dequeue the remaining n - k elements and enqueue them to the back."
        ],
        "explanations": [
            "For [1, 2, 3, 4, 5] and k = 3, reversing first 3 elements gives [3, 2, 1, 4, 5].",
            "For [10, 20, 30] and k = 1, queue remains [10, 20, 30]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "reverseFirstK",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        return nums[:k][::-1] + nums[k:]""",
        "java": """        int[] res = nums.clone();
        int l = 0, r = k - 1;
        while (l < r) {
            int tmp = res[l];
            res[l] = res[r];
            res[r] = tmp;
            l++;
            r--;
        }
        return res;""",
        "visible": [
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [10, 20, 30], "k": 1},
            {"nums": [1, 2, 3, 4], "k": 4},
        ],
        "hidden": [
            {"nums": [5], "k": 1},
            {"nums": [1, 2], "k": 2},
            {"nums": [4, 3, 2, 1], "k": 2},
            {"nums": [-1, -2, -3, -4, -5], "k": 4},
            {"nums": [10, 20, 30, 40, 50, 60], "k": 5},
            {"nums": [7, 7, 7, 7, 7], "k": 3},
            {"nums": [100, 200, 300, 400], "k": 2},
            {"nums": list(range(20)), "k": 10},
            {"nums": [random.Random(161).randint(-1000, 1000) for _ in range(400)], "k": 150},
            {"nums": [random.Random(162).randint(-5000, 5000) for _ in range(1000)], "k": 300},
        ]
    },
    {
        "slug": "17-generate-binary-numbers-from-1-to-n",
        "title": "Generate Binary Numbers from 1 to N Using Queue",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "Given a positive integer `n`, generate all binary numbers from `1` to `n` represented as strings.\n\n"
            "Use a queue-based breadth-first generation approach."
        ),
        "cons": [
            "1 <= n <= 10^4"
        ],
        "hints": [
            "Enqueue '1'. For each element dequeued, print it and enqueue element + '0' and element + '1'.",
            "Repeat this process n times."
        ],
        "explanations": [
            "For n = 2, output is ['1', '10'].",
            "For n = 5, output is ['1', '10', '11', '100', '101']."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "generateBinaryNumbers",
        "params": [("n", "int")],
        "ret": "String[]",
        "py": """        from collections import deque
        q = deque(["1"])
        res = []
        for _ in range(n):
            cur = q.popleft()
            res.append(cur)
            q.append(cur + "0")
            q.append(cur + "1")
        return res""",
        "java": """        String[] res = new String[n];
        Deque<String> q = new ArrayDeque<>();
        q.addLast("1");
        for (int i = 0; i < n; i++) {
            String cur = q.pollFirst();
            res[i] = cur;
            q.addLast(cur + "0");
            q.addLast(cur + "1");
        }
        return res;""",
        "visible": [
            {"n": 2},
            {"n": 5},
            {"n": 1},
        ],
        "hidden": [
            {"n": 3},
            {"n": 7},
            {"n": 10},
            {"n": 15},
            {"n": 20},
            {"n": 32},
            {"n": 64},
            {"n": 100},
            {"n": 500},
            {"n": 1000},
        ]
    },
    {
        "slug": "18-time-needed-to-buy-tickets",
        "title": "Time Needed to Buy Tickets",
        "difficulty": "Easy",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google"],
        "desc": (
            "There are `n` people in a line queueing to buy tickets, where the `0`-th person is at the front of the line and the `(n - 1)`-th person is at the back of the line.\n\n"
            "You are given a 0-indexed integer array `tickets` of length `n` where the number of tickets that the `i`-th person would like to buy is `tickets[i]`.\n\n"
            "Each person takes exactly 1 second to buy a ticket. A person can only buy 1 ticket at a time and has to go back to the end of the line (which happens instantaneously) in order to buy more tickets. If a person finishes buying tickets, they leave the line.\n\n"
            "Return the time taken for the person at position `k` to finish buying tickets."
        ),
        "cons": [
            "n == tickets.length",
            "1 <= n <= 100",
            "1 <= tickets[i] <= 100",
            "0 <= k < n"
        ],
        "hints": [
            "People before index k can buy at most tickets[k] tickets.",
            "People after index k can buy at most tickets[k] - 1 tickets.",
            "Sum min(tickets[i], tickets[k]) for i <= k and min(tickets[i], tickets[k] - 1) for i > k."
        ],
        "explanations": [
            "For tickets = [2,3,2], k = 2: in round 1, persons 0, 1, 2 buy 1 ticket (3s). in round 2, persons 0, 1, 2 buy 1 ticket (3s). Person 2 has bought 2 tickets and finishes at time 6.",
            "For tickets = [5,1,1,1], k = 0: person 0 buys 1 ticket, then persons 1,2,3 each buy 1 (total 4s). Then person 0 buys remaining 4 tickets (4s). Total 8s."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "timeRequiredToBuy",
        "params": [("tickets", "int[]"), ("k", "int")],
        "ret": "int",
        "py": """        time = 0
        target = tickets[k]
        for i, t in enumerate(tickets):
            if i <= k:
                time += min(t, target)
            else:
                time += min(t, target - 1)
        return time""",
        "java": """        int time = 0;
        int target = tickets[k];
        for (int i = 0; i < tickets.length; i++) {
            if (i <= k) {
                time += Math.min(tickets[i], target);
            } else {
                time += Math.min(tickets[i], target - 1);
            }
        }
        return time;""",
        "visible": [
            {"tickets": [2, 3, 2], "k": 2},
            {"tickets": [5, 1, 1, 1], "k": 0},
            {"tickets": [1], "k": 0},
        ],
        "hidden": [
            {"tickets": [2, 2, 2], "k": 1},
            {"tickets": [1, 2, 3, 4, 5], "k": 3},
            {"tickets": [5, 4, 3, 2, 1], "k": 2},
            {"tickets": [10, 20, 30], "k": 0},
            {"tickets": [10, 20, 30], "k": 2},
            {"tickets": [1, 100], "k": 0},
            {"tickets": [1, 100], "k": 1},
            {"tickets": [84, 49, 5, 24, 70, 77, 87, 8], "k": 3},
            {"tickets": [random.Random(181).randint(1, 100) for _ in range(50)], "k": 25},
            {"tickets": [random.Random(182).randint(1, 100) for _ in range(100)], "k": 50},
        ]
    },
    {
        "slug": "19-find-the-winner-of-the-circular-game",
        "title": "Find the Winner of the Circular Game",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Amazon", "Bloomberg", "Google"],
        "desc": (
            "There are `n` friends that are playing a game. The friends are sitting in a circle and are numbered from `1` to `n` in clockwise order.\n\n"
            "The rules of the game are as follows:\n"
            "1. Start at the 1st friend.\n"
            "2. Count the next `k` friends in the clockwise direction including the friend you started at.\n"
            "3. The last friend you counted leaves the circle.\n"
            "4. If there is still more than one friend in the circle, go back to step 2 starting from the friend immediately clockwise of the friend who just left.\n"
            "5. Otherwise, the last friend in the circle wins the game.\n\n"
            "Given the number of friends, `n`, and an integer `k`, return the winner of the game."
        ),
        "cons": [
            "1 <= k <= n <= 500"
        ],
        "hints": [
            "Simulate using a queue: dequeue and enqueue k - 1 people, then dequeue and discard the k-th person.",
            "Alternatively, use Josephus recurrence: f(n, k) = (f(n - 1, k) + k) % n."
        ],
        "explanations": [
            "For n = 5, k = 2: Friends eliminated in order: 2, 4, 1, 5. Friend 3 wins.",
            "For n = 6, k = 5: Friends eliminated in order: 5, 4, 6, 2, 3. Friend 1 wins."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "findTheWinner",
        "params": [("n", "int"), ("k", "int")],
        "ret": "int",
        "py": """        winner = 0
        for i in range(1, n + 1):
            winner = (winner + k) % i
        return winner + 1""",
        "java": """        int winner = 0;
        for (int i = 1; i <= n; i++) {
            winner = (winner + k) % i;
        }
        return winner + 1;""",
        "visible": [
            {"n": 5, "k": 2},
            {"n": 6, "k": 5},
            {"n": 1, "k": 1},
        ],
        "hidden": [
            {"n": 2, "k": 1},
            {"n": 3, "k": 2},
            {"n": 4, "k": 3},
            {"n": 10, "k": 3},
            {"n": 10, "k": 10},
            {"n": 25, "k": 4},
            {"n": 50, "k": 7},
            {"n": 100, "k": 13},
            {"n": 250, "k": 17},
            {"n": 500, "k": 37},
        ]
    },
    {
        "slug": "20-shortest-path-in-binary-matrix",
        "title": "Shortest Path in Binary Matrix",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Meta", "Amazon", "Google"],
        "desc": (
            "Given an `n x n` binary matrix `grid`, return the length of the shortest clear path in the matrix. If there is no clear path, return `-1`.\n\n"
            "A clear path in a binary matrix is a path from the top-left cell (i.e., `(0, 0)`) to the bottom-right cell (i.e., `(n - 1, n - 1)`) such that:\n"
            "- All visited cells of the path are `0`.\n"
            "- All adjacent cells of the path are 8-directionally connected (i.e., they are adjacent horizontally, vertically, or diagonally).\n\n"
            "The length of a clear path is the number of visited cells of this path."
        ),
        "cons": [
            "n == grid.length == grid[i].length",
            "1 <= n <= 100",
            "grid[i][j] is 0 or 1"
        ],
        "hints": [
            "Use Breadth-First Search (BFS) with a queue.",
            "Queue stores (row, col, distance); mark cells as visited to avoid cycles."
        ],
        "explanations": [
            "For [[0,1],[1,0]], clear path from (0,0) to (1,1) is length 2.",
            "For [[0,0,0],[1,1,0],[1,1,0]], path (0,0)->(0,1)->(0,2)->(1,2)->(2,2) has length 4.",
            "For [[1,0,0],[1,1,0],[1,1,0]], start is 1, so no path exists (-1)."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "shortestPathBinaryMatrix",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        n = len(grid)
        if grid[0][0] != 0 or grid[n - 1][n - 1] != 0:
            return -1
        if n == 1:
            return 1
        from collections import deque
        q = deque([(0, 0, 1)])
        grid[0][0] = 1
        dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]
        while q:
            r, c, d = q.popleft()
            if r == n - 1 and c == n - 1:
                return d
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1
                    q.append((nr, nc, d + 1))
        return -1""",
        "java": """        int n = grid.length;
        if (grid[0][0] != 0 || grid[n - 1][n - 1] != 0) return -1;
        if (n == 1) return 1;
        Deque<int[]> q = new ArrayDeque<>();
        q.addLast(new int[]{0, 0, 1});
        grid[0][0] = 1;
        int[][] dirs = {{-1,-1},{-1,0},{-1,1},{0,-1},{0,1},{1,-1},{1,0},{1,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], d = cur[2];
            if (r == n - 1 && c == n - 1) return d;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                    grid[nr][nc] = 1;
                    q.addLast(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {"grid": [[0, 1], [1, 0]]},
            {"grid": [[0, 0, 0], [1, 1, 0], [1, 1, 0]]},
            {"grid": [[1, 0, 0], [1, 1, 0], [1, 1, 0]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[0, 0], [0, 0]]},
            {"grid": [[0, 1, 0], [1, 0, 0], [1, 1, 0]]},
            {"grid": [[0, 1, 1], [1, 1, 1], [1, 1, 0]]},
            {"grid": [[0, 0, 0, 0], [1, 1, 1, 0], [0, 0, 0, 0], [0, 1, 1, 0]]},
            {"grid": [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]},
            {"grid": [[0, 1, 0, 0], [0, 1, 0, 0], [0, 1, 0, 0], [0, 0, 0, 0]]},
            {"grid": [[0 if random.Random(201 + r * 10 + c).random() < 0.75 else 1 for c in range(15)] for r in range(15)]},
            {"grid": [[0 if random.Random(202 + r * 10 + c).random() < 0.75 else 1 for c in range(30)] for r in range(30)]},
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

    print(f"Generated {len(TASKS)} queues-deques problems in {BASE}")


if __name__ == "__main__":
    main()
