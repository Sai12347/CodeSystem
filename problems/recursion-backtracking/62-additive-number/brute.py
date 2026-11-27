class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        def dfs(idx: int, prev2: int, prev1: int, count: int) -> bool:
            if idx == n:
                return count >= 3
            for end in range(idx + 1, n + 1):
                if num[idx] == "0" and end - idx > 1:
                    break
                val = int(num[idx:end])
                if count < 2:
                    if dfs(end, prev1, val, count + 1):
                        return True
                else:
                    target = prev2 + prev1
                    if val == target:
                        if dfs(end, prev1, val, count + 1):
                            return True
                    elif val > target:
                        break
            return False

        return dfs(0, 0, 0, 0)
