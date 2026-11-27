class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        evens = [x for x in nums if x % 2 == 0]
        odds = [x for x in nums if x % 2 != 0]
        out = []
        for e, o in zip(evens, odds):
            out.append(e)
            out.append(o)
        return out
