class Solution:
    def maxRunTime(self, n: int, batteries: List[int]) -> int:
        arr = sorted(batteries)
        total = sum(arr)
        rem = n
        while arr[-1] > total // rem:
            total -= arr.pop()
            rem -= 1
        return total // rem
