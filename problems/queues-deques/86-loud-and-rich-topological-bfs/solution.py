class Solution:
    def loudAndRich(self, richer: List[List[int]], quiet: List[int]) -> List[int]:
        from collections import deque, defaultdict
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
        return ans
