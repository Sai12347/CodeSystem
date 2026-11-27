class Solution:
    def peakIndexInMountainArray(self, arr: List[int]) -> int:
        best = 0
        for i in range(1, len(arr)):
            if arr[i] > arr[best]:
                best = i
        return best
