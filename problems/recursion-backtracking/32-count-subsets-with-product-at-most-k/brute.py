class Solution:
    def countSubsetsProductAtMostK(self, nums: List[int], k: int) -> int:
        n = len(nums)

        def dfs(idx: int, prod: int) -> int:
            if idx == n:
                return 1
            res = dfs(idx + 1, prod)
            np = prod * nums[idx]
            if np <= k:
                res += dfs(idx + 1, np)
            return res

        return dfs(0, 1) - 1
