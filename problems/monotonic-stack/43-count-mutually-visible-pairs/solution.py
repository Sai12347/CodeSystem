class Solution:
    def countMutuallyVisiblePairs(self, heights: List[int]) -> int:
        st: List[int] = []
        ans = 0
        for h in heights:
            while st and st[-1] < h:
                st.pop()
                ans += 1
            if st:
                ans += 1
                if st[-1] == h:
                    st.pop()
            st.append(h)
        return ans
