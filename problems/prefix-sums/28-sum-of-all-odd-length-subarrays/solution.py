class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        total = 0
        for i, x in enumerate(arr):
            count = ((i + 1) * (n - i) + 1) // 2
            total += x * count
        return total
