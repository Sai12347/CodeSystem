class Solution:
    def largestRectangleWithCap(self, heights: List[int], maxHeight: int) -> int:
        n = len(heights)
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = min(heights[i], maxHeight) if i < n else 0
            while st and min(heights[st[-1]], maxHeight) > cur:
                h = min(heights[st.pop()], maxHeight)
                left = st[-1] if st else -1
                area = h * (i - left - 1)
                if area > best:
                    best = area
            st.append(i)
        return best
