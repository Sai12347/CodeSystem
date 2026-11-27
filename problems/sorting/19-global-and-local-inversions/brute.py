class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        n = len(nums)
        glob = 0
        loc = 0
        for i in range(n):
            if i + 1 < n and nums[i] > nums[i + 1]:
                loc += 1
            for j in range(i + 1, n):
                if nums[i] > nums[j]:
                    glob += 1
        return glob == loc
