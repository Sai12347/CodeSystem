class Solution:
    def countDerangements(self, n: int) -> int:
        fn = math.factorial(n)
        return sum((fn // math.factorial(k)) * (-1 if k & 1 else 1) for k in range(n + 1))
