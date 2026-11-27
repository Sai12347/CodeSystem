class Solution:
    def maxVisibleDistance(self, heights: List[int]) -> int:
        ans = 1
        st = []
        for j, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                d = j - st.pop()
                if d > ans:
                    ans = d
            if st:
                d = j - st[-1]
                if d > ans:
                    ans = d
                if heights[st[-1]] == h:
                    st.pop()
            st.append(j)
        return ans
