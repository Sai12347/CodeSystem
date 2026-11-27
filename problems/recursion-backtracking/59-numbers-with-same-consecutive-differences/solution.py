class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        res: List[int] = []

        def dfs(rem: int, num: int) -> None:
            if rem == 0:
                res.append(num)
                return
            last = num % 10
            if last + k <= 9:
                dfs(rem - 1, num * 10 + last + k)
            if k > 0 and last - k >= 0:
                dfs(rem - 1, num * 10 + last - k)

        for d in range(1, 10):
            dfs(n - 1, d)
        return res
