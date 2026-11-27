class Solution:
    def longestRightmostMax(self, nums: List[int]) -> int:
        st: List[int] = []
        best = 1
        for r, x in enumerate(nums):
            while st and nums[st[-1]] <= x:
                st.pop()
            left = st[-1] if st else -1
            length = r - left
            if length > best:
                best = length
            st.append(r)
        return best
