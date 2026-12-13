class Solution:
    def hasPairWithSum(self, nums: List[int], target: int) -> bool:
        n = len(nums)
        if n < 2:
            return False
        lo, hi = 0, n - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1
            else:
                hi = mid
        left = lo
        right = (lo - 1) % n
        while left != right:
            s = nums[left] + nums[right]
            if s == target:
                return True
            if s < target:
                left = (left + 1) % n
            else:
                right = (right - 1) % n
        return False
