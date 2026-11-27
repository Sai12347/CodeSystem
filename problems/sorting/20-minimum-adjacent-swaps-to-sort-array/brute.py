class Solution:
    def minAdjacentSwaps(self, nums: List[int]) -> int:
        arr = list(nums)
        swaps = 0
        for i in range(1, len(arr)):
            j = i
            while j > 0 and arr[j - 1] > arr[j]:
                arr[j - 1], arr[j] = arr[j], arr[j - 1]
                swaps += 1
                j -= 1
        return swaps
