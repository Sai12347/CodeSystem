class Solution:
    def countSubarraysRightmostMax(self, nums: List[int]) -> int:
        st: List[int] = []
        ans = 0
        for r, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                st.pop()
            left = st[-1] if st else -1
            ans += r - left
            st.append(r)
        return ans
