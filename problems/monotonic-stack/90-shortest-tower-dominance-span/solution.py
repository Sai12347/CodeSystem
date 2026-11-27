class Solution:
    def shortestDominanceSpan(self, heights: List[int]) -> List[int]:
        n = len(heights)
        left = [-1] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            if st:
                left[i] = st[-1]
            st.append(i)
        res = [0] * n
        st = []
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            right = st[-1] if st else n
            res[i] = right - left[i] - 1
            st.append(i)
        return res
