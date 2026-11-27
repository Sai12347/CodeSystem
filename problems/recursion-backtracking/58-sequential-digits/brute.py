class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        res = []

        def dfs(cur: int, last_digit: int) -> None:
            if cur > high:
                return
            if cur >= low:
                res.append(cur)
            if last_digit < 9:
                dfs(cur * 10 + last_digit + 1, last_digit + 1)

        for d in range(1, 10):
            dfs(d, d)
        res.sort()
        return res
