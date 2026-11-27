class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        even_idx, odd_idx = 0, 1
        for x in nums:
            if (x & 1) == 0:
                res[even_idx] = x
                even_idx += 2
            else:
                res[odd_idx] = x
                odd_idx += 2
        return res
