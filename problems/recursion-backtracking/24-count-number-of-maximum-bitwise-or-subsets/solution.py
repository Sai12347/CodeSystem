class Solution:
    def countMaxOrSubsets(self, nums: List[int]) -> int:
        n = len(nums)
        max_or = 0
        for x in nums:
            max_or |= x
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] | nums[i]

        def dfs(idx: int, cur: int) -> int:
            if cur == max_or:
                return 1 << (n - idx)
            if idx == n or (cur | suf[idx]) < max_or:
                return 0
            return dfs(idx + 1, cur | nums[idx]) + dfs(idx + 1, cur)

        return dfs(0, 0)
