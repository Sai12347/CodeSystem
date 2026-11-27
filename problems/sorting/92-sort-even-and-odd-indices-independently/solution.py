class Solution:
    def sortEvenOdd(self, nums: List[int]) -> List[int]:
        res = list(nums)
        res[0::2] = sorted(res[0::2])
        res[1::2] = sorted(res[1::2], reverse=True)
        return res
