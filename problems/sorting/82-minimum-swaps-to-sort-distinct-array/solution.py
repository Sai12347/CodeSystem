class Solution:
    def minSwapsDistinct(self, nums: List[int]) -> int:
        n = len(nums)
        order = sorted(range(n), key=lambda i: nums[i])
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or order[i] == i:
                continue
            cycle_len = 0
            cur = i
            while not visited[cur]:
                visited[cur] = True
                cur = order[cur]
                cycle_len += 1
            swaps += cycle_len - 1
        return swaps
