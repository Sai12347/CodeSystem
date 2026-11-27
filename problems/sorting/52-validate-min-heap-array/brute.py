class Solution:
    def isMinHeap(self, nums: List[int]) -> bool:
        for j in range(1, len(nums)):
            if nums[(j - 1) // 2] > nums[j]:
                return False
        return True
