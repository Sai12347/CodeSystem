class Solution:
    def twoSumLessThanK(self, nums: List[int], k: int) -> int:
        nums.sort()
        left, right = 0, len(nums) - 1
        best = -1
        while left < right:
            s = nums[left] + nums[right]
            if s < k:
                if s > best:
                    best = s
                left += 1
            else:
                right -= 1
        return best
