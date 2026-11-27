class Solution:
    def countUniqueSorted(self, nums: List[int]) -> int:
        if not nums:
            return 0
        count = 1
        slow = 0
        for fast in range(1, len(nums)):
            if nums[fast] != nums[slow]:
                count += 1
                slow = fast
        return count
