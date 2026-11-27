class Solution:
    def removeWithGreaterToRight(self, nums: List[int]) -> List[int]:
        st = []
        for x in nums:
            while st and st[-1] < x:
                st.pop()
            st.append(x)
        return st
