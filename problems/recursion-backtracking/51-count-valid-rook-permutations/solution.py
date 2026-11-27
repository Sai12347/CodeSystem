class Solution:
    def countAllowedPermutations(self, allowed: List[List[int]]) -> int:
        n = len(allowed)
        row_masks = [0] * n
        for i in range(n):
            m = 0
            for j in range(n):
                if allowed[i][j] == 1:
                    m |= 1 << j
            row_masks[i] = m
        size = 1 << n
        dp = [0] * size
        dp[0] = 1
        for mask in range(size - 1):
            ways = dp[mask]
            if ways == 0:
                continue
            row = mask.bit_count()
            avail = row_masks[row] & ~mask
            while avail:
                lsb = avail & -avail
                dp[mask | lsb] += ways
                avail ^= lsb
        return dp[size - 1]
