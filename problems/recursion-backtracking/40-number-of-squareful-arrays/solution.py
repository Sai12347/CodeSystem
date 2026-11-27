class Solution:
    def numSquarefulPerms(self, nums: List[int]) -> int:
        n = len(nums)
        freq = Counter(nums)
        uniq = list(freq.keys())
        adj: dict[int, List[int]] = {u: [] for u in uniq}
        for u in uniq:
            for v in uniq:
                r = math.isqrt(u + v)
                if r * r == u + v:
                    adj[u].append(v)

        def dfs(last: int, left: int) -> int:
            if left == 0:
                return 1
            total = 0
            for nxt in adj[last]:
                if freq[nxt] > 0:
                    freq[nxt] -= 1
                    total += dfs(nxt, left - 1)
                    freq[nxt] += 1
            return total

        ans = 0
        for u in uniq:
            freq[u] -= 1
            ans += dfs(u, n - 1)
            freq[u] += 1
        return ans
