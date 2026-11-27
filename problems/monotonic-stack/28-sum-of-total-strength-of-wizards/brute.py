class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(strength)
        ans = 0
        for i in range(n):
            mn = strength[i]
            s = 0
            for j in range(i, n):
                v = strength[j]
                if v < mn:
                    mn = v
                s = (s + v) % MOD
                ans = (ans + mn * s) % MOD
        return ans
