class Solution:
    def countSizeKSubsets(self, nums: List[int], k: int, target: int) -> int:
        return sum(1 for comb in itertools.combinations(nums, k) if sum(comb) == target)
