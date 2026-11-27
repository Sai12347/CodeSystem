class Solution:
    def minSwapsPermutation(self, nums: List[int]) -> int:
        n = len(nums)
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or nums[i] == i:
                continue
            cycle_len = 0
            cur = i
            while not visited[cur]:
                visited[cur] = True
                cur = nums[cur]
                cycle_len += 1
            swaps += cycle_len - 1
        return swaps
