class Solution:
    def countAllowedPermutations(self, allowed: List[List[int]]) -> int:
        # Ryser's formula for the permanent of a 0/1 matrix (completely independent of bitmask DP)
        n = len(allowed)
        total = 0
        for mask in range(1, 1 << n):
            prod = 1
            for i in range(n):
                s = 0
                for j in range(n):
                    if (mask >> j) & 1:
                        s += allowed[i][j]
                prod *= s
                if prod == 0:
                    break
            if mask.bit_count() % 2 == 1:
                total -= prod
            else:
                total += prod
        return -total if n % 2 == 1 else total
