class Solution:
    def numSubarraysWithSum(self, nums: List[int], goal: int) -> int:
        def at_most(target: int) -> int:
            if target < 0:
                return 0
            left = 0
            cur = 0
            total = 0
            for right, val in enumerate(nums):
                cur += val
                while cur > target:
                    cur -= nums[left]
                    left += 1
                total += right - left + 1
            return total

        return at_most(goal) - at_most(goal - 1)
