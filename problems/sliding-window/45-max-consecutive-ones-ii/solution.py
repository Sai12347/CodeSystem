class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        left = 0
        zeros = 0
        best = 0
        for right, val in enumerate(nums):
            if val == 0:
                zeros += 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            cur = right - left + 1
            if cur > best:
                best = cur
        return best
