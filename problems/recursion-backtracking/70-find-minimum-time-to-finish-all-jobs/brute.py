class Solution:
    def minimumTimeRequired(self, jobs: List[int], k: int) -> int:
        n = len(jobs)
        if n <= 10:
            size = 1 << n
            subset_sum = [0] * size
            for mask in range(1, size):
                lsb = mask & -mask
                subset_sum[mask] = subset_sum[mask ^ lsb] + jobs[lsb.bit_length() - 1]
            INF = 10**18
            dp = list(subset_sum)
            for _ in range(2, k + 1):
                ndp = [INF] * size
                for mask in range(size):
                    sub = mask
                    best = dp[mask]
                    while sub:
                        cand = dp[mask ^ sub]
                        if subset_sum[sub] > cand:
                            cand = subset_sum[sub]
                        if cand < best:
                            best = cand
                        sub = (sub - 1) & mask
                    ndp[mask] = best
                dp = ndp
            return dp[size - 1]
        # Independent direct branch-and-bound DFS (no binary search) for n = 11..12
        arr = sorted(jobs, reverse=True)
        # Seed upper bound with greedy LPT assignment
        init_loads = [0] * k
        for x in arr:
            w = min(range(k), key=lambda i: init_loads[i])
            init_loads[w] += x
        best = [max(init_loads)]
        loads = [0] * k

        def dfs(idx: int, cur_max: int) -> None:
            if cur_max >= best[0]:
                return
            if idx == n:
                best[0] = cur_max
                return
            seen = set()
            x = arr[idx]
            for w in range(k):
                if loads[w] in seen:
                    continue
                seen.add(loads[w])
                if loads[w] + x >= best[0]:
                    continue
                loads[w] += x
                dfs(idx + 1, cur_max if cur_max >= loads[w] else loads[w])
                loads[w] -= x
                if loads[w] == 0:
                    break

        dfs(0, 0)
        return best[0]
