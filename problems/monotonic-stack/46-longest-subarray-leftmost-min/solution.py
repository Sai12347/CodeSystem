class Solution:
    def longestLeftmostMin(self, nums: List[int]) -> int:
        n = len(nums)
        st: List[int] = []
        best = 1
        for i, x in enumerate(nums):
            while st and nums[st[-1]] > x:
                idx = st.pop()
                length = i - idx
                if length > best:
                    best = length
            st.append(i)
        for idx in st:
            length = n - idx
            if length > best:
                best = length
        return best
