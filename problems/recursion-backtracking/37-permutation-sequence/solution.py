class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        digits = [str(i) for i in range(1, n + 1)]
        fact = 1
        for i in range(2, n):
            fact *= i
        k -= 1
        out: List[str] = []
        for rem in range(n - 1, -1, -1):
            idx = k // fact
            out.append(digits.pop(idx))
            k %= fact
            if rem > 0:
                fact //= rem
        return "".join(out)
