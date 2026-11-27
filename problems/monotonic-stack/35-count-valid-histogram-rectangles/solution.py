class Solution:
    def countHistogramRectangles(self, heights: List[int]) -> int:
        n = len(heights)
        dp = [0] * n
        st: List[int] = []
        ans = 0
        for i, h in enumerate(heights):
            while st and heights[st[-1]] >= h:
                st.pop()
            p = st[-1] if st else -1
            prev_dp = dp[p] if p >= 0 else 0
            dp[i] = prev_dp + (i - p) * (h * (h + 1) // 2)
            ans += dp[i]
            st.append(i)
        return ans
