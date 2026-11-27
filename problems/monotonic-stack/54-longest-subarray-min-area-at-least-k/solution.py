class Solution:
    def longestSubarrayMinArea(self, heights: List[int], target: int) -> int:
        n = len(heights)
        left = [-1] * n
        st: List[int] = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            left[i] = st[-1] if st else -1
            st.append(i)

        best = 0
        st.clear()
        for i in range(n - 1, -1, -1):
            h = heights[i]
            while st and heights[st[-1]] >= h:
                st.pop()
            right = st[-1] if st else n
            width = right - left[i] - 1
            if h * width >= target and width > best:
                best = width
            st.append(i)
        return best
