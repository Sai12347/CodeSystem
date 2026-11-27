class Solution:
    def largestRectangleMinWidth(self, heights: List[int], minWidth: int) -> int:
        n = len(heights)
        if n < minWidth:
            return 0
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = heights[i] if i < n else 0
            while st and heights[st[-1]] >= cur:
                h = heights[st.pop()]
                w = i if not st else i - st[-1] - 1
                if w >= minWidth:
                    area = h * w
                    if area > best:
                        best = area
            st.append(i)
        return best
