class Solution:
    def minSwapsPermutation(self, nums: List[int]) -> int:
        arr = list(nums)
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
