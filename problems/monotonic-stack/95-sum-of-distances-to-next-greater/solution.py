class Solution:
    def sumNextGreaterDistances(self, nums: List[int]) -> int:
        ans = 0
        st = []
        for j, x in enumerate(nums):
            while st and nums[st[-1]] < x:
                ans += j - st.pop()
            st.append(j)
        return ans
