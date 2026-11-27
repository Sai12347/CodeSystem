class Solution:
    def largestSquareArea(self, heights: List[int]) -> int:
        n = len(heights)
        st: List[int] = []
        best_side = 0
        for i in range(n + 1):
            cur = heights[i] if i < n else 0
            while st and heights[st[-1]] >= cur:
                h = heights[st.pop()]
                w = i if not st else i - st[-1] - 1
                side = h if h < w else w
                if side > best_side:
                    best_side = side
            st.append(i)
        return best_side * best_side
