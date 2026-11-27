class Solution:
    def numWays(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)
        ones = s.count("1")
        if ones % 3 != 0:
            return 0
        if ones == 0:
            return ((n - 1) * (n - 2) // 2) % MOD
        target = ones // 3
        count = 0
        ways1 = 0
        ways2 = 0
        for ch in s:
            if ch == "1":
                count += 1
            if count == target:
                ways1 += 1
            elif count == 2 * target:
                ways2 += 1
        return (ways1 * ways2) % MOD
