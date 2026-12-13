class Solution:
    def findFloor(self, nums: List[int], target: int) -> int:
        best = None
        for x in nums:
            if x <= target and (best is None or x > best):
                best = x
        return -1 if best is None else best
