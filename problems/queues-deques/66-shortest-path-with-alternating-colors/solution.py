class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        from collections import deque, defaultdict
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
        return ans
