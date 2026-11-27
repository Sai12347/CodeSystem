class Solution:
    def nextGreaterOrEqualRight(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        st: List[int] = []
        for i, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                res[st.pop()] = x
            st.append(i)
        return res
