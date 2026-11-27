class Solution:
    def maxRectanglePerimeter(self, heights: List[int]) -> int:
        n = len(heights)
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = heights[i] if i < n else 0
            while st and heights[st[-1]] >= cur:
                h = heights[st.pop()]
                w = i if not st else i - st[-1] - 1
                perim = 2 * (h + w)
                if perim > best:
                    best = perim
            st.append(i)
        return best
