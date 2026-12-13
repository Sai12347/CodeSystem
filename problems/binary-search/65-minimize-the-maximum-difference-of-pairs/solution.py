class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        if p == 0:
            return 0
        arr = sorted(nums)
        n = len(arr)
        lo, hi = 0, arr[-1] - arr[0]
        while lo < hi:
            mid = (lo + hi) // 2
            pairs = 0
            i = 0
            while i + 1 < n:
                if arr[i + 1] - arr[i] <= mid:
                    pairs += 1
                    i += 2
                else:
                    i += 1
            if pairs >= p:
                hi = mid
            else:
                lo = mid + 1
        return lo
