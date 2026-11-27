class Solution:
    def minJumps(self, arr: List[int]) -> int:
        from collections import deque, defaultdict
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
        return -1
