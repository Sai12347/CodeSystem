class Solution:
    def checkPowersOfK(self, n: int, k: int) -> bool:
        powers = []
        p = 1
        while p <= n:
            powers.append(p)
            p *= k
        powers.reverse()
        m = len(powers)
        suf = [0] * (m + 1)
        for i in range(m - 1, -1, -1):
            suf[i] = suf[i + 1] + powers[i]

        def dfs(idx: int, rem: int) -> bool:
            if rem == 0:
                return True
            if idx == m or rem < 0 or rem > suf[idx]:
                return False
            if dfs(idx + 1, rem - powers[idx]):
                return True
            return dfs(idx + 1, rem)

        return dfs(0, n)
