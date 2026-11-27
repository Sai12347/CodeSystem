class Solution:
    def countTargetInRotated(self, nums: List[int], target: int) -> int:
        return sum(1 for x in nums if x == target)
