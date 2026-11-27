class Solution:
    def distanceToNextSmaller(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        st: List[int] = []
        for i, x in enumerate(nums):
            while st and nums[st[-1]] > x:
                idx = st.pop()
                res[idx] = i - idx
            st.append(i)
        return res
