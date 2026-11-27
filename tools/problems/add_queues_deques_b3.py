#!/usr/bin/env python3
"""Generate queues-deques problems 31-50 (Batch 3) for AlgoPlay."""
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
        "slug": "31-first-negative-in-every-window",
        "title": "First Negative Integer in Every Window of Size K",
        "difficulty": "Easy",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Microsoft", "Google"],
        "desc": (
            "Given an array of integers `nums` and a positive integer `k`, find the first negative integer in every window (contiguous subarray) of size `k`.\n\n"
            "If a window does not contain any negative integer, then the result for that window is `0`.\n\n"
            "Return an array of integers containing the answer for each window from left to right."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^5 <= nums[i] <= 10^5",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Maintain a queue of indices of negative numbers currently inside the window.",
            "As the window slides, remove indices that fall outside the window and check the front of the queue."
        ],
        "explanations": [
            "For nums = [-8, 2, 3, -6, 10] and k = 2, windows of size 2 give [-8, 0, -6, -6].",
            "For nums = [12, -1, -7, 8, -15, 30, 16, 28] and k = 3, windows give [-1, -1, -7, -15, -15, 0]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "firstNegativeInWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        q = deque()
        res = []
        for i, x in enumerate(nums):
            if x < 0:
                q.append(i)
            if i >= k - 1:
                while q and q[0] <= i - k:
                    q.popleft()
                res.append(nums[q[0]] if q else 0)
        return res""",
        "java": """        ArrayDeque<Integer> q = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            if (nums[i] < 0) q.offer(i);
            if (i >= k - 1) {
                while (!q.isEmpty() && q.peek() <= i - k) q.poll();
                res[i - k + 1] = q.isEmpty() ? 0 : nums[q.peek()];
            }
        }
        return res;""",
        "visible": [
            {"nums": [-8, 2, 3, -6, 10], "k": 2},
            {"nums": [12, -1, -7, 8, -15, 30, 16, 28], "k": 3},
        ],
        "hidden": [
            {"nums": [1, 2, 3, 4, 5], "k": 2},
            {"nums": [-1, -2, -3, -4], "k": 1},
            {"nums": [5, -2, 4, -1, 3], "k": 5},
            {"nums": [-5], "k": 1},
            {"nums": [0, 0, 0, 0], "k": 2},
            {"nums": [-10, 0, 10, -5, 0], "k": 3},
            {"nums": [1, -1, 2, -2, 3, -3], "k": 4},
            {"nums": [i if i % 2 == 0 else -i for i in range(1, 40)], "k": 5},
            {"nums": [-i for i in range(1, 30)], "k": 7},
            {"nums": [i for i in range(1, 30)], "k": 4},
        ],
    },
    {
        "slug": "32-gas-station-circular-tour",
        "title": "Gas Station Circular Tour",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Google", "Amazon", "Meta", "Bloomberg"],
        "desc": (
            "There are `n` gas stations along a circular route, where the amount of gas at the `i`-th station is `gas[i]`.\n\n"
            "You have a car with an unlimited gas tank and it costs `cost[i]` of gas to travel from the `i`-th station to its next `(i + 1)`-th station. You begin the journey with an empty tank at one of the gas stations.\n\n"
            "Given two integer arrays `gas` and `cost`, return the starting gas station's index if you can travel around the circuit once in the clockwise direction, otherwise return `-1`. If there exists a solution, it is guaranteed to be unique."
        ),
        "cons": [
            "n == gas.length == cost.length",
            "1 <= n <= 10^5",
            "0 <= gas[i], cost[i] <= 10^4"
        ],
        "hints": [
            "If the total amount of gas is less than the total cost, completing the circuit is impossible.",
            "If starting from station A you cannot reach station B, then no station between A and B can reach B either."
        ],
        "explanations": [
            "For gas = [1,2,3,4,5] and cost = [3,4,5,1,2], starting at station 3 allows you to return to station 3 with 3 units of gas left.",
            "For gas = [2,3,4] and cost = [3,4,3], total gas is 9 and total cost is 10, so return -1."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "canCompleteCircuit",
        "params": [("gas", "int[]"), ("cost", "int[]")],
        "ret": "int",
        "py": """        if sum(gas) < sum(cost):
            return -1
        total = 0
        start = 0
        for i in range(len(gas)):
            total += gas[i] - cost[i]
            if total < 0:
                total = 0
                start = i + 1
        return start""",
        "java": """        int totalGas = 0, totalCost = 0;
        for (int i = 0; i < gas.length; i++) {
            totalGas += gas[i];
            totalCost += cost[i];
        }
        if (totalGas < totalCost) return -1;
        int cur = 0, start = 0;
        for (int i = 0; i < gas.length; i++) {
            cur += gas[i] - cost[i];
            if (cur < 0) {
                cur = 0;
                start = i + 1;
            }
        }
        return start;""",
        "visible": [
            {"gas": [1, 2, 3, 4, 5], "cost": [3, 4, 5, 1, 2]},
            {"gas": [2, 3, 4], "cost": [3, 4, 3]},
        ],
        "hidden": [
            {"gas": [5], "cost": [4]},
            {"gas": [2], "cost": [3]},
            {"gas": [5, 1, 2, 3, 4], "cost": [4, 4, 1, 5, 1]},
            {"gas": [3, 1, 1], "cost": [1, 2, 2]},
            {"gas": [1, 1, 3], "cost": [2, 2, 1]},
            {"gas": [4, 5, 2, 6, 5, 3], "cost": [3, 2, 7, 3, 2, 9]},
            {"gas": [1, 2, 3, 4, 5, 5, 70], "cost": [2, 3, 4, 3, 9, 62, 3]},
            {"gas": [2, 0, 1, 2, 3, 4, 0], "cost": [0, 1, 0, 0, 0, 0, 11]},
            {"gas": [10, 20, 30, 40], "cost": [30, 20, 10, 40]},
            {"gas": [0, 0, 0, 2], "cost": [0, 0, 1, 0]},
        ],
    },
    {
        "slug": "33-sliding-window-distinct-count",
        "title": "Count Distinct Elements in Every Window of Size K",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "Given an integer array `nums` and an integer `k`, return an array containing the count of distinct elements in every sliding window of size `k` moving from left to right."
        ),
        "cons": [
            "1 <= k <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4"
        ],
        "hints": [
            "Use a hash map to keep track of frequency of elements in the current window of size k.",
            "When sliding the window, remove the element that slides out (decrement frequency and delete if 0) and add the incoming element."
        ],
        "explanations": [
            "For nums = [1, 2, 1, 3, 4, 2, 3] and k = 4, windows are [1,2,1,3] (3 distinct), [2,1,3,4] (4 distinct), [1,3,4,2] (4 distinct), [3,4,2,3] (3 distinct). Result is [3, 4, 4, 3].",
            "For nums = [1, 2, 3, 4] and k = 3, windows give [3, 3]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "countDistinctInWindows",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import defaultdict
        counts = defaultdict(int)
        res = []
        for i in range(len(nums)):
            counts[nums[i]] += 1
            if i >= k:
                old = nums[i - k]
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]
            if i >= k - 1:
                res.append(len(counts))
        return res""",
        "java": """        Map<Integer, Integer> map = new HashMap<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            map.put(nums[i], map.getOrDefault(nums[i], 0) + 1);
            if (i >= k) {
                int old = nums[i - k];
                int c = map.get(old);
                if (c == 1) map.remove(old);
                else map.put(old, c - 1);
            }
            if (i >= k - 1) {
                res[i - k + 1] = map.size();
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 2, 1, 3, 4, 2, 3], "k": 4},
            {"nums": [1, 2, 3, 4], "k": 3},
        ],
        "hidden": [
            {"nums": [4, 1, 1], "k": 2},
            {"nums": [1, 1, 1, 1, 1], "k": 3},
            {"nums": [10, 20, 30, 40, 50], "k": 1},
            {"nums": [7], "k": 1},
            {"nums": [1, 2, 3, 4, 5, 6], "k": 6},
            {"nums": [1, 2, 2, 1, 3, 1, 1, 3], "k": 4},
            {"nums": [-5, -5, -2, -2, -1, 0, 0, 1], "k": 3},
            {"nums": [i % 5 for i in range(30)], "k": 6},
            {"nums": [i % 3 for i in range(30)], "k": 5},
            {"nums": [i * 2 for i in range(25)], "k": 10},
        ],
    },
    {
        "slug": "34-sliding-puzzle-bfs",
        "title": "Sliding Puzzle Minimum Moves",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Uber"],
        "desc": (
            "On a `2 x 3` board, there are five tiles represented by the integers `1` through `5`, and an empty square represented by `0`.\n\n"
            "A move consists of choosing `0` and an adjacent number horizontally or vertically and swapping their positions.\n\n"
            "The state of the board is solved if and only if the board is `[[1,2,3],[4,5,0]]`.\n\n"
            "Given the initial board `board`, return the least number of moves required so that the state of the board is solved. If it is impossible for the state of the board to be solved, return `-1`."
        ),
        "cons": [
            "board.length == 2",
            "board[0].length == 3",
            "0 <= board[i][j] <= 5",
            "Each value from 0 to 5 occurs exactly once in board."
        ],
        "hints": [
            "Represent each 2x3 board as a 6-character string like '123450'.",
            "Use Breadth-First Search (BFS) with a queue to find the shortest path from the starting state to '123450'."
        ],
        "explanations": [
            "For [[1,2,3],[4,0,5]], swap 0 and 5: 1 move.",
            "For [[1,2,3],[5,4,0]], no sequence of moves can lead to the solved state, return -1.",
            "For [[4,1,2],[5,0,3]], minimum moves is 5."
        ],
        "time": "O(V + E) where V <= 6! = 720",
        "space": "O(V)",
        "kind": "function",
        "method": "slidingPuzzle",
        "params": [("board", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        target = "123450"
        start = "".join(str(board[r][c]) for r in range(2) for c in range(3))
        if start == target:
            return 0
        neighbors = {
            0: (1, 3), 1: (0, 2, 4), 2: (1, 5),
            3: (0, 4), 4: (1, 3, 5), 5: (2, 4)
        }
        q = deque([(start, start.index('0'), 0)])
        seen = {start}
        while q:
            state, zero_idx, steps = q.popleft()
            if state == target:
                return steps
            s_list = list(state)
            for next_idx in neighbors[zero_idx]:
                s_list[zero_idx], s_list[next_idx] = s_list[next_idx], s_list[zero_idx]
                nxt = "".join(s_list)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, next_idx, steps + 1))
                s_list[zero_idx], s_list[next_idx] = s_list[next_idx], s_list[zero_idx]
        return -1""",
        "java": """        String target = "123450";
        StringBuilder sb = new StringBuilder();
        for (int[] row : board) {
            for (int v : row) sb.append(v);
        }
        String start = sb.toString();
        if (start.equals(target)) return 0;
        int[][] neighbors = {
            {1, 3}, {0, 2, 4}, {1, 5},
            {0, 4}, {1, 3, 5}, {2, 4}
        };
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer(start);
        seen.add(start);
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int i = 0; i < sz; i++) {
                String cur = q.poll();
                if (cur.equals(target)) return steps;
                int zeroIdx = cur.indexOf('0');
                for (int nxtIdx : neighbors[zeroIdx]) {
                    char[] arr = cur.toCharArray();
                    char tmp = arr[zeroIdx];
                    arr[zeroIdx] = arr[nxtIdx];
                    arr[nxtIdx] = tmp;
                    String nxt = new String(arr);
                    if (seen.add(nxt)) {
                        q.offer(nxt);
                    }
                }
            }
            steps++;
        }
        return -1;""",
        "visible": [
            {"board": [[1, 2, 3], [4, 0, 5]]},
            {"board": [[1, 2, 3], [5, 4, 0]]},
            {"board": [[4, 1, 2], [5, 0, 3]]},
        ],
        "hidden": [
            {"board": [[1, 2, 3], [4, 5, 0]]},
            {"board": [[3, 2, 4], [1, 5, 0]]},
            {"board": [[0, 1, 2], [4, 5, 3]]},
            {"board": [[2, 1, 3], [4, 5, 0]]},
            {"board": [[5, 4, 3], [2, 1, 0]]},
            {"board": [[1, 3, 5], [4, 2, 0]]},
            {"board": [[1, 2, 0], [4, 5, 3]]},
            {"board": [[3, 1, 2], [0, 4, 5]]},
            {"board": [[0, 5, 4], [3, 2, 1]]},
            {"board": [[2, 4, 3], [1, 0, 5]]},
        ],
    },
    {
        "slug": "35-word-ladder-shortest-transformation",
        "title": "Word Ladder Shortest Transformation Sequence Length",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Meta", "LinkedIn", "Google"],
        "desc": (
            "A transformation sequence from word `beginWord` to word `endWord` using a dictionary `wordList` is a sequence of words `beginWord -> s1 -> s2 -> ... -> sk` such that:\n\n"
            "- Every adjacent pair of words differs by exactly one letter.\n"
            "- Every `si` for `1 <= i <= k` is in `wordList`. Note that `beginWord` does not need to be in `wordList`.\n"
            "- `sk == endWord`.\n\n"
            "Given two words, `beginWord` and `endWord`, and a dictionary `wordList`, return the number of words in the shortest transformation sequence from `beginWord` to `endWord`, or `0` if no such sequence exists."
        ),
        "cons": [
            "1 <= beginWord.length <= 10",
            "endWord.length == beginWord.length",
            "1 <= wordList.length <= 500",
            "wordList[i].length == beginWord.length",
            "beginWord, endWord, and wordList[i] consist of lowercase English letters.",
            "beginWord != endWord",
            "All strings in wordList are unique."
        ],
        "hints": [
            "Treat each word as a node in an undirected graph, with edges between words differing by 1 character.",
            "Use BFS starting from beginWord. The first time endWord is popped gives the shortest path."
        ],
        "explanations": [
            "beginWord = 'hit', endWord = 'cog', wordList = ['hot','dot','dog','lot','log','cog'] -> 'hit' -> 'hot' -> 'dot' -> 'dog' -> 'cog' (5 words).",
            "endWord 'cog' is not in wordList -> 0."
        ],
        "time": "O(N * M * 26) where N is len(wordList) and M is len(word)",
        "space": "O(N * M)",
        "kind": "function",
        "method": "ladderLength",
        "params": [("beginWord", "String"), ("endWord", "String"), ("wordList", "List<String>")],
        "ret": "int",
        "py": """        from collections import deque
        words = set(wordList)
        if endWord not in words:
            return 0
        q = deque([(beginWord, 1)])
        seen = {beginWord}
        while q:
            word, length = q.popleft()
            if word == endWord:
                return length
            for i in range(len(word)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    if c != word[i]:
                        nxt = word[:i] + c + word[i+1:]
                        if nxt in words and nxt not in seen:
                            seen.add(nxt)
                            q.append((nxt, length + 1))
        return 0""",
        "java": """        Set<String> words = new HashSet<>(wordList);
        if (!words.contains(endWord)) return 0;
        Queue<String> q = new ArrayDeque<>();
        q.offer(beginWord);
        Set<String> seen = new HashSet<>();
        seen.add(beginWord);
        int len = 1;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(endWord)) return len;
                char[] arr = cur.toCharArray();
                for (int i = 0; i < arr.length; i++) {
                    char orig = arr[i];
                    for (char c = 'a'; c <= 'z'; c++) {
                        if (c == orig) continue;
                        arr[i] = c;
                        String nxt = new String(arr);
                        if (words.contains(nxt) && seen.add(nxt)) {
                            q.offer(nxt);
                        }
                    }
                    arr[i] = orig;
                }
            }
            len++;
        }
        return 0;""",
        "visible": [
            {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog", "lot", "log", "cog"]},
            {"beginWord": "hit", "endWord": "cog", "wordList": ["hot", "dot", "dog", "lot", "log"]},
        ],
        "hidden": [
            {"beginWord": "a", "endWord": "c", "wordList": ["a", "b", "c"]},
            {"beginWord": "hot", "endWord": "dog", "wordList": ["hot", "dog"]},
            {"beginWord": "hot", "endWord": "dog", "wordList": ["hot", "cog", "dog", "tot", "hog", "hop", "pot"]},
            {"beginWord": "lead", "endWord": "gold", "wordList": ["load", "goad", "gold", "lead"]},
            {"beginWord": "cat", "endWord": "sag", "wordList": ["bat", "bag", "sag", "dag", "dot"]},
            {"beginWord": "game", "endWord": "thee", "wordList": ["fame", "fate", "hate", "have", "shve", "thee"]},
            {"beginWord": "ab", "endWord": "cd", "wordList": ["cb", "cd"]},
            {"beginWord": "red", "endWord": "tax", "wordList": ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]},
            {"beginWord": "lost", "endWord": "cost", "wordList": ["most", "cost"]},
            {"beginWord": "talk", "endWord": "tail", "wordList": ["tall", "tail"]},
        ],
    },
    {
        "slug": "36-open-the-lock-turns",
        "title": "Open the Lock Minimum Turns",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Meta", "Amazon"],
        "desc": (
            "You have a lock in front of you with 4 circular wheels. Each wheel has 10 slots: `'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'`.\n\n"
            "The wheels can rotate freely and wrap around: for example we can turn `'9'` to be `'0'`, or `'0'` to be `'9'`. Each move consists of turning one wheel one slot.\n\n"
            "The lock initially starts at `'0000'`, a string representing the state of the 4 wheels.\n\n"
            "You are given a list of `deadends` dead ends, meaning if the lock displays any of these codes, the wheels of the lock will stop turning and you cannot unlock it.\n\n"
            "Given a `target` representing the code that will unlock the lock, return the minimum total number of turns required to open the lock, or `-1` if it is impossible."
        ),
        "cons": [
            "1 <= deadends.length <= 500",
            "deadends[i].length == 4",
            "target.length == 4",
            "target will not be in the list deadends.",
            "target and deadends[i] consist only of digits."
        ],
        "hints": [
            "Use BFS starting from '0000'. In each turn, each of the 4 wheels can be rotated +1 or -1 (8 possible next states).",
            "If '0000' is a deadend, return -1 immediately."
        ],
        "explanations": [
            "Starting at '0000', with deadends = ['0201','0101','0102','1212','2002'] and target = '0202', a sequence of valid moves takes 6 turns.",
            "If target = '8888' and deadends = ['8887','8889','8878','8898','8788','8988','7888','9888'], target is blocked, return -1."
        ],
        "time": "O(10^4 * 8) = O(1)",
        "space": "O(10^4)",
        "kind": "function",
        "method": "openLock",
        "params": [("deadends", "String[]"), ("target", "String")],
        "ret": "int",
        "py": """        from collections import deque
        dead = set(deadends)
        if "0000" in dead:
            return -1
        if target == "0000":
            return 0
        q = deque([("0000", 0)])
        seen = {"0000"}
        while q:
            s, d = q.popleft()
            if s == target:
                return d
            for i in range(4):
                digit = int(s[i])
                for delta in (-1, 1):
                    nxt_d = (digit + delta) % 10
                    nxt_s = s[:i] + str(nxt_d) + s[i+1:]
                    if nxt_s not in dead and nxt_s not in seen:
                        seen.add(nxt_s)
                        q.append((nxt_s, d + 1))
        return -1""",
        "java": """        Set<String> dead = new HashSet<>(Arrays.asList(deadends));
        if (dead.contains("0000")) return -1;
        if ("0000".equals(target)) return 0;
        Queue<String> q = new ArrayDeque<>();
        Set<String> seen = new HashSet<>();
        q.offer("0000");
        seen.add("0000");
        int turns = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                String cur = q.poll();
                if (cur.equals(target)) return turns;
                for (int i = 0; i < 4; i++) {
                    char c = cur.charAt(i);
                    char up = (c == '9') ? '0' : (char)(c + 1);
                    char down = (c == '0') ? '9' : (char)(c - 1);
                    String s1 = cur.substring(0, i) + up + cur.substring(i + 1);
                    String s2 = cur.substring(0, i) + down + cur.substring(i + 1);
                    if (!dead.contains(s1) && seen.add(s1)) q.offer(s1);
                    if (!dead.contains(s2) && seen.add(s2)) q.offer(s2);
                }
            }
            turns++;
        }
        return -1;""",
        "visible": [
            {"deadends": ["0201", "0101", "0102", "1212", "2002"], "target": "0202"},
            {"deadends": ["8888"], "target": "0009"},
        ],
        "hidden": [
            {"deadends": ["8887", "8889", "8878", "8898", "8788", "8988", "7888", "9888"], "target": "8888"},
            {"deadends": ["0000"], "target": "8888"},
            {"deadends": ["0002", "0020", "0200", "2000"], "target": "0001"},
            {"deadends": ["1111"], "target": "2222"},
            {"deadends": ["1000", "9000", "0100", "0900", "0010", "0090", "0001", "0009"], "target": "0002"},
            {"deadends": ["5555"], "target": "9999"},
            {"deadends": ["0001", "0010"], "target": "0000"},
            {"deadends": ["1234", "5678"], "target": "1000"},
            {"deadends": ["0123"], "target": "0124"},
            {"deadends": ["9999"], "target": "0001"},
        ],
    },
    {
        "slug": "37-jump-game-iv",
        "title": "Jump Game IV Minimum Steps to Last Index",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Bloomberg"],
        "desc": (
            "Given an array of integers `arr`, you are initially positioned at the first index of the array.\n\n"
            "In one step you can jump from index `i` to index:\n"
            "- `i + 1` where `i + 1 < arr.length`.\n"
            "- `i - 1` where `i - 1 >= 0`.\n"
            "- `j` where `arr[i] == arr[j]` and `i != j`.\n\n"
            "Return the minimum number of steps to reach the last index of the array."
        ),
        "cons": [
            "1 <= arr.length <= 5 * 10^4",
            "-10^8 <= arr[i] <= 10^8"
        ],
        "hints": [
            "Group indices with identical values together in a hash map.",
            "Use BFS. After exploring all identical value indices from a given value, clear that group in the map to prevent revisiting and ensure O(N) time."
        ],
        "explanations": [
            "For arr = [100,-23,-23,404,100,23,23,23,3,404], jump 0 -> 4 -> 3 -> 9: 3 jumps.",
            "For arr = [7], already at the last index, return 0.",
            "For arr = [7,6,9,6,9,6,9,7], jump 0 -> 7: 1 jump."
        ],
        "time": "O(n)",
        "space": "O(n)",
        "kind": "function",
        "method": "minJumps",
        "params": [("arr", "int[]")],
        "ret": "int",
        "py": """        from collections import deque, defaultdict
        n = len(arr)
        if n <= 1:
            return 0
        graph = defaultdict(list)
        for i, v in enumerate(arr):
            graph[v].append(i)
        q = deque([(0, 0)])
        seen = {0}
        while q:
            idx, steps = q.popleft()
            if idx == n - 1:
                return steps
            v = arr[idx]
            for nxt in graph[v]:
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, steps + 1))
            graph[v].clear()
            for nxt in (idx - 1, idx + 1):
                if 0 <= nxt < n and nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, steps + 1))
        return -1""",
        "java": """        int n = arr.length;
        if (n <= 1) return 0;
        Map<Integer, List<Integer>> graph = new HashMap<>();
        for (int i = 0; i < n; i++) {
            graph.computeIfAbsent(arr[i], k -> new ArrayList<>()).add(i);
        }
        Queue<Integer> q = new ArrayDeque<>();
        boolean[] seen = new boolean[n];
        q.offer(0);
        seen[0] = true;
        int steps = 0;
        while (!q.isEmpty()) {
            int sz = q.size();
            for (int k = 0; k < sz; k++) {
                int idx = q.poll();
                if (idx == n - 1) return steps;
                List<Integer> same = graph.get(arr[idx]);
                if (same != null) {
                    for (int nxt : same) {
                        if (!seen[nxt]) {
                            seen[nxt] = true;
                            q.offer(nxt);
                        }
                    }
                    same.clear();
                }
                if (idx - 1 >= 0 && !seen[idx - 1]) {
                    seen[idx - 1] = true;
                    q.offer(idx - 1);
                }
                if (idx + 1 < n && !seen[idx + 1]) {
                    seen[idx + 1] = true;
                    q.offer(idx + 1);
                }
            }
            steps++;
        }
        return -1;""",
        "visible": [
            {"arr": [100, -23, -23, 404, 100, 23, 23, 23, 3, 404]},
            {"arr": [7]},
            {"arr": [7, 6, 9, 6, 9, 6, 9, 7]},
        ],
        "hidden": [
            {"arr": [6, 1, 9]},
            {"arr": [11, 22, 33, 44, 55]},
            {"arr": [1, 2, 3, 4, 1]},
            {"arr": [5, 5, 5, 5, 5]},
            {"arr": [10, 20, 10, 20, 10, 20]},
            {"arr": [-1, -2, -3, -4, -1]},
            {"arr": [1, 2, 3, 4, 5, 6, 7, 8, 9, 1]},
            {"arr": [100, 2, 3, 4, 100, 5, 6, 7, 8, 9, 10, 100]},
            {"arr": [i for i in range(25)]},
            {"arr": [1 if i % 4 == 0 else i for i in range(30)]},
        ],
    },
    {
        "slug": "38-minimum-operations-to-reach-target",
        "title": "Minimum Operations to Reach Target Integer",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Microsoft", "Adobe"],
        "desc": (
            "Given two positive integers `start` and `target`, find the minimum number of operations needed to transform `start` into `target`.\n\n"
            "In each operation, you can either:\n"
            "- Multiply the current number by `2` (`x * 2`), or\n"
            "- Subtract `1` from the current number (`x - 1`).\n\n"
            "Return the minimum number of operations required."
        ),
        "cons": [
            "1 <= start, target <= 10^9"
        ],
        "hints": [
            "Work backwards from target to start: dividing by 2 or adding 1.",
            "If target is even and greater than start, target //= 2 is optimal. If target is odd, target += 1."
        ],
        "explanations": [
            "For start = 2, target = 3: 2 * 2 = 4, then 4 - 1 = 3 (2 ops).",
            "For start = 5, target = 8: 5 - 1 = 4, then 4 * 2 = 8 (2 ops).",
            "For start = 3, target = 10: 3 * 2 = 6, 6 - 1 = 5, 5 * 2 = 10 (3 ops)."
        ],
        "time": "O(log(target))",
        "space": "O(1)",
        "kind": "function",
        "method": "minOperations",
        "params": [("start", "int"), ("target", "int")],
        "ret": "int",
        "py": """        ops = 0
        while target > start:
            if target % 2 == 1:
                target += 1
            else:
                target //= 2
            ops += 1
        return ops + (start - target)""",
        "java": """        int ops = 0;
        while (target > start) {
            if (target % 2 == 1) {
                target++;
            } else {
                target /= 2;
            }
            ops++;
        }
        return ops + (start - target);""",
        "visible": [
            {"start": 2, "target": 3},
            {"start": 5, "target": 8},
            {"start": 3, "target": 10},
        ],
        "hidden": [
            {"start": 10, "target": 1},
            {"start": 1, "target": 1},
            {"start": 1, "target": 1000},
            {"start": 4, "target": 50},
            {"start": 1024, "target": 1},
            {"start": 7, "target": 19},
            {"start": 13, "target": 55},
            {"start": 100, "target": 200},
            {"start": 999, "target": 100000},
            {"start": 2, "target": 65536},
        ],
    },
    {
        "slug": "39-snakes-and-ladders-bfs",
        "title": "Snakes and Ladders Minimum Dice Rolls",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Uber"],
        "desc": (
            "You are given an `n x n` integer matrix `board` where the cells are labeled from `1` to `n^2` in a Boustrophedon style starting from the bottom-left of the board (i.e. `board[n - 1][0]`) and alternating direction each row.\n\n"
            "You start on square `1`. In each turn, from square `curr`, you choose a destination square `next` with a die roll of `1` to `6`: `curr + 1 <= next <= min(curr + 6, n^2)`.\n\n"
            "If `next` has a snake or ladder (i.e. `board[r][c] != -1`), you MUST move to the destination indicated by `board[r][c]`. You take at most one snake or ladder move per turn.\n\n"
            "Return the least number of dice rolls required to reach square `n^2`, or `-1` if it is impossible."
        ),
        "cons": [
            "n == board.length == board[i].length",
            "2 <= n <= 20",
            "board[i][j] is either -1 or in the range [1, n^2].",
            "The squares labeled 1 and n^2 do not have snakes or ladders."
        ],
        "hints": [
            "Convert 1D square numbers to 2D matrix coordinates (row and col) correctly honoring the alternating zigzag pattern.",
            "Use standard BFS. Keep a visited array of size n^2 + 1 to prevent visiting the same square twice."
        ],
        "explanations": [
            "Standard 6x6 board where BFS finds 4 moves to reach 36.",
            "For [[-1,-1],[-1,3]], reach square 4 in 1 roll (from 1 roll 2 lands on 3 which has ladder to 4 wait square 3 is ladder to 3? Or roll 1 lands on 2, etc.)."
        ],
        "time": "O(n^2)",
        "space": "O(n^2)",
        "kind": "function",
        "method": "snakesAndLadders",
        "params": [("board", "int[][]")],
        "ret": "int",
        "py": """        from collections import deque
        n = len(board)
        def get_rc(square):
            r = (square - 1) // n
            c = (square - 1) % n
            if r % 2 == 1:
                c = n - 1 - c
            return n - 1 - r, c

        q = deque([(1, 0)])
        seen = {1}
        while q:
            curr, moves = q.popleft()
            if curr == n * n:
                return moves
            for roll in range(1, 7):
                nxt = curr + roll
                if nxt > n * n:
                    break
                r, c = get_rc(nxt)
                dest = board[r][c] if board[r][c] != -1 else nxt
                if dest not in seen:
                    seen.add(dest)
                    q.append((dest, moves + 1))
        return -1""",
        "java": """        int n = board.length;
        int target = n * n;
        boolean[] seen = new boolean[target + 1];
        Queue<int[]> q = new ArrayDeque<>();
        q.offer(new int[]{1, 0});
        seen[1] = true;
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int s = cur[0], moves = cur[1];
            if (s == target) return moves;
            for (int roll = 1; roll <= 6 && s + roll <= target; roll++) {
                int nxt = s + roll;
                int r = (nxt - 1) / n;
                int c = (nxt - 1) % n;
                if (r % 2 == 1) c = n - 1 - c;
                int row = n - 1 - r;
                int dest = board[row][c] != -1 ? board[row][c] : nxt;
                if (!seen[dest]) {
                    seen[dest] = true;
                    q.offer(new int[]{dest, moves + 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {
                "board": [
                    [-1, -1, -1, -1, -1, -1],
                    [-1, -1, -1, -1, -1, -1],
                    [-1, -1, -1, -1, -1, -1],
                    [-1, 35, -1, -1, 13, -1],
                    [-1, -1, -1, -1, -1, -1],
                    [-1, 15, -1, -1, -1, -1],
                ]
            },
            {"board": [[-1, -1], [-1, 3]]},
        ],
        "hidden": [
            {"board": [[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]]},
            {"board": [[-1, 4, -1], [-1, -1, -1], [-1, -1, -1]]},
            {"board": [[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1]]},
            {"board": [[-1, 1, 2, -1], [2, 13, 1, -1], [-1, 10, -1, 2], [-1, -1, -1, -1]]},
            {"board": [[-1, -1, -1], [-1, 9, 8], [-1, -1, -1]]},
            {"board": [[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]},
            {"board": [[-1, -1, 19, 10, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]]},
            {"board": [[-1, 7, -1], [-1, 6, 9], [-1, -1, -1]]},
            {"board": [[-1, -1], [-1, -1]]},
            {"board": [[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, 15, -1, -1], [-1, -1, -1, -1]]},
        ],
    },
    {
        "slug": "40-shortest-path-to-get-food",
        "title": "Shortest Path to Get Food",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Meta"],
        "desc": (
            "You are starving and want to eat food as quickly as possible. You want to find the shortest path to any food cell in a grid.\n\n"
            "You are given an `m x n` character matrix, `grid`, of four different types of cells:\n"
            "- `'*'` is your location. There is exactly one `'*'` cell.\n"
            "- `'#'` is a food cell. There may be multiple food cells.\n"
            "- `'O'` is free space, and you can travel through these cells.\n"
            "- `'X'` is an obstacle, and you cannot travel through these cells.\n\n"
            "You can travel to an adjacent cell (north, east, south, or west) of an empty cell or food cell. Return the length of the shortest path for you to reach any food cell. If there is no path for you to reach food, return `-1`."
        ),
        "cons": [
            "m == grid.length",
            "n == grid[0].length",
            "1 <= m, n <= 200",
            "grid[row][col] is '*', 'X', 'O', or '#'.",
            "The grid contains exactly one '*'."
        ],
        "hints": [
            "Start a multi-directional BFS from the unique '*' cell.",
            "The first '#' reached during BFS gives the shortest path."
        ],
        "explanations": [
            "For grid with '*' at (0,1) and '#' at (1,3), 3 steps minimum.",
            "If all '#' are surrounded by 'X', return -1."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "getFood",
        "params": [("grid", "char[][]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(grid), len(grid[0])
        q = deque()
        seen = set()
        for r in range(m):
            for c in range(n):
                if grid[r][c] == '*':
                    q.append((r, c, 0))
                    seen.add((r, c))
                    break
            if q:
                break
        while q:
            r, c, d = q.popleft()
            if grid[r][c] == '#':
                return d
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] != 'X':
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1""",
        "java": """        int m = grid.length, n = grid[0].length;
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[m][n];
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (grid[r][c] == '*') {
                    q.offer(new int[]{r, c, 0});
                    seen[r][c] = true;
                    break;
                }
            }
            if (!q.isEmpty()) break;
        }
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            if (grid[r][c] == '#') return d;
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && !seen[nr][nc] && grid[nr][nc] != 'X') {
                    seen[nr][nc] = true;
                    q.offer(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {
                "grid": [
                    ["X", "X", "X", "X", "X", "X"],
                    ["X", "*", "O", "O", "O", "X"],
                    ["X", "O", "O", "#", "O", "X"],
                    ["X", "X", "X", "X", "X", "X"],
                ]
            },
            {
                "grid": [
                    ["X", "X", "X", "X", "X"],
                    ["X", "*", "X", "O", "X"],
                    ["X", "O", "X", "#", "X"],
                    ["X", "X", "X", "X", "X"],
                ]
            },
        ],
        "hidden": [
            {"grid": [["*", "#"]]},
            {"grid": [["*", "X", "#"]]},
            {"grid": [["#", "*"]]},
            {"grid": [["*", "O", "O", "#"]]},
            {"grid": [["O", "*"], ["#", "O"]]},
            {"grid": [["X", "*", "X"], ["X", "O", "X"], ["X", "#", "X"]]},
            {"grid": [["*", "O", "X"], ["O", "X", "O"], ["X", "O", "#"]]},
            {"grid": [["*", "O", "O"], ["O", "O", "O"], ["O", "O", "#"]]},
            {"grid": [["*", "X"], ["X", "#"]]},
            {"grid": [["O", "O", "*", "O"], ["O", "X", "X", "O"], ["#", "O", "O", "O"]]},
        ],
    },
    {
        "slug": "41-nearest-exit-from-entrance-in-maze",
        "title": "Nearest Exit from Entrance in Maze",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Meta", "Amazon", "Google"],
        "desc": (
            "You are given an `m x n` matrix `maze` (0-indexed) with empty cells (represented as `'.'`) and walls (represented as `'+'`). You are also given the `entrance` of the maze, where `entrance = [entrance_row, entrance_col]` denotes the row and column of the cell you are initially standing at.\n\n"
            "In one step, you can move one cell up, down, left, or right. You cannot step into a cell with a wall, and you cannot step outside the maze. Your goal is to find the nearest exit from the entrance.\n\n"
            "An exit is defined as an empty cell that is at the border of the maze. The entrance does not count as an exit.\n\n"
            "Return the number of steps in the shortest path from the entrance to the nearest exit, or `-1` if no such path exists."
        ),
        "cons": [
            "m == maze.length",
            "n == maze[i].length",
            "1 <= m, n <= 100",
            "maze[i][j] is either '.' or '+'.",
            "entrance.length == 2",
            "0 <= entrance_row < m",
            "0 <= entrance_col < n",
            "entrance will always be an empty cell."
        ],
        "hints": [
            "Use BFS starting from the entrance coordinate.",
            "An exit is any '.' on row 0, row m-1, col 0, or col n-1 that is not the entrance itself."
        ],
        "explanations": [
            "Entrance at [1,2]. Nearest exit is at [0,2] with 1 step.",
            "Entrance at [0,0] with no other reachable border empty cell returns -1."
        ],
        "time": "O(m * n)",
        "space": "O(m * n)",
        "kind": "function",
        "method": "nearestExit",
        "params": [("maze", "char[][]"), ("entrance", "int[]")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(maze), len(maze[0])
        er, ec = entrance[0], entrance[1]
        q = deque([(er, ec, 0)])
        seen = {(er, ec)}
        while q:
            r, c, d = q.popleft()
            if (r == 0 or r == m - 1 or c == 0 or c == n - 1) and (r != er or c != ec):
                return d
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and maze[nr][nc] == '.' and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    q.append((nr, nc, d + 1))
        return -1""",
        "java": """        int m = maze.length, n = maze[0].length;
        int er = entrance[0], ec = entrance[1];
        Queue<int[]> q = new ArrayDeque<>();
        boolean[][] seen = new boolean[m][n];
        q.offer(new int[]{er, ec, 0});
        seen[er][ec] = true;
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int r = cur[0], c = cur[1], d = cur[2];
            if ((r == 0 || r == m - 1 || c == 0 || c == n - 1) && (r != er || c != ec)) {
                return d;
            }
            for (int[] dir : dirs) {
                int nr = r + dir[0], nc = c + dir[1];
                if (nr >= 0 && nr < m && nc >= 0 && nc < n && maze[nr][nc] == '.' && !seen[nr][nc]) {
                    seen[nr][nc] = true;
                    q.offer(new int[]{nr, nc, d + 1});
                }
            }
        }
        return -1;""",
        "visible": [
            {
                "maze": [
                    ["+", "+", ".", "+"],
                    [".", ".", ".", "+"],
                    ["+", "+", "+", "."],
                ],
                "entrance": [1, 2],
            },
            {
                "maze": [
                    ["+", "+", "+"],
                    [".", ".", "."],
                    ["+", "+", "+"],
                ],
                "entrance": [1, 0],
            },
        ],
        "hidden": [
            {"maze": [[".", "+"]], "entrance": [0, 0]},
            {"maze": [["+", "."], [".", "+"]], "entrance": [0, 1]},
            {"maze": [[".", ".", "."]], "entrance": [0, 1]},
            {
                "maze": [
                    [".", "+", "+"],
                    ["+", "+", "+"],
                    ["+", "+", "+"],
                ],
                "entrance": [0, 0],
            },
            {
                "maze": [
                    ["+", ".", "+", "+"],
                    ["+", ".", "+", "+"],
                    ["+", ".", ".", "+"],
                    ["+", "+", ".", "+"],
                ],
                "entrance": [0, 1],
            },
            {
                "maze": [
                    [".", ".", "."],
                    [".", "+", "."],
                    [".", ".", "."],
                ],
                "entrance": [1, 0],
            },
            {
                "maze": [
                    ["+", "+", "+", "+"],
                    ["+", ".", ".", "+"],
                    ["+", "+", "+", "+"],
                ],
                "entrance": [1, 1],
            },
            {
                "maze": [
                    ["+", ".", "+"],
                    [".", ".", "."],
                    ["+", ".", "+"],
                ],
                "entrance": [1, 1],
            },
            {
                "maze": [
                    [".", ".", "+"],
                    ["+", ".", "+"],
                    ["+", ".", "."],
                ],
                "entrance": [0, 0],
            },
            {
                "maze": [
                    ["+", "+", "+"],
                    [".", ".", "."],
                    [".", ".", "."],
                ],
                "entrance": [2, 1],
            },
        ],
    },
    {
        "slug": "42-minimum-knight-moves-bounded",
        "title": "Minimum Knight Moves on Infinite Board",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Meta", "Google", "Amazon"],
        "desc": (
            "In an infinite chess board, you have a knight at square `[0, 0]`.\n\n"
            "A knight has 8 possible moves it can make, as standard in chess. Each move is two squares in a cardinal direction, then one square in an orthogonal direction.\n\n"
            "Return the minimum number of steps needed to move the knight to the square `[x, y]`. It is guaranteed the answer will exist."
        ),
        "cons": [
            "-300 <= x, y <= 300",
            "0 <= |x| + |y| <= 300"
        ],
        "hints": [
            "Due to 4-way symmetry, minKnightMoves(x, y) == minKnightMoves(|x|, |y|).",
            "Use BFS restricted to positive coordinates with a small boundary margin around 0."
        ],
        "explanations": [
            "For [2, 1], [0,0] -> [2,1] takes 1 move.",
            "For [5, 5], [0,0] -> [2,1] -> [4,2] -> [3,4] -> [5,5] takes 4 moves."
        ],
        "time": "O(|x| * |y|)",
        "space": "O(|x| * |y|)",
        "kind": "function",
        "method": "minKnightMoves",
        "params": [("x", "int"), ("y", "int")],
        "ret": "int",
        "py": """        from collections import deque
        x, y = abs(x), abs(y)
        q = deque([(0, 0, 0)])
        seen = {(0, 0)}
        while q:
            cx, cy, d = q.popleft()
            if cx == x and cy == y:
                return d
            for dx, dy in [(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]:
                nx, ny = cx + dx, cy + dy
                if nx >= -2 and ny >= -2 and nx <= x + 4 and ny <= y + 4:
                    if (nx, ny) not in seen:
                        seen.add((nx, ny))
                        q.append((nx, ny, d + 1))
        return -1""",
        "java": """        x = Math.abs(x);
        y = Math.abs(y);
        Queue<int[]> q = new ArrayDeque<>();
        Set<Long> seen = new HashSet<>();
        q.offer(new int[]{0, 0, 0});
        seen.add(0L);
        int[][] dirs = {{1,2},{2,1},{2,-1},{1,-2},{-1,-2},{-2,-1},{-2,1},{-1,2}};
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int cx = cur[0], cy = cur[1], d = cur[2];
            if (cx == x && cy == y) return d;
            for (int[] dir : dirs) {
                int nx = cx + dir[0], ny = cy + dir[1];
                if (nx >= -2 && ny >= -2 && nx <= x + 4 && ny <= y + 4) {
                    long key = (((long)(nx + 500)) << 32) | ((long)(ny + 500) & 0xFFFFFFFFL);
                    if (seen.add(key)) {
                        q.offer(new int[]{nx, ny, d + 1});
                    }
                }
            }
        }
        return -1;""",
        "visible": [
            {"x": 2, "y": 1},
            {"x": 5, "y": 5},
        ],
        "hidden": [
            {"x": 0, "y": 0},
            {"x": 1, "y": 1},
            {"x": 0, "y": 1},
            {"x": 0, "y": 2},
            {"x": 3, "y": 3},
            {"x": -2, "y": -1},
            {"x": 10, "y": 10},
            {"x": 15, "y": 12},
            {"x": -15, "y": 8},
            {"x": 20, "y": 0},
        ],
    },
    {
        "slug": "43-single-threaded-cpu-scheduler",
        "title": "Single-Threaded CPU Task Scheduling Order",
        "difficulty": "Medium",
        "subtopic": "Task Scheduler",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given `n` tasks labeled from `0` to `n - 1` represented by a 2D integer array `tasks`, where `tasks[i] = [enqueueTime_i, processingTime_i]` means that the `i`-th task will be available to process at `enqueueTime_i` and will take `processingTime_i` to finish.\n\n"
            "You have a single-threaded CPU that can process at most one task at a time and will act in the following way:\n"
            "- If the CPU is idle and there are no available tasks, it remains idle until a task arrives.\n"
            "- If the CPU is idle and there are available tasks, it chooses the task with the shortest processing time. If there is a tie, it chooses the task with the smallest index.\n"
            "- Once a task has started, the CPU processes the entire task without stopping.\n"
            "- After finishing a task, the CPU immediately checks for new tasks.\n\n"
            "Return the order in which the CPU will process the tasks."
        ),
        "cons": [
            "tasks.length == n",
            "1 <= n <= 10^5",
            "1 <= enqueueTime_i, processingTime_i <= 10^9"
        ],
        "hints": [
            "Sort tasks by arrival time.",
            "Use a min-priority queue ordered by processing time, then original index.",
            "Advance current time either to the next task's arrival time (if queue is empty) or by the duration of the processed task."
        ],
        "explanations": [
            "tasks = [[1,2],[2,4],[3,2],[4,1]] -> order is [0, 2, 3, 1].",
            "tasks = [[7,10],[7,12],[7,5],[7,4],[7,2]] -> all arrive at 7, sorted by processing time: [4, 3, 2, 0, 1]."
        ],
        "time": "O(n log n)",
        "space": "O(n)",
        "kind": "function",
        "method": "getOrder",
        "params": [("tasks", "int[][]")],
        "ret": "int[]",
        "py": """        import heapq
        n = len(tasks)
        events = sorted([(tasks[i][0], tasks[i][1], i) for i in range(n)])
        pq = []
        res = []
        i = 0
        curr_time = 0
        while len(res) < n:
            if not pq and curr_time < events[i][0]:
                curr_time = events[i][0]
            while i < n and events[i][0] <= curr_time:
                heapq.heappush(pq, (events[i][1], events[i][2]))
                i += 1
            duration, idx = heapq.heappop(pq)
            curr_time += duration
            res.append(idx)
        return res""",
        "java": """        int n = tasks.length;
        int[][] indexed = new int[n][3];
        for (int i = 0; i < n; i++) {
            indexed[i][0] = tasks[i][0];
            indexed[i][1] = tasks[i][1];
            indexed[i][2] = i;
        }
        Arrays.sort(indexed, (a, b) -> Integer.compare(a[0], b[0]));
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> {
            if (a[0] != b[0]) return Integer.compare(a[0], b[0]);
            return Integer.compare(a[1], b[1]);
        });
        int[] res = new int[n];
        int resIdx = 0, i = 0;
        long curTime = 0;
        while (resIdx < n) {
            if (pq.isEmpty() && curTime < indexed[i][0]) {
                curTime = indexed[i][0];
            }
            while (i < n && indexed[i][0] <= curTime) {
                pq.offer(new int[]{indexed[i][1], indexed[i][2]});
                i++;
            }
            int[] task = pq.poll();
            curTime += task[0];
            res[resIdx++] = task[1];
        }
        return res;""",
        "visible": [
            {"tasks": [[1, 2], [2, 4], [3, 2], [4, 1]]},
            {"tasks": [[7, 10], [7, 12], [7, 5], [7, 4], [7, 2]]},
        ],
        "hidden": [
            {"tasks": [[1, 1]]},
            {"tasks": [[5, 2], [7, 2], [9, 2]]},
            {"tasks": [[10, 5], [1, 2], [10, 2]]},
            {"tasks": [[19, 13], [16, 9], [21, 10], [32, 25], [37, 4], [49, 24], [2, 15], [38, 41], [37, 34], [33, 6], [45, 4], [18, 18], [46, 39], [12, 24]]},
            {"tasks": [[1, 100], [2, 1], [3, 1], [4, 1]]},
            {"tasks": [[10, 10], [20, 20], [30, 30]]},
            {"tasks": [[1, 5], [1, 5], [1, 5]]},
            {"tasks": [[i, 10 - i] for i in range(1, 10)]},
            {"tasks": [[i * 2, i] for i in range(1, 12)]},
            {"tasks": [[100, 1], [1, 100]]},
        ],
    },
    {
        "slug": "44-bus-routes-min-transfers",
        "title": "Bus Routes Minimum Buses Taken",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Uber", "Google", "Amazon"],
        "desc": (
            "You are given an array `routes` representing bus routes where `routes[i]` is a bus route that the `i`-th bus repeats forever.\n\n"
            "For example, if `routes[0] = [1, 5, 7]`, this means that the 0th bus travels in the sequence `1 -> 5 -> 7 -> 1 -> 5 -> 7 -> ...` forever.\n\n"
            "You will start at the bus stop `source` (You are not on any bus initially), and you want to go to the bus stop `target`. You can travel between bus stops only by buses.\n\n"
            "Return the least number of buses you must take to travel from `source` to `target`. Return `-1` if it is impossible."
        ),
        "cons": [
            "1 <= routes.length <= 500",
            "1 <= routes[i].length <= 10^4",
            "All values of routes[i] are unique.",
            "sum(routes[i].length) <= 10^5",
            "0 <= routes[i][j] < 10^6",
            "0 <= source, target < 10^6"
        ],
        "hints": [
            "Build an inverted index mapping each stop to the buses that visit that stop.",
            "Run BFS over bus routes or stops. Mark buses as visited so no route is traversed more than once."
        ],
        "explanations": [
            "routes = [[1,2,7],[3,6,7]], source = 1, target = 6: Take bus 0 to stop 7, then bus 1 to stop 6. Total: 2 buses.",
            "routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12: Take bus 1, transfer to bus 3, transfer to bus 4. Minimum: -1 if impossible."
        ],
        "time": "O(sum(routes[i].length))",
        "space": "O(sum(routes[i].length))",
        "kind": "function",
        "method": "numBusesToDestination",
        "params": [("routes", "int[][]"), ("source", "int"), ("target", "int")],
        "ret": "int",
        "py": """        from collections import deque, defaultdict
        if source == target:
            return 0
        stop_to_buses = defaultdict(list)
        for b, route in enumerate(routes):
            for stop in route:
                stop_to_buses[stop].append(b)
        if source not in stop_to_buses or target not in stop_to_buses:
            return -1
        q = deque([(source, 0)])
        seen_stops = {source}
        seen_buses = set()
        while q:
            stop, buses_taken = q.popleft()
            if stop == target:
                return buses_taken
            for b in stop_to_buses[stop]:
                if b not in seen_buses:
                    seen_buses.add(b)
                    for nxt_stop in routes[b]:
                        if nxt_stop not in seen_stops:
                            seen_stops.add(nxt_stop)
                            q.append((nxt_stop, buses_taken + 1))
        return -1""",
        "java": """        if (source == target) return 0;
        Map<Integer, List<Integer>> stopToBuses = new HashMap<>();
        for (int b = 0; b < routes.length; b++) {
            for (int stop : routes[b]) {
                stopToBuses.computeIfAbsent(stop, k -> new ArrayList<>()).add(b);
            }
        }
        if (!stopToBuses.containsKey(source) || !stopToBuses.containsKey(target)) return -1;
        Queue<int[]> q = new ArrayDeque<>();
        Set<Integer> seenStops = new HashSet<>();
        boolean[] seenBuses = new boolean[routes.length];
        q.offer(new int[]{source, 0});
        seenStops.add(source);
        while (!q.isEmpty()) {
            int[] cur = q.poll();
            int stop = cur[0], count = cur[1];
            if (stop == target) return count;
            for (int b : stopToBuses.getOrDefault(stop, Collections.emptyList())) {
                if (!seenBuses[b]) {
                    seenBuses[b] = true;
                    for (int nxt : routes[b]) {
                        if (seenStops.add(nxt)) {
                            q.offer(new int[]{nxt, count + 1});
                        }
                    }
                }
            }
        }
        return -1;""",
        "visible": [
            {"routes": [[1, 2, 7], [3, 6, 7]], "source": 1, "target": 6},
            {"routes": [[7, 12], [4, 5, 15], [6], [15, 19], [9, 12, 13]], "source": 15, "target": 12},
        ],
        "hidden": [
            {"routes": [[1, 2], [2, 3], [3, 4]], "source": 1, "target": 4},
            {"routes": [[1, 2, 3, 4]], "source": 1, "target": 4},
            {"routes": [[1, 2], [3, 4]], "source": 1, "target": 4},
            {"routes": [[1, 2, 3]], "source": 2, "target": 2},
            {"routes": [[10, 20], [20, 30], [30, 40], [40, 50]], "source": 10, "target": 50},
            {"routes": [[1, 5], [5, 10], [10, 15], [2, 15]], "source": 1, "target": 2},
            {"routes": [[1, 2, 3], [4, 5, 6]], "source": 1, "target": 6},
            {"routes": [[2, 4], [2, 6], [6, 8]], "source": 4, "target": 8},
            {"routes": [[1, 7], [7, 8], [8, 9], [9, 10]], "source": 1, "target": 10},
            {"routes": [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6]], "source": 1, "target": 6},
        ],
    },
    {
        "slug": "45-cut-off-trees-for-golf-event-bfs",
        "title": "Cut Off Trees for Golf Event Minimum Steps",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Amazon", "Google", "Microsoft"],
        "desc": (
            "You are asked to cut off all the trees in a forest for a golf event. The forest is represented as an `m x n` grid. In this grid:\n\n"
            "- `0` means the cell cannot be walked through (an obstacle).\n"
            "- `1` means the cell is an empty flat ground and can be walked through.\n"
            "- An integer greater than `1` represents a tree with that height, and can be walked through.\n\n"
            "You must cut off all trees in order from the shortest tree to the tallest tree. You start at point `(0, 0)`.\n\n"
            "Return the minimum steps you need to walk to cut off all trees. If you cannot cut off all trees, return `-1`."
        ),
        "cons": [
            "m == forest.length",
            "n == forest[i].length",
            "1 <= m, n <= 10",
            "0 <= forest[i][j] <= 1000",
            "All trees have unique heights greater than 1."
        ],
        "hints": [
            "Collect all tree coordinates and sort them by height.",
            "Use BFS between consecutive tree locations in the sorted order.",
            "If any BFS fails to reach the next tree, return -1."
        ],
        "explanations": [
            "For [[1,2,3],[0,0,4],[7,6,5]], starting at (0,0), cut 2, 3, 4, 5, 6, 7 takes 6 steps.",
            "For [[1,2,3],[0,0,0],[7,6,5]], bottom row unreachable, return -1."
        ],
        "time": "O(T * m * n) where T is number of trees",
        "space": "O(m * n)",
        "kind": "function",
        "method": "cutOffTree",
        "params": [("forest", "List<List<Integer>>")],
        "ret": "int",
        "py": """        from collections import deque
        m, n = len(forest), len(forest[0])
        trees = []
        for r in range(m):
            for c in range(n):
                if forest[r][c] > 1:
                    trees.append((forest[r][c], r, c))
        trees.sort()

        def bfs(sr, sc, tr, tc):
            if sr == tr and sc == tc:
                return 0
            q = deque([(sr, sc, 0)])
            seen = {(sr, sc)}
            while q:
                r, c, d = q.popleft()
                if r == tr and c == tc:
                    return d
                for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and forest[nr][nc] != 0:
                        seen.add((nr, nc))
                        q.append((nr, nc, d + 1))
            return -1

        total_steps = 0
        cr, cc = 0, 0
        for _, tr, tc in trees:
            steps = bfs(cr, cc, tr, tc)
            if steps == -1:
                return -1
            total_steps += steps
            cr, cc = tr, tc
        return total_steps""",
        "java": """        int m = forest.size(), n = forest.get(0).size();
        List<int[]> trees = new ArrayList<>();
        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                int h = forest.get(r).get(c);
                if (h > 1) trees.add(new int[]{h, r, c});
            }
        }
        trees.sort(Comparator.comparingInt(a -> a[0]));
        int total = 0, cr = 0, cc = 0;
        int[][] dirs = {{-1,0},{1,0},{0,-1},{0,1}};
        for (int[] t : trees) {
            int tr = t[1], tc = t[2];
            int steps = -1;
            if (cr == tr && cc == tc) {
                steps = 0;
            } else {
                Queue<int[]> q = new ArrayDeque<>();
                boolean[][] seen = new boolean[m][n];
                q.offer(new int[]{cr, cc, 0});
                seen[cr][cc] = true;
                while (!q.isEmpty()) {
                    int[] cur = q.poll();
                    int r = cur[0], c = cur[1], d = cur[2];
                    if (r == tr && c == tc) {
                        steps = d;
                        break;
                    }
                    for (int[] dir : dirs) {
                        int nr = r + dir[0], nc = c + dir[1];
                        if (nr >= 0 && nr < m && nc >= 0 && nc < n && !seen[nr][nc] && forest.get(nr).get(nc) != 0) {
                            seen[nr][nc] = true;
                            q.offer(new int[]{nr, nc, d + 1});
                        }
                    }
                }
            }
            if (steps == -1) return -1;
            total += steps;
            cr = tr;
            cc = tc;
        }
        return total;""",
        "visible": [
            {"forest": [[1, 2, 3], [0, 0, 4], [7, 6, 5]]},
            {"forest": [[1, 2, 3], [0, 0, 0], [7, 6, 5]]},
        ],
        "hidden": [
            {"forest": [[2, 3, 4], [0, 0, 5], [8, 7, 6]]},
            {"forest": [[1, 1], [1, 2]]},
            {"forest": [[1]]},
            {"forest": [[4, 2], [3, 5]]},
            {"forest": [[1, 2], [0, 3]]},
            {"forest": [[5, 4, 3], [2, 0, 0], [0, 0, 6]]},
            {"forest": [[1, 0, 2]]},
            {"forest": [[1, 2, 3, 4]]},
            {"forest": [[2], [3], [4]]},
            {"forest": [[1, 2, 0], [0, 3, 4], [0, 0, 5]]},
        ],
    },
    {
        "slug": "46-design-snake-game",
        "title": "Design Snake Game Simulation",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "Design a Snake game that is played on a device with screen size `height x width`.\n\n"
            "The snake is initially located at the top-left corner `(0, 0)` with length `1` unit.\n\n"
            "You are given an array of food items `food` where `food[i] = [r_i, c_i]` is the row and column of the `i`-th piece of food. When a snake eats the food, its length and your score increase by 1. The next food item immediately appears at `food[i + 1]`.\n\n"
            "In each step, the snake moves in one of four directions: `'U'` (up), `'D'` (down), `'L'` (left), or `'R'` (right).\n\n"
            "The game is over if the snake moves out of bounds or bites its own body. If the game is over, return `-1`. Otherwise, return the current score."
        ),
        "cons": [
            "1 <= width, height <= 10^4",
            "1 <= food.length <= 50",
            "direction is 'U', 'D', 'L', or 'R'."
        ],
        "hints": [
            "Use a deque to store the body coordinates of the snake from head to tail.",
            "When moving, if the new head does not eat food, pop the tail before checking whether the new head collides with the body."
        ],
        "explanations": [
            "width = 3, height = 2, food = [[1,2],[0,1]]: moves 'R' -> 0, 'D' -> 0, 'R' -> 1 (eats food), 'U' -> 1, 'L' -> 2 (eats food), 'U' -> -1 (hits wall)."
        ],
        "time": "O(1) per move",
        "space": "O(width * height + len(food))",
        "kind": "design",
        "className": "SnakeGame",
        "ctorParams": [("width", "int"), ("height", "int"), ("food", "int[][]")],
        "methods": [("move", [("direction", "String")], "int")],
        "py_class": """from collections import deque
class SnakeGame:
    def __init__(self, width: int, height: int, food: List[List[int]]) -> None:
        self.w = width
        self.h = height
        self.food = food
        self.food_idx = 0
        self.body = deque([(0, 0)])
        self.body_set = {(0, 0)}
        self.score = 0

    def move(self, direction: str) -> int:
        head_r, head_c = self.body[0]
        if direction == "U":
            head_r -= 1
        elif direction == "D":
            head_r += 1
        elif direction == "L":
            head_c -= 1
        elif direction == "R":
            head_c += 1
        if head_r < 0 or head_r >= self.h or head_c < 0 or head_c >= self.w:
            return -1
        if self.food_idx < len(self.food) and self.food[self.food_idx][0] == head_r and self.food[self.food_idx][1] == head_c:
            self.food_idx += 1
            self.score += 1
        else:
            tail = self.body.pop()
            self.body_set.remove(tail)
        if (head_r, head_c) in self.body_set:
            return -1
        self.body.appendleft((head_r, head_c))
        self.body_set.add((head_r, head_c))
        return self.score
""",
        "java_class": """class SnakeGame {
    private int w, h, score, foodIdx;
    private int[][] food;
    private ArrayDeque<Integer> body;
    private Set<Integer> bodySet;

    public SnakeGame(int width, int height, int[][] food) {
        this.w = width;
        this.h = height;
        this.food = food;
        this.foodIdx = 0;
        this.score = 0;
        this.body = new ArrayDeque<>();
        this.bodySet = new HashSet<>();
        body.offerFirst(0);
        bodySet.add(0);
    }

    public int move(String direction) {
        int head = body.peekFirst();
        int r = head / w, c = head % w;
        if ("U".equals(direction)) r--;
        else if ("D".equals(direction)) r++;
        else if ("L".equals(direction)) c--;
        else if ("R".equals(direction)) c++;
        if (r < 0 || r >= h || c < 0 || c >= w) return -1;
        if (foodIdx < food.length && food[foodIdx][0] == r && food[foodIdx][1] == c) {
            foodIdx++;
            score++;
        } else {
            int tail = body.pollLast();
            bodySet.remove(tail);
        }
        int newHead = r * w + c;
        if (bodySet.contains(newHead)) return -1;
        body.offerFirst(newHead);
        bodySet.add(newHead);
        return score;
    }
}
""",
        "visible": [
            {
                "ops": ["SnakeGame", "move", "move", "move", "move", "move", "move"],
                "args": [[3, 2, [[1, 2], [0, 1]]], ["R"], ["D"], ["R"], ["U"], ["L"], ["U"]],
            },
            {
                "ops": ["SnakeGame", "move", "move"],
                "args": [[2, 2, [[0, 1]]], ["R"], ["D"]],
            },
        ],
        "hidden": [
            {
                "ops": ["SnakeGame", "move"],
                "args": [[2, 2, [[1, 1]]], ["L"]],
            },
            {
                "ops": ["SnakeGame", "move"],
                "args": [[2, 2, [[1, 1]]], ["U"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move"],
                "args": [[3, 3, [[2, 0]]], ["D"], ["D"], ["R"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move", "move"],
                "args": [[2, 2, [[0, 1], [1, 1], [1, 0]]], ["R"], ["D"], ["L"], ["U"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move", "move"],
                "args": [[3, 3, [[0, 1]]], ["R"], ["D"], ["L"], ["U"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move"],
                "args": [[5, 5, [[0, 1], [0, 2]]], ["R"], ["R"], ["R"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move", "move", "move"],
                "args": [[4, 4, [[1, 0], [2, 0]]], ["D"], ["D"], ["R"], ["U"], ["L"]],
            },
            {
                "ops": ["SnakeGame", "move", "move"],
                "args": [[1, 1, []], ["R"], ["D"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move", "move"],
                "args": [[3, 3, [[0, 2]]], ["R"], ["R"], ["D"], ["D"]],
            },
            {
                "ops": ["SnakeGame", "move", "move", "move"],
                "args": [[10, 10, [[1, 0]]], ["D"], ["R"], ["D"]],
            },
        ],
    },
    {
        "slug": "47-design-most-recently-used-queue",
        "title": "Design Most Recently Used Queue",
        "difficulty": "Medium",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Microsoft"],
        "desc": (
            "Design a queue-like data structure that moves targeted elements to the back of the queue.\n\n"
            "Implement the `MRUQueue` class:\n"
            "- `MRUQueue(int n)` constructs the queue with `n` elements initialized to values `1, 2, ..., n` (1-indexed).\n"
            "- `int fetch(int k)` moves the `k`-th element (1-indexed) to the end of the queue and returns it."
        ),
        "cons": [
            "1 <= n <= 2000",
            "1 <= k <= n",
            "At most 2000 calls will be made to fetch."
        ],
        "hints": [
            "A standard array or list with pop(k-1) and append(val) runs in O(N) per operation.",
            "Can be optimized with B-Tree or square root decomposition, but for n <= 2000 dynamic list is fast and clean."
        ],
        "explanations": [
            "n = 8: [1,2,3,4,5,6,7,8]. fetch(3) removes 3, adds to end: returns 3, queue is [1,2,4,5,6,7,8,3]. fetch(5) removes 6: returns 6."
        ],
        "time": "O(n) per fetch",
        "space": "O(n)",
        "kind": "design",
        "className": "MRUQueue",
        "ctorParams": [("n", "int")],
        "methods": [("fetch", [("k", "int")], "int")],
        "py_class": """class MRUQueue:
    def __init__(self, n: int) -> None:
        self.queue = list(range(1, n + 1))

    def fetch(self, k: int) -> int:
        val = self.queue.pop(k - 1)
        self.queue.append(val)
        return val
""",
        "java_class": """class MRUQueue {
    private List<Integer> list;

    public MRUQueue(int n) {
        list = new ArrayList<>(n);
        for (int i = 1; i <= n; i++) list.add(i);
    }

    public int fetch(int k) {
        int val = list.remove(k - 1);
        list.add(val);
        return val;
    }
}
""",
        "visible": [
            {
                "ops": ["MRUQueue", "fetch", "fetch", "fetch", "fetch"],
                "args": [[8], [3], [5], [2], [8]],
            },
            {
                "ops": ["MRUQueue", "fetch", "fetch"],
                "args": [[3], [1], [1]],
            },
        ],
        "hidden": [
            {"ops": ["MRUQueue", "fetch"], "args": [[1], [1]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch"], "args": [[4], [4], [4], [4]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch"], "args": [[5], [1], [2], [3]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch", "fetch"], "args": [[6], [2], [2], [2], [2]]},
            {"ops": ["MRUQueue", "fetch", "fetch"], "args": [[10], [5], [5]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch", "fetch", "fetch"], "args": [[15], [1], [15], [7], [3], [10]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch"], "args": [[20], [20], [1], [10]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch", "fetch"], "args": [[50], [25], [1], [49], [25]]},
            {"ops": ["MRUQueue", "fetch", "fetch"], "args": [[100], [100], [1]]},
            {"ops": ["MRUQueue", "fetch", "fetch", "fetch"], "args": [[2], [1], [2], [1]]},
        ],
    },
    {
        "slug": "48-implement-queue-using-single-stack",
        "title": "Implement Queue using Single Stack via Recursion",
        "difficulty": "Medium",
        "subtopic": "Queue via Stacks",
        "companies": ["Microsoft", "Amazon", "Google"],
        "desc": (
            "Implement a first-in-first-out (FIFO) queue using only a single internal stack by leveraging the recursive call stack.\n\n"
            "Implement the `QueueViaStack` class:\n"
            "- `void push(int x)` Pushes element `x` to the back of the queue.\n"
            "- `int pop()` Removes the element from the front of the queue and returns it.\n"
            "- `int peek()` Returns the element at the front of the queue.\n"
            "- `boolean empty()` Returns `true` if the queue is empty, `false` otherwise."
        ),
        "cons": [
            "1 <= x <= 1000",
            "At most 100 calls will be made to push, pop, peek, and empty.",
            "All calls to pop and peek are valid."
        ],
        "hints": [
            "When popping or peeking, pop the top element, recursively call pop/peek until reaching the bottom of the stack, and push back elements as recursion unwinds."
        ],
        "explanations": [
            "push(1), push(2), peek() -> 1, pop() -> 1, empty() -> false."
        ],
        "time": "O(n) per pop/peek, O(1) push",
        "space": "O(n)",
        "kind": "design",
        "className": "QueueViaStack",
        "ctorParams": [],
        "methods": [
            ("push", [("x", "int")], "void"),
            ("pop", [], "int"),
            ("peek", [], "int"),
            ("empty", [], "boolean"),
        ],
        "py_class": """class QueueViaStack:
    def __init__(self) -> None:
        self.stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        top = self.stack.pop()
        if not self.stack:
            return top
        res = self.pop()
        self.stack.append(top)
        return res

    def peek(self) -> int:
        top = self.stack.pop()
        if not self.stack:
            self.stack.append(top)
            return top
        res = self.peek()
        self.stack.append(top)
        return res

    def empty(self) -> bool:
        return len(self.stack) == 0
""",
        "java_class": """class QueueViaStack {
    private ArrayDeque<Integer> stack = new ArrayDeque<>();

    public QueueViaStack() {}

    public void push(int x) {
        stack.push(x);
    }

    public int pop() {
        int top = stack.pop();
        if (stack.isEmpty()) {
            return top;
        }
        int res = pop();
        stack.push(top);
        return res;
    }

    public int peek() {
        int top = stack.pop();
        if (stack.isEmpty()) {
            stack.push(top);
            return top;
        }
        int res = peek();
        stack.push(top);
        return res;
    }

    public boolean empty() {
        return stack.isEmpty();
    }
}
""",
        "visible": [
            {
                "ops": ["QueueViaStack", "push", "push", "peek", "pop", "empty"],
                "args": [[], [1], [2], [], [], []],
            },
            {
                "ops": ["QueueViaStack", "push", "pop", "empty"],
                "args": [[], [5], [], []],
            },
        ],
        "hidden": [
            {"ops": ["QueueViaStack", "push", "push", "push", "pop", "pop", "pop"], "args": [[], [1], [2], [3], [], [], []]},
            {"ops": ["QueueViaStack", "empty"], "args": [[], []]},
            {"ops": ["QueueViaStack", "push", "peek", "push", "peek"], "args": [[], [10], [], [20], []]},
            {"ops": ["QueueViaStack", "push", "push", "pop", "push", "pop", "pop"], "args": [[], [1], [2], [], [3], [], []]},
            {"ops": ["QueueViaStack", "push", "pop", "push", "peek", "empty"], "args": [[], [7], [], [8], [], []]},
            {"ops": ["QueueViaStack", "push", "push", "push", "push", "pop", "peek"], "args": [[], [4], [3], [2], [1], [], []]},
            {"ops": ["QueueViaStack", "push", "push", "peek", "pop", "peek"], "args": [[], [100], [200], [], [], []]},
            {"ops": ["QueueViaStack", "push", "empty", "pop", "empty"], "args": [[], [42], [], [], []]},
            {"ops": ["QueueViaStack", "push", "push", "push", "empty", "peek"], "args": [[], [5], [6], [7], [], []]},
            {"ops": ["QueueViaStack", "push", "push", "pop", "peek", "pop", "empty"], "args": [[], [9], [11], [], [], [], []]},
        ],
    },
    {
        "slug": "49-sliding-window-minimum-k",
        "title": "Sliding Window Minimum of Size K",
        "difficulty": "Hard",
        "subtopic": "Deque Operations",
        "companies": ["Google", "Amazon", "Microsoft"],
        "desc": (
            "You are given an array of integers `nums`, there is a sliding window of size `k` which is moving from the very left of the array to the very right. You can only see the `k` numbers in the window. Each time the sliding window moves right by one position.\n\n"
            "Return the min sliding window, containing the minimum element in each sliding window."
        ),
        "cons": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4",
            "1 <= k <= nums.length"
        ],
        "hints": [
            "Use a monotonic deque storing indices of elements in increasing order of their values.",
            "Before inserting an element, pop indices from the back whose values are >= current value.",
            "The front of the deque always holds the index of the minimum element in the current window."
        ],
        "explanations": [
            "For nums = [1,3,-1,-3,5,3,6,7] and k = 3, windows give [-1, -3, -3, -3, 3, 3].",
            "For nums = [1] and k = 1, return [1]."
        ],
        "time": "O(n)",
        "space": "O(k)",
        "kind": "function",
        "method": "minSlidingWindow",
        "params": [("nums", "int[]"), ("k", "int")],
        "ret": "int[]",
        "py": """        from collections import deque
        q = deque()
        res = []
        for i, x in enumerate(nums):
            while q and nums[q[-1]] >= x:
                q.pop()
            q.append(i)
            if q[0] <= i - k:
                q.popleft()
            if i >= k - 1:
                res.append(nums[q[0]])
        return res""",
        "java": """        ArrayDeque<Integer> q = new ArrayDeque<>();
        int n = nums.length;
        int[] res = new int[n - k + 1];
        for (int i = 0; i < n; i++) {
            while (!q.isEmpty() && nums[q.peekLast()] >= nums[i]) {
                q.pollLast();
            }
            q.offerLast(i);
            if (q.peekFirst() <= i - k) {
                q.pollFirst();
            }
            if (i >= k - 1) {
                res[i - k + 1] = nums[q.peekFirst()];
            }
        }
        return res;""",
        "visible": [
            {"nums": [1, 3, -1, -3, 5, 3, 6, 7], "k": 3},
            {"nums": [1], "k": 1},
        ],
        "hidden": [
            {"nums": [7, 2, 4], "k": 2},
            {"nums": [1, 2, 3, 4, 5], "k": 3},
            {"nums": [5, 4, 3, 2, 1], "k": 3},
            {"nums": [4, 4, 4, 4], "k": 2},
            {"nums": [-5, -2, -8, -1, -3], "k": 2},
            {"nums": [10, -10, 10, -10], "k": 2},
            {"nums": [1, 3, 1, 2, 0, 5], "k": 3},
            {"nums": [i for i in range(25)], "k": 5},
            {"nums": [25 - i for i in range(25)], "k": 5},
            {"nums": [i % 7 for i in range(35)], "k": 6},
        ],
    },
    {
        "slug": "50-circular-array-loop-detection",
        "title": "Circular Array Loop Detection",
        "difficulty": "Medium",
        "subtopic": "Circular Queue",
        "companies": ["Google", "Amazon", "Meta"],
        "desc": (
            "An array of non-zero integers `nums` represents a circular array.\n\n"
            "Each `nums[i]` denotes the number of indices forward/backward you must jump from index `i`:\n"
            "- If `nums[i] > 0`, jump `nums[i]` steps forward.\n"
            "- If `nums[i] < 0`, jump `|nums[i]|` steps backward.\n\n"
            "Because the array is circular, jumping past the last element wraps around to the beginning, and jumping before the first element wraps to the end.\n\n"
            "A cycle in `nums` is a sequence of indices where:\n"
            "- The sequence starts and ends at the same index.\n"
            "- The sequence length is `k > 1`.\n"
            "- Every jump in the sequence is in the same direction (either all positive or all negative).\n\n"
            "Return `true` if there is a cycle in `nums`, or `false` otherwise."
        ),
        "cons": [
            "1 <= nums.length <= 5000",
            "-1000 <= nums[i] <= 1000",
            "nums[i] != 0"
        ],
        "hints": [
            "Use Floyd's Cycle-Finding Algorithm (slow and fast pointers) on the circular array.",
            "Ensure that every step in the cycle moves in the same direction and the cycle length is strictly greater than 1 (no self-loops where next_pos(i) == i)."
        ],
        "explanations": [
            "nums = [2, -1, 1, 2, 2]: cycle 0 -> 2 -> 3 -> 0 (all positive jumps, length 3) -> return true.",
            "nums = [-1, 2]: jumping -1 wraps to self, jumping 2 wraps to self, no cycle of length > 1 -> return false.",
            "nums = [-2, 1, -1, -2, -2]: cycle directions mixed -> return false."
        ],
        "time": "O(n)",
        "space": "O(1)",
        "kind": "function",
        "method": "circularArrayLoop",
        "params": [("nums", "int[]")],
        "ret": "boolean",
        "py": """        n = len(nums)
        def next_pos(i):
            return (i + nums[i]) % n

        for i in range(n):
            if nums[i] == 0:
                continue
            slow = i
            fast = next_pos(i)
            while nums[fast] * nums[i] > 0 and nums[next_pos(fast)] * nums[i] > 0:
                if slow == fast:
                    if slow == next_pos(slow):
                        break
                    return True
                slow = next_pos(slow)
                fast = next_pos(next_pos(fast))
            curr = i
            val = nums[i]
            while nums[curr] * val > 0:
                nxt = next_pos(curr)
                nums[curr] = 0
                curr = nxt
        return False""",
        "java": """        int n = nums.length;
        for (int i = 0; i < n; i++) {
            if (nums[i] == 0) continue;
            int slow = i;
            int fast = ((i + nums[i]) % n + n) % n;
            while (nums[fast] * nums[i] > 0 && nums[((fast + nums[fast]) % n + n) % n] * nums[i] > 0) {
                if (slow == fast) {
                    if (slow == ((slow + nums[slow]) % n + n) % n) break;
                    return true;
                }
                slow = ((slow + nums[slow]) % n + n) % n;
                fast = ((fast + nums[fast]) % n + n) % n;
                fast = ((fast + nums[fast]) % n + n) % n;
            }
            int curr = i;
            int val = nums[i];
            while (nums[curr] * val > 0) {
                int nxt = ((curr + nums[curr]) % n + n) % n;
                nums[curr] = 0;
                curr = nxt;
            }
        }
        return false;""",
        "visible": [
            {"nums": [2, -1, 1, 2, 2]},
            {"nums": [-1, 2]},
            {"nums": [-2, 1, -1, -2, -2]},
        ],
        "hidden": [
            {"nums": [1, 1, 1, 1]},
            {"nums": [1]},
            {"nums": [-1]},
            {"nums": [3, 1, 2]},
            {"nums": [1, 2, 3, 4, 5]},
            {"nums": [-2, -3, -9]},
            {"nums": [1, -1, 1, -1]},
            {"nums": [2, 2, 2, 2, 2, 4, 7]},
            {"nums": [-1, -2, -3, -4, -5]},
            {"nums": [1, 2]},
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

    print(f"Generated {len(TASKS)} queues-deques problems (31-50) in {BASE}")


if __name__ == "__main__":
    main()
