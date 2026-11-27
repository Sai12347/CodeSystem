class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        def mv(x):
            return int("".join(str(mapping[int(c)]) for c in str(x)))
        return sorted(nums, key=mv)
