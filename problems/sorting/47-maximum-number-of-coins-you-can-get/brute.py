class Solution:
    def maxCoins(self, piles: List[int]) -> int:
        rem = list(piles)
        total = 0
        while rem:
            m1 = max(rem)
            rem.remove(m1)
            m2 = max(rem)
            rem.remove(m2)
            lo = min(rem)
            rem.remove(lo)
            total += m2
        return total
