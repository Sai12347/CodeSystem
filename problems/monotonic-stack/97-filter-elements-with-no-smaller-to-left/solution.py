class Solution:
    def keepNoSmallerToLeft(self, nums: List[int]) -> List[int]:
        st = []
        for x in nums:
            if not st or x <= st[-1]:
                st.append(x)
        return st
