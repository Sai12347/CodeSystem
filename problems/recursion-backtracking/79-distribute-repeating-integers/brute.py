class Solution:
    def canDistribute(self, nums: List[int], quantity: List[int]) -> bool:
        counts = list(Counter(nums).values())
        m = len(quantity)
        full = (1 << m) - 1
        sub_sum = [0] * (1 << m)
        for mask in range(1, 1 << m):
            lsb = mask & -mask
            sub_sum[mask] = sub_sum[mask ^ lsb] + quantity[lsb.bit_length() - 1]
        dp = [False] * (1 << m)
        dp[0] = True
        for c in counts:
            ndp = dp[:]
            for mask in range(1 << m):
                if not dp[mask]:
                    continue
                rem = full ^ mask
                sub = rem
                while sub:
                    if sub_sum[sub] <= c:
                        ndp[mask | sub] = True
                    sub = (sub - 1) & rem
            dp = ndp
            if dp[full]:
                return True
        return dp[full]
