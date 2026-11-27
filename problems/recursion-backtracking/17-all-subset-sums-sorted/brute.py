class Solution:
    def subsetSumsSorted(self, nums: List[int]) -> List[int]:
        sums: List[int] = []

        def dfs(idx: int, cur: int) -> None:
            if idx == len(nums):
                sums.append(cur)
                return
            dfs(idx + 1, cur)
            dfs(idx + 1, cur + nums[idx])

        dfs(0, 0)
        sums.sort()
        return sums
