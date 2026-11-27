class Solution:
    def maxCoins(self, piles: List[int]) -> int:
        s = sorted(piles)
        n = len(s) // 3
        return sum(s[n::2])
