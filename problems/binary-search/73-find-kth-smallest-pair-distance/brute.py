class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        diffs = []
        n = len(nums)
        for i in range(n):
            for j in range(i + 1, n):
                diffs.append(abs(nums[i] - nums[j]))
        diffs.sort()
        return diffs[k - 1]
