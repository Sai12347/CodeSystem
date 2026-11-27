class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        nums.sort()
        n = len(nums)
        left = 0
        right = 1
        count = 0
        while left < n and right < n:
            if right <= left:
                right = left + 1
                continue
            diff = nums[right] - nums[left]
            if diff < k:
                right += 1
            elif diff > k:
                left += 1
            else:
                count += 1
                left += 1
                while left < n and nums[left] == nums[left - 1]:
                    left += 1
        return count
