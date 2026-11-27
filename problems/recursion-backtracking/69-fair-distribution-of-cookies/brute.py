class Solution:
    def distributeCookies(self, cookies: List[int], k: int) -> int:
        n = len(cookies)
        size = 1 << n
        subset_sum = [0] * size
        for mask in range(1, size):
            lsb = mask & -mask
            subset_sum[mask] = subset_sum[mask ^ lsb] + cookies[lsb.bit_length() - 1]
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
