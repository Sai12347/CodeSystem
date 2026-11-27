class Solution:
    def verifyPreorder(self, preorder: List[int]) -> bool:
        st: List[int] = []
        low = -(10**18)
        for x in preorder:
            if x < low:
                return False
            while st and x > st[-1]:
                low = st.pop()
            st.append(x)
        return True
