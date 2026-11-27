class Solution:
    def kClosestElements(self, nums: List[int], k: int, target: int) -> List[int]:
        chosen = sorted(nums, key=lambda x: (abs(x - target), x))[:k]
        chosen.sort()
        return chosen
