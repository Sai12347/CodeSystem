class Solution:
    def subsetSumExists(self, nums: List[int], target: int) -> bool:
        dp = {0}
        for x in nums:
            dp |= {s + x for s in dp if s + x <= target}
            if target in dp:
                return True
        return target in dp
