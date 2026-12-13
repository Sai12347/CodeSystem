class Solution:
    def missingElement(self, nums: List[int], k: int) -> int:
        rem = k
        for i in range(1, len(nums)):
            gap = nums[i] - nums[i - 1] - 1
            if rem <= gap:
                return nums[i - 1] + rem
            rem -= gap
        return nums[-1] + rem
