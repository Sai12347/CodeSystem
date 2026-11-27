class Solution:
    def countDerangements(self, n: int) -> int:
        if n == 1:
            return 0
        if n == 2:
            return 1
        prev2, prev1 = 0, 1
        for i in range(3, n + 1):
            prev2, prev1 = prev1, (i - 1) * (prev1 + prev2)
        return prev1
