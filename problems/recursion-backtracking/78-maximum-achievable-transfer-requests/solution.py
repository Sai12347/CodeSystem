class Solution:
    def maximumRequests(self, n: int, requests: List[List[int]]) -> int:
        base = 0
        rem_reqs: list[list[int]] = []
        for u, v in requests:
            if u == v:
                base += 1
            else:
                rem_reqs.append([u, v])

        m = len(rem_reqs)
        delta = [0] * n
        best = 0

        def dfs(idx: int, chosen: int, abs_sum: int) -> None:
            nonlocal best
            left = m - idx
            if chosen + left <= best or abs_sum > 2 * left:
                return
            if idx == m:
                if abs_sum == 0 and chosen > best:
                    best = chosen
                return
            u, v = rem_reqs[idx]
            # Include request u -> v
            du, dv = delta[u], delta[v]
            new_abs = abs_sum - abs(du) - abs(dv) + abs(du - 1) + abs(dv + 1)
            delta[u] = du - 1
            delta[v] = dv + 1
            dfs(idx + 1, chosen + 1, new_abs)
            delta[u] = du
            delta[v] = dv
            # Skip request
            dfs(idx + 1, chosen, abs_sum)

        dfs(0, 0, 0)
        return base + best
