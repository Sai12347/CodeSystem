class Solution:
    def slidingWindowMaxIndex(self, nums: List[int], k: int) -> List[int]:
        res = []
        for l in range(len(nums) - k + 1):
            best = l
            for j in range(l + 1, l + k):
                if nums[j] >= nums[best]:
                    best = j
            res.append(best)
        return res
