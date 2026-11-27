class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        n = len(nums)
        max_or = 0
        for x in nums:
            max_or |= x

        def dfs(idx: int, cur: int) -> int:
            if idx == n:
                return 1 if cur == max_or else 0
            return dfs(idx + 1, cur | nums[idx]) + dfs(idx + 1, cur)

        return dfs(0, 0)
