class Solution:
    def minSwapsDistinct(self, nums: List[int]) -> int:
        rank = {v: i for i, v in enumerate(sorted(nums))}
        arr = [rank[v] for v in nums]
        pos = [0] * len(arr)
        for i, v in enumerate(arr):
            pos[v] = i
        swaps = 0
        for i in range(len(arr)):
            if arr[i] != i:
                j = pos[i]
                pos[arr[i]] = j
                pos[i] = i
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
        return swaps
