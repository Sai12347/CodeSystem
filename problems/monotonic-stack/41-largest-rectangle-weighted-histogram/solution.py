class Solution:
    def largestWeightedRectangle(self, heights: List[int], widths: List[int]) -> int:
        n = len(heights)
        pref = [0] * (n + 1)
        for i, w in enumerate(widths):
            pref[i + 1] = pref[i] + w
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = heights[i] if i < n else 0
            while st and heights[st[-1]] >= cur:
                h = heights[st.pop()]
                l = st[-1] + 1 if st else 0
                area = h * (pref[i] - pref[l])
                if area > best:
                    best = area
            st.append(i)
        return best
