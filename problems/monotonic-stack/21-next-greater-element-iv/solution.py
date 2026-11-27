class Solution:
    def secondGreaterElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        s1: List[int] = []
        s2: List[int] = []
        tmp: List[int] = []
        for i, x in enumerate(nums):
            while s2 and nums[s2[-1]] < x:
                res[s2.pop()] = x
            while s1 and nums[s1[-1]] < x:
                tmp.append(s1.pop())
            while tmp:
                s2.append(tmp.pop())
            s1.append(i)
        return res
