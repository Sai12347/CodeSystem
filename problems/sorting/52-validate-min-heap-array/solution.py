class Solution:
    def isMinHeap(self, nums: List[int]) -> bool:
        n = len(nums)
        for i in range(n // 2):
            left = 2 * i + 1
            right = left + 1
            if nums[i] > nums[left]:
                return False
            if right < n and nums[i] > nums[right]:
                return False
        return True
