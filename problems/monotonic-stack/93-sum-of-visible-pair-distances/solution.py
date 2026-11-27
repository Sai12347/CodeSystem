class Solution:
    def sumVisiblePairDistances(self, heights: List[int]) -> int:
        ans = 0
        st = []
        for j, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                ans += j - st.pop()
            if st:
                ans += j - st[-1]
                if heights[st[-1]] == h:
                    st.pop()
            st.append(j)
        return ans
