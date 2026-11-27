class Solution:
    def visibleTowers(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        st = []
        for i, h in enumerate(heights):
            while st and heights[st[-1]] < h:
                j = st.pop()
                res[i] += 1
                res[j] += 1
            if st:
                res[i] += 1
                res[st[-1]] += 1
            st.append(i)
        return res
