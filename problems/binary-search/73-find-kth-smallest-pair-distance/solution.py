class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        arr = sorted(nums)
        n = len(arr)
        lo, hi = 0, arr[-1] - arr[0]
        while lo < hi:
            mid = (lo + hi) // 2
            cnt = 0
            left = 0
            for right in range(n):
                while arr[right] - arr[left] > mid:
                    left += 1
                cnt += right - left
            if cnt >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
