#!/usr/bin/env python3
"""Generate queues-deques problems 21-50 (Batch 2) for AlgoPlay."""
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
        "slug": "21-rotting-oranges",
        "title": "Rotting Oranges",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are given an `m x n` grid where each cell can have one of three values:\n"
            "- `0` representing an empty cell,\n"
            "- `1` representing a fresh orange, or\n"
            "- `2` representing a rotten orange.\n\n"
            "Every minute, any fresh orange that is 4-directionally adjacent to a rotten orange becomes rotten.\n\n"
            "Return the minimum number of minutes that must elapse until no cell has a fresh orange. If this is impossible, return `-1`."
        ),
        "cons": [
            "m == grid.length",
            "n == grid[i].length",
            "1 <= m, n <= 10",
            "grid[i][j] is 0, 1, or 2."
        ],
        "hints": [
            "Use multi-source BFS starting with all initially rotten oranges in the queue.",
            "Each BFS level represents one minute elapsed. Track the remaining count of fresh oranges."
        ],
        "explanations": [
            "For [[2,1,1],[1,1,0],[0,1,1]], it takes 4 minutes for all oranges to rot.",
            "For [[2,1,1],[0,1,1],[1,0,1]], orange at bottom left never rots, return -1.",
            "For [[0,2]], no fresh oranges initially, return 0."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "orangesRotting",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(grid), len(grid[0])
        q = deque()
        fresh = 0
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 2:
                    q.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh += 1
        if fresh == 0:
            return 0
        minutes = 0
        while q:
            r, c, d = q.popleft()
            minutes = max(minutes, d)
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    fresh -= 1
                    q.append((nr, nc, d + 1))
        return minutes if fresh == 0 else -1""",
        "java": """        int m = grid.length, n = grid[0].length;
        Deque<int[]> q = new ArrayDeque<>();
        int fresh = 0;
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 2) {
                    q.addLast(new int[]{r, c, 0});
                } else if (grid[r][c] == 1) {
                    fresh++;
                }
            }
        }
        if (fresh == 0) return 0;
        int minutes = 0;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], d = cur[2];
            minutes = Math.max(minutes, d);
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && grid[nr][nc] == 1) {
                    grid[nr][nc] = 2;
                    fresh--;
                    q.addLast(new int[]{nr, nc, d + 1});
                }
            }
        }
        return fresh == 0 ? minutes : -1;""",
        "visible": [
            {"grid": [[2, 1, 1], [1, 1, 0], [0, 1, 1]]},
            {"grid": [[2, 1, 1], [0, 1, 1], [1, 0, 1]]},
            {"grid": [[0, 2]]},
        ],
        "hidden": [
            {"grid": [[0]]},
            {"grid": [[1]]},
            {"grid": [[2]]},
            {"grid": [[1, 2]]},
            {"grid": [[2, 2], [1, 1], [0, 0], [2, 0]]},
            {"grid": [[2, 1, 1], [1, 1, 1], [0, 1, 2]]},
            {"grid": [[1, 1, 1], [1, 2, 1], [1, 1, 1]]},
            {"grid": [[2, 0, 1], [0, 2, 0], [1, 0, 2]]},
            {"grid": [[random.Random(211 + r * 10 + c).choice([0, 1, 2]) for c in range(8)] for r in range(8)]},
            {"grid": [[random.Random(212 + r * 10 + c).choice([0, 1, 2]) for c in range(10)] for r in range(10)]},
        ]
    },
    {
        "slug": "22-walls-and-gates",
        "title": "Walls and Gates Distance",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "You are given an `m x n` grid `rooms` initialized with these three possible values:\n"
            "- `-1` represents a wall or an obstacle.\n"
            "- `0` represents a gate.\n"
            "- `2147483647` (INF) represents an empty room.\n\n"
            "Fill each empty room with the distance to its nearest gate. If it is impossible to reach a gate, it should remain `2147483647`.\n\n"
            "Return the updated rooms matrix."
        ),
        "cons": [
            "m == rooms.length",
            "n == rooms[i].length",
            "1 <= m, n <= 250",
            "rooms[i][j] is -1, 0, or 2147483647"
        ],
        "hints": [
            "Start a multi-source BFS from all gates (cells with value 0) at the same time.",
            "Distance increases level by level; update each empty room when first reached."
        ],
        "explanations": [
            "For empty rooms near gates, multi-source BFS fills the minimum distance from nearest gate.",
            "Rooms completely blocked by -1 walls remain 2147483647."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "wallsAndGates",
        "params": [("rooms", "int[][]")],
        "ret": "int[][]",
        "py": """        from collections import deque
        INF = 2147483647
        m, n = len(rooms), len(rooms[0])
        q = deque()
        for r in range(m):
            for c in range(n):
                if rooms[r][c] == 0:
                    q.append((r, c))
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and rooms[nr][nc] == INF:
                    rooms[nr][nc] = rooms[r][c] + 1
                    q.append((nr, nc))
        return rooms""",
        "java": """        int INF = 2147483647;
        int m = rooms.length, n = rooms[0].length;
        Deque<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (rooms[r][c] == 0) {
                    q.addLast(new int[]{r, c});
                }
            }
        }
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1];
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && rooms[nr][nc] == INF) {
                    rooms[nr][nc] = rooms[r][c] + 1;
                    q.addLast(new int[]{nr, nc});
                }
            }
        }
        return rooms;""",
        "visible": [
            {"rooms": [[2147483647, -1, 0, 2147483647], [2147483647, 2147483647, 2147483647, -1], [2147483647, -1, 2147483647, -1], [0, -1, 2147483647, 2147483647]]},
            {"rooms": [[-1]]},
            {"rooms": [[0]]},
        ],
        "hidden": [
            {"rooms": [[2147483647]]},
            {"rooms": [[0, -1], [-1, 0]]},
            {"rooms": [[2147483647, 0, 2147483647]]},
            {"rooms": [[0, 2147483647, 2147483647], [2147483647, -1, 2147483647], [2147483647, 2147483647, 0]]},
            {"rooms": [[-1, -1], [-1, -1]]},
            {"rooms": [[0, 0], [0, 0]]},
            {"rooms": [[2147483647, -1], [0, 2147483647]]},
            {"rooms": [[2147483647, 2147483647, 2147483647, 0]]},
            {"rooms": [[0 if (r + c) % 4 == 0 else (-1 if (r + c) % 5 == 0 else 2147483647) for c in range(10)] for r in range(10)]},
            {"rooms": [[0 if (r * c) % 7 == 0 else (-1 if (r + c) % 6 == 0 else 2147483647) for c in range(20)] for r in range(20)]},
        ]
    },
    {
        "slug": "23-card-flipping-reveal",
        "title": "Deck Revealed in Increasing Order",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google"],
        "desc": (
            "You are given an integer array `deck`. There is a deck of cards where every card has a unique integer. The integer on the `i`-th card is `deck[i]`.\n\n"
            "You can order the deck in any order you want. Initially, all the cards start face down in one pile.\n\n"
            "You will do the following steps repeatedly until all cards are revealed:\n"
            "1. Take the top card of the deck, reveal it, and take it out of the deck.\n"
            "2. If there are still cards in the deck, take the next top card of the deck and move it to the bottom of the deck.\n"
            "3. If there are still unrevealed cards, go back to step 1. Otherwise, stop.\n\n"
            "Return an ordering of the deck that would reveal the cards in increasing order."
        ),
        "cons": [
            "1 <= deck.length <= 1000",
            "1 <= deck[i] <= 10^6",
            "All the values of deck are unique."
        ],
        "hints": [
            "Simulate the process in reverse using a deque.",
            "Sort the cards in descending order. For each card: if deque is non-empty, pop back and push front; then push current card front."
        ],
        "explanations": [
            "For [17,13,11,2,3,5,7], sorted ascending: [2,3,5,7,11,13,17]. Desired initial ordering is [2,13,3,11,5,17,7].",
            "For [1,1000], ordering is [1,1000]."
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "kind": "function",
        "method": "deckRevealedIncreasing",
        "params": [("deck", "int[]")],
        "ret": "int[]",
        "py": """        from collections import deque
        deck.sort(reverse=True)
        dq = deque()
        for card in deck:
            if dq:
                dq.appendleft(dq.pop())
            dq.appendleft(card)
        return list(dq)""",
        "java": """        Arrays.sort(deck);
        Deque<Integer> dq = new ArrayDeque<>();
        for (int i = deck.length - 1; i >= 0; i--) {
            if (!dq.isEmpty()) {
                dq.addFirst(dq.pollLast());
            }
            dq.addFirst(deck[i]);
        }
        int[] res = new int[deck.length];
        int idx = 0;
        for (int card : dq) {
            res[idx++] = card;
        }
        return res;""",
        "visible": [
            {"deck": [17, 13, 11, 2, 3, 5, 7]},
            {"deck": [1, 1000]},
            {"deck": [5]},
        ],
        "hidden": [
            {"deck": [1, 2, 3, 4]},
            {"deck": [10, 20, 30, 40, 50]},
            {"deck": [4, 2, 6, 8, 10]},
            {"deck": [100, 50, 75, 25]},
            {"deck": [9, 8, 7, 6, 5, 4, 3, 2, 1]},
            {"deck": [15, 12, 18, 11, 14, 13]},
            {"deck": list(range(1, 21))},
            {"deck": list(range(50, 0, -1))},
            {"deck": random.Random(231).sample(range(1, 10000), 200)},
            {"deck": random.Random(232).sample(range(1, 50000), 500)},
        ]
    },
    {
        "slug": "24-queue-reconstruction-by-height",
        "title": "Queue Reconstruction by Height",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Google", "Amazon"],
        "desc": (
            "You are given an array of people, `people`, which are the attributes of some people in a queue (not necessarily in order).\n"
            "Each `people[i] = [h_i, k_i]` represents the `i`-th person of height `h_i` with exactly `k_i` other people in front who have a height greater than or equal to `h_i`.\n\n"
            "Reconstruct and return the queue that is represented by the input array `people`."
        ),
        "cons": [
            "1 <= people.length <= 2000",
            "0 <= h_i <= 10^6",
            "0 <= k_i < people.length",
            "It is guaranteed that the queue can be reconstructed."
        ],
        "hints": [
            "Sort people primarily by height descending and secondarily by k ascending.",
            "Insert each person into a list at index k. Since already-placed people are taller or equal, earlier insertions don't violate k."
        ],
        "explanations": [
            "For [[7,0],[4,4],[7,1],[5,0],[6,1],[5,2]], reconstructed queue is [[5,0],[7,0],[5,2],[6,1],[4,4],[7,1]].",
            "For [[6,0],[5,0],[4,0],[3,2],[2,2],[1,4]], reconstructed queue is [[4,0],[5,0],[2,2],[3,2],[1,4],[6,0]]."
        ],
        "time": "O(n^2)",
        "space": "O(n)",
        "kind": "function",
        "method": "reconstructQueue",
        "params": [("people", "int[][]")],
        "ret": "int[][]",
        "py": """        people.sort(key=lambda x: (-x[0], x[1]))
        res = []
        for p in people:
            res.insert(p[1], p)
        return res""",
        "java": """        Arrays.sort(people, (a, b) -> {
            if (a[0] != b[0]) return Integer.compare(b[0], a[0]);
            return Integer.compare(a[1], b[1]);
        });
        List<int[]> res = new ArrayList<>();
        for (int[] p : people) {
            res.add(p[1], p);
        }
        return res.toArray(new int[res.size()][]);""",
        "visible": [
            {"people": [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]},
            {"people": [[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]},
            {"people": [[1, 0]]},
        ],
        "hidden": [
            {"people": [[1, 0], [2, 0]]},
            {"people": [[2, 0], [1, 1]]},
            {"people": [[5, 0], [4, 1], [3, 2]]},
            {"people": [[10, 0], [8, 1], [6, 2], [4, 3]]},
            {"people": [[5, 0], [5, 1], [5, 2]]},
            {"people": [[7, 0], [6, 1], [5, 2], [4, 3], [3, 4]]},
            {"people": [[10, 0], [12, 0], [11, 1], [9, 3]]},
            {"people": [[100, 0], [50, 1], [75, 1], [25, 3]]},
            {"people": [[h, sum(1 for prev in [10, 30, 20, 50, 40, 70, 60][:i] if prev >= h)] for i, h in enumerate([10, 30, 20, 50, 40, 70, 60])]},
            {"people": [[h, sum(1 for prev in [random.Random(241).randint(1, 100) for _ in range(30)][:i] if prev >= h)] for i, h in enumerate([random.Random(241).randint(1, 100) for _ in range(30)])]},
            {"people": [[h, sum(1 for prev in [random.Random(242).randint(1, 500) for _ in range(60)][:i] if prev >= h)] for i, h in enumerate([random.Random(242).randint(1, 500) for _ in range(60)])]},
        ]
    },
    {
        "slug": "25-task-scheduler-ii",
        "title": "Task Scheduler II with Unique Task IDs",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are given a 0-indexed array of positive integers `tasks`, representing tasks that need to be completed in order, one per day.\n\n"
            "You are also given a positive integer `space`, which represents the minimum number of days that must pass after the completion of a task before another task of the same type can be performed.\n\n"
            "Return the minimum number of days needed to complete all tasks."
        ),
        "cons": [
            "1 <= tasks.length <= 10^5",
            "1 <= tasks[i] <= 10^9",
            "1 <= space <= tasks.length"
        ],
        "hints": [
            "Keep a hash map tracking the last day each task type was performed.",
            "Each day is max(current_day + 1, last_done_day + space + 1)."
        ],
        "explanations": [
            "For tasks = [1,2,1,2,3,1], space = 3: Day 1 (task 1), Day 2 (task 2), Day 3-4 (idle), Day 5 (task 1), Day 6 (task 2), Day 7 (task 3), Day 8 (idle), Day 9 (task 1). Total 9 days.",
            "For tasks = [5,8,8,5], space = 2: Day 1 (5), Day 2 (8), Day 3-4 (idle), Day 5 (8), Day 6 (5). Total 6 days."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "taskSchedulerII",
        "params": [("tasks", "int[]"), ("space", "int")],
        "ret": "long",
        "py": """        last = {}
        day = 0
        for t in tasks:
            day += 1
            if t in last:
                day = max(day, last[t] + space + 1)
            last[t] = day
        return day""",
        "java": """        Map<Integer, Long> last = new HashMap<>();
        long day = 0;
        for (int t : tasks) {
            day++;
            if (last.containsKey(t)) {
                day = Math.max(day, last.get(t) + space + 1);
            }
            last.put(t, day);
        }
        return day;""",
        "visible": [
            {"tasks": [1, 2, 1, 2, 3, 1], "space": 3},
            {"tasks": [5, 8, 8, 5], "space": 2},
            {"tasks": [1], "space": 10},
        ],
        "hidden": [
            {"tasks": [1, 1, 1], "space": 1},
            {"tasks": [1, 2, 3, 4], "space": 2},
            {"tasks": [1, 1, 1, 1], "space": 3},
            {"tasks": [10, 20, 10, 20, 10], "space": 2},
            {"tasks": [5, 5, 5, 5, 5], "space": 5},
            {"tasks": [1, 2, 1, 3, 1, 4], "space": 2},
            {"tasks": [100, 200, 300, 100], "space": 4},
            {"tasks": [4, 4, 3, 3, 2, 2, 1, 1], "space": 1},
            {"tasks": [random.Random(251).randint(1, 20) for _ in range(400)], "space": 10},
            {"tasks": [random.Random(252).randint(1, 50) for _ in range(1000)], "space": 25},
        ]
    },
    {
        "slug": "26-circular-queue-maximum",
        "title": "Sliding Window Maximum on Circular Array",
        "difficulty": "Hard",
        "subtopic": "Circular Queue",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "Given a circular integer array `nums` of length `n` and an integer `k` (`1 <= k <= n`), find the maximum value in every contiguous window of size `k`.\n\n"
            "Because the array is circular, windows can wrap around from index `n - 1` to index `0`.\n\n"
            "Return an array `max_vals` of length `n` where `max_vals[i]` is the maximum element in the window of length `k` starting at index `i`."
        ),
        "cons": [
            "1 <= n <= 10^5",
            "-10^9 <= nums[i] <= 10^9",
            "1 <= k <= n"
        ],
        "hints": [
            "Concatenate the array with its first k - 1 elements, or use modular indexing up to 2 * n.",
            "Maintain a monotonic decreasing deque storing indices."
        ],
        "explanations": [
            "For nums = [1, -1, 3, 2] and k = 3: windows of size 3 starting at each index are [1,-1,3]->3, [-1,3,2]->3, [3,2,1]->3, [2,1,-1]->2. Result is [3, 3, 3, 2].",
            "For nums = [4] and k = 1, output is [4]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "circularWindowMax",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        n = len(nums)
        extended = nums + nums[:k - 1]
        dq = deque()
        res = []
        for i, x in enumerate(extended):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and extended[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1:
                res.append(extended[dq[0]])
        return res""",
        "java": """        int n = nums.length;
        int[] ext = new int[n + k - 1];
        System.arraycopy(nums, 0, ext, 0, n);
        for (int i = 0; i < k - 1; i++) {
            ext[n + i] = nums[i];
        }
        Deque<Integer> dq = new ArrayDeque<>();
        int[] res = new int[n];
        for (int i = 0; i < ext.length; i++) {
            while (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }
            while (!dq.isEmpty() && ext[dq.peekLast()] <= ext[i]) {
                dq.pollLast();
            }
            dq.addLast(i);
            if (i >= k - 1) {
                res[i - k + 1] = ext[dq.peekFirst()];
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, -1, 3, 2], "k": 3},
            {"nums": [4], "k": 1},
            {"nums": [5, 4, 3, 2, 1], "k": 2},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4], "k": 2},
            {"nums": [10, 10, 10], "k": 2},
            {"nums": [5, -2, 8, -1, 3], "k": 3},
            {"nums": [-5, -10, -3, -1], "k": 2},
            {"nums": [1, 10, 2, 9, 3, 8], "k": 4},
            {"nums": [7, 6, 5, 4, 3, 2, 1], "k": 7},
            {"nums": [100, 200, 150, 300], "k": 2},
            {"nums": [0, 5, 0, 5, 0], "k": 3},
            {"nums": [random.Random(261).randint(-1000, 1000) for _ in range(400)], "k": 30},
            {"nums": [random.Random(262).randint(-5000, 5000) for _ in range(1000)], "k": 100},
        ]
    },
    {
        "slug": "27-dota2-senate-round-simulator",
        "title": "Dota2 Senate Rounds to Victory",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Google", "Amazon"],
        "desc": (
            "In the world of Dota2, there are two parties: the Radiant and the Dire.\n"
            "The Dota2 senate consists of senators coming from two parties, represented by `'R'` and `'D'`.\n\n"
            "Each senator can exercise one right per round:\n"
            "1. Ban one senator's right: ban another senator from exercising rights in this and subsequent rounds.\n"
            "2. Announce victory: if all remaining senators are from the same party, announce victory.\n\n"
            "Assuming every senator plays greedily to ban the closest next senator of the opposite party, return the total number of individual voting actions taken until a party claims victory."
        ),
        "cons": [
            "1 <= senate.length <= 10^4",
            "senate consists of only 'R' and 'D'."
        ],
        "hints": [
            "Use two queues storing the round indices of 'R' and 'D' senators.",
            "Compare the front of each queue: the smaller index bans the larger index and rejoins at index + n."
        ],
        "explanations": [
            "For senate = 'RD', R acts first and bans D, winning in 1 action.",
            "For senate = 'RDD', R bans first D, remaining D bans R. D wins in 2 actions."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "senateActionsCount",
        "params": [("senate", "String")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(senate)
        r_q = deque([i for i, c in enumerate(senate) if c == 'R'])
        d_q = deque([i for i, c in enumerate(senate) if c == 'D'])
        actions = 0
        curr_n = n
        while r_q and d_q:
            r = r_q.popleft()
            d = d_q.popleft()
            actions += 1
            if r < d:
                r_q.append(r + curr_n)
            else:
                d_q.append(d + curr_n)
        return actions""",
        "java": """        int n = senate.length();
        Deque<Integer> rQ = new ArrayDeque<>();
        Deque<Integer> dQ = new ArrayDeque<>();
        for (int i = 0; i < n; i++) {
            if (senate.charAt(i) == 'R') rQ.addLast(i);
            else dQ.addLast(i);
        }
        int actions = 0;
        int currN = n;
        while (!rQ.isEmpty() && !dQ.isEmpty()) {
            int r = rQ.pollFirst();
            int d = dQ.pollFirst();
            actions++;
            if (r < d) {
                rQ.addLast(r + currN);
            } else {
                dQ.addLast(d + currN);
            }
        }
        return actions;""",
        "visible": [
            {"senate": "RD"},
            {"senate": "RDD"},
            {"senate": "R"},
        ],
        "hidden": [
            {"senate": "D"},
            {"senate": "DR"},
            {"senate": "RRDDD"},
            {"senate": "DDRRR"},
            {"senate": "RDRDRD"},
            {"senate": "DRDRDR"},
            {"senate": "RRR"},
            {"senate": "DDD"},
            {"senate": "".join(random.Random(271).choice("RD") for _ in range(300))},
            {"senate": "".join(random.Random(272).choice("RD") for _ in range(800))},
        ]
    },
    {
        "slug": "28-minimum-knight-moves-bfs",
        "title": "Minimum Knight Moves BFS",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "In an infinite chess board, you have a knight at square `[0, 0]`.\n\n"
            "A knight has 8 possible moves it can make. Each move is two squares in a cardinal direction, then one square in an orthogonal direction.\n\n"
            "Return the minimum number of steps needed to move the knight to the square `[x, y]`. It is guaranteed the answer exists."
        ),
        "cons": [
            "-300 <= x, y <= 300",
            "0 <= |x| + |y| <= 300"
        ],
        "hints": [
            "Exploit 4-quadrant symmetry: knight moves to (x, y) take the same steps as to (|x|, |y|).",
            "Use a BFS queue level by level, bounding the search to [0, |x| + 2] x [0, |y| + 2]."
        ],
        "explanations": [
            "For [2, 1], knight reaches it in 1 move.",
            "For [5, 5], minimum steps is 4: [0,0]->[2,1]->[4,2]->[3,4]->[5,5]."
        ],
        "time": "O(|x| * |y|)",
        "space": "O(|x| * |y|)",
        "kind": "function",
        "method": "minKnightMoves",
        "params": [("x", "int"), ("y", "int")],
        "ret": "int",
        "py": """        x, y = abs(x), abs(y)
        from collections import deque
        q = deque([(0, 0, 0)])
        seen = {(0, 0)}
        dirs = [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]
        while q:
            r, c, steps = q.popleft()
            if r == x and c == y:
                return steps
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if (nr, nc) not in seen and -2 <= nr <= x + 2 and -2 <= nc <= y + 2:
                    seen.add((nr, nc))
                    q.append((nr, nc, steps + 1))
        return -1""",
        "java": """        int tx = Math.abs(x), ty = Math.abs(y);
        Deque<int[]> q = new ArrayDeque<>();
        q.addLast(new int[]{0, 0, 0});
        boolean[][] visited = new boolean[tx + 7][ty + 7];
        visited[2][2] = true;
        int[][] dirs = {{-2,-1},{-2,1},{-1,-2},{-1,2},{1,-2},{1,2},{2,-1},{2,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1], steps = cur[2];
            if (r == tx && c == ty) return steps;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= -2 && nr <= tx + 2 && nc >= -2 && nc <= ty + 2) {
                    if (!visited[nr + 2][nc + 2]) {
                        visited[nr + 2][nc + 2] = true;
                        q.addLast(new int[]{nr, nc, steps + 1});
                    }
                }
            }
        }
        return -1;""",
        "visible": [
            {"x": 2, "y": 1},
            {"x": 5, "y": 5},
            {"x": 0, "y": 0},
        ],
        "hidden": [
            {"x": 1, "y": 1},
            {"x": 0, "y": 1},
            {"x": -2, "y": 1},
            {"x": 3, "y": 3},
            {"x": 4, "y": 4},
            {"x": 10, "y": 10},
            {"x": -15, "y": 20},
            {"x": 30, "y": 40},
            {"x": 50, "y": 50},
            {"x": 100, "y": 100},
        ]
    },
    {
        "slug": "29-as-far-from-land-as-possible",
        "title": "As Far from Land as Possible",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google", "Bloomberg"],
        "desc": (
            "Given an `n x n` `grid` containing only values `0` (water) and `1` (land), find a water cell such that its distance to the nearest land cell is maximized, and return the distance.\n\n"
            "If no land or water exists in the grid, return `-1`.\n\n"
            "The distance used here is Manhattan distance: `|x0 - x1| + |y0 - y1|`."
        ),
        "cons": [
            "n == grid.length == grid[i].length",
            "1 <= n <= 100",
            "grid[i][j] is 0 or 1"
        ],
        "hints": [
            "Multi-source BFS: enqueue all land cells initially.",
            "Expand outward level by level. The last visited water cell has the maximum distance."
        ],
        "explanations": [
            "For [[1,0,1],[0,0,0],[1,0,1]], cell (1, 1) is at distance 2 from all land cells.",
            "For [[1,0,0],[0,0,0],[0,0,0]], cell (2, 2) is at distance 4 from (0, 0)."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "maxDistance",
        "params": [("grid", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(grid)
        q = deque()
        for r in range(n):
            for c in range(n):
                if grid[r][c] == 1:
                    q.append((r, c))
        if len(q) == 0 or len(q) == n * n:
            return -1
        dist = -1
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            dist += 1
            for _ in range(len(q)):
                r, c = q.popleft()
                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        q.append((nr, nc))
        return dist""",
        "java": """        int n = grid.length;
        Deque<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < n; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == 1) {
                    q.addLast(new int[]{r, c});
                }
            }
        }
        if (q.isEmpty() || q.size() == n * n) return -1;
        int dist = -1;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            dist++;
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                int[] cur = q.pollFirst();
                int r = cur[0], c = cur[1];
                for (int[] dir : dirs) {
                    int nr = r + dir[0], nc = c + dir[1];
                    if (nr >= 0 && nr < n && nc >= 0 && nc < n && grid[nr][nc] == 0) {
                        grid[nr][nc] = 1;
                        q.addLast(new int[]{nr, nc});
                    }
                }
            }
        }
        return dist;""",
        "visible": [
            {"grid": [[1, 0, 1], [0, 0, 0], [1, 0, 1]]},
            {"grid": [[1, 0, 0], [0, 0, 0], [0, 0, 0]]},
            {"grid": [[0, 0], [0, 0]]},
        ],
        "hidden": [
            {"grid": [[1, 1], [1, 1]]},
            {"grid": [[1, 0], [0, 0]]},
            {"grid": [[0, 0, 0], [0, 1, 0], [0, 0, 0]]},
            {"grid": [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]},
            {"grid": [[0, 0, 1], [0, 0, 0], [1, 0, 0]]},
            {"grid": [[1, 0, 1, 0, 1], [0, 0, 0, 0, 0], [1, 0, 1, 0, 1]]},
            {"grid": [[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0]]},
            {"grid": [[1 if (r + c) % 5 == 0 else 0 for c in range(10)] for r in range(10)]},
            {"grid": [[1 if (r * c) % 8 == 0 else 0 for c in range(15)] for r in range(15)]},
            {"grid": [[1 if (r + c) == 0 or (r + c) == 38 else 0 for c in range(20)] for r in range(20)]},
        ]
    },
    {
        "slug": "30-matrix-01-distance-to-nearest-zero",
        "title": "01 Matrix Distance to Nearest Zero",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "Given an `m x n` binary matrix `mat`, return the distance of the nearest `0` for each cell.\n\n"
            "The distance between two adjacent cells is `1`."
        ),
        "cons": [
            "m == mat.length",
            "n == mat[i].length",
            "1 <= m, n <= 10^4",
            "1 <= m * n <= 10^4",
            "mat[i][j] is either 0 or 1.",
            "There is at least one 0 in mat."
        ],
        "hints": [
            "Use multi-source BFS starting simultaneously from all cells that contain 0.",
            "Set distance of 0-cells to 0 and non-zero cells to infinity initially."
        ],
        "explanations": [
            "For [[0,0,0],[0,1,0],[0,0,0]], the center 1 is adjacent to 0s, distance is 1. All 0s have distance 0.",
            "For [[0,0,0],[0,1,0],[1,1,1]], distance to nearest zero for (2,1) is 2."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "updateMatrix",
        "params": [("mat", "int[][]")],
        "ret": "int[][]",
        "py": """        from collections import deque
        m, n = len(mat), len(mat[0])
        dist = [[-1] * n for _ in range(m)]
        q = deque()
        for r in range(m):
            for c in range(n):
                if mat[r][c] == 0:
                    dist[r][c] = 0
                    q.append((r, c))
        dirs = [(-1,0),(1,0),(0,-1),(0,1)]
        while q:
            r, c = q.popleft()
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and dist[nr][nc] == -1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
        return dist""",
        "java": """        int m = mat.length, n = mat[0].length;
        int[][] dist = new int[m][n];
        for (int[] row : dist) Arrays.fill(row, -1);
        Deque<int[]> q = new ArrayDeque<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (mat[r][c] == 0) {
                    dist[r][c] = 0;
                    q.addLast(new int[]{r, c});
                }
            }
        }
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            int[] cur = q.pollFirst();
            int r = cur[0], c = cur[1];
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && dist[nr][nc] == -1) {
                    dist[nr][nc] = dist[r][c] + 1;
                    q.addLast(new int[]{nr, nc});
                }
            }
        }
        return dist;""",
        "visible": [
            {"mat": [[0, 0, 0], [0, 1, 0], [0, 0, 0]]},
            {"mat": [[0, 0, 0], [0, 1, 0], [1, 1, 1]]},
            {"mat": [[0]]},
        ],
        "hidden": [
            {"mat": [[1, 0]]},
            {"mat": [[0, 1], [1, 1]]},
            {"mat": [[1, 1, 1], [1, 0, 1], [1, 1, 1]]},
            {"mat": [[0, 1, 1], [1, 1, 1], [1, 1, 1]]},
            {"mat": [[0, 0], [0, 0]]},
            {"mat": [[1, 1, 1, 0], [1, 1, 0, 1], [1, 0, 1, 1], [0, 1, 1, 1]]},
            {"mat": [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]]},
            {"mat": [[1, 1, 1], [1, 1, 1], [1, 1, 0]]},
            {"mat": [[0 if (r + c) % 4 == 0 else 1 for c in range(12)] for r in range(12)]},
            {"mat": [[0 if (r * c) % 9 == 0 else 1 for c in range(25)] for r in range(25)]},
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

    print(f"Generated {len(TASKS)} queues-deques problems (21-30) in {BASE}")


if __name__ == "__main__":
    main()
