class Solution:
    def countSteppingNumbers(self, low: int, high: int) -> List[int]:
        if high - low <= 50000:
            ans = []
            for x in range(low, high + 1):
                s = str(x)
                if all(abs(ord(s[i]) - ord(s[i + 1])) == 1 for i in range(len(s) - 1)):
                    ans.append(x)
            return ans
        ans = []
        if low == 0:
            ans.append(0)

        def dfs(cur: int) -> None:
            if cur > high:
                return
            if cur >= low:
                ans.append(cur)
            d = cur % 10
            if d > 0:
                dfs(cur * 10 + d - 1)
            if d < 9:
                dfs(cur * 10 + d + 1)

        for start in range(1, 10):
            dfs(start)
        ans.sort()
        return ans
