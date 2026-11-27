class Solution:
    def maxAfterRangeAdditions(self, n: int, updates: List[List[int]]) -> int:
        arr = [0] * n
        for l, r, val in updates:
            for i in range(l, r + 1):
                arr[i] += val
        return max(arr)
