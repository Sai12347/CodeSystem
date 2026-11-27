class Solution:
    def distanceToPreviousGreater(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        st: List[int] = []
        for i, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                st.pop()
            if st:
                res[i] = i - st[-1]
            st.append(i)
        return res
