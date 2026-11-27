class Solution:
    def splitString(self, s: str) -> bool:
        n = len(s)

        def dfs(idx: int, target: int) -> bool:
            if idx == n:
                return True
            if target < 0:
                return False
            val = 0
            for j in range(idx, n):
                val = val * 10 + (ord(s[j]) - 48)
                if val == target and dfs(j + 1, target - 1):
                    return True
                if val > target:
                    break
            return False

        first = 0
        for i in range(n - 1):
            first = first * 10 + (ord(s[i]) - 48)
            if dfs(i + 1, first - 1):
                return True
        return False
