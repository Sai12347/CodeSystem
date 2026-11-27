class Solution:
    def countPivotCandidates(self, nums: List[int]) -> int:
        n = len(nums)
        count = 0
        for i in range(n):
            if all(nums[j] < nums[i] for j in range(i)) and all(nums[j] > nums[i] for j in range(i + 1, n)):
                count += 1
        return count
