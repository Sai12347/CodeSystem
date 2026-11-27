class Solution:
    def specialArray(self, nums: List[int]) -> int:
        arr = sorted(nums)
        n = len(arr)
        lo, hi = 1, n
        while lo <= hi:
            mid = (lo + hi) // 2
            cnt = n - bisect.bisect_left(arr, mid)
            if cnt == mid:
                return mid
            if cnt > mid:
                lo = mid + 1
            else:
                hi = mid - 1
        return -1
