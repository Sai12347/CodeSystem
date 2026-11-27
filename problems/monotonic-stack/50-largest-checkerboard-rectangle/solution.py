class Solution:
    def largestCheckerboardRectangle(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        h0 = [0] * n
        h1 = [0] * n
        best = 1

        def max_hist(heights: List[int]) -> int:
            st: List[int] = []
            res = 0
            for i in range(n + 1):
                cur = heights[i] if i < n else 0
                while st and heights[st[-1]] > cur:
                    h = heights[st.pop()]
                    left = st[-1] if st else -1
                    area = h * (i - left - 1)
                    if area > res:
                        res = area
                st.append(i)
            return res

        for r in range(m):
            row = matrix[r]
            for c in range(n):
                if (row[c] ^ ((r + c) & 1)) == 0:
                    h0[c] += 1
                    h1[c] = 0
                else:
                    h1[c] += 1
                    h0[c] = 0
            a0 = max_hist(h0)
            a1 = max_hist(h1)
            if a0 > best:
                best = a0
            if a1 > best:
                best = a1
        return best
