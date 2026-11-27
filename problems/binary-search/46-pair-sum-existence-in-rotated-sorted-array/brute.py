class Solution:
    def hasPairWithSum(self, nums: List[int], target: int) -> bool:
        seen = set()
        for x in nums:
            if target - x in seen:
                return True
            seen.add(x)
        return False
