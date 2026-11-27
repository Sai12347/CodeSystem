class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        arr = sorted(nums)
        n = len(arr)
        ans = 0
        for i in range(n - 1):
            lo = bisect.bisect_left(arr, lower - arr[i], i + 1, n)
            hi = bisect.bisect_right(arr, upper - arr[i], i + 1, n)
            ans += hi - lo
        return ans
