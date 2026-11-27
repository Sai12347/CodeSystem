class Solution:
    def runningKthSmallest(self, nums: List[int], k: int) -> List[int]:
        res = []
        for i in range(len(nums)):
            if i + 1 < k:
                res.append(-1)
            else:
                res.append(sorted(nums[: i + 1])[k - 1])
        return res
