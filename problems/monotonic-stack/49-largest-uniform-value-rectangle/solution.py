class Solution:
    def largestUniformRectangle(self, matrix: List[List[int]]) -> int:
        m = len(matrix)
        n = len(matrix[0])
        heights = [0] * n
        best = 1
        for r in range(m):
            row = matrix[r]
            prev_row = matrix[r - 1] if r > 0 else None
            for c in range(n):
                if prev_row is not None and row[c] == prev_row[c]:
                    heights[c] += 1
                else:
                    heights[c] = 1
            c = 0
            while c < n:
                seg_l = c
                val = row[c]
                while c < n and row[c] == val:
                    c += 1
                seg_r = c
                st: List[int] = []
                for idx in range(seg_l, seg_r + 1):
                    cur_h = heights[idx] if idx < seg_r else 0
                    while st and heights[st[-1]] > cur_h:
                        h = heights[st.pop()]
                        left_bound = st[-1] if st else seg_l - 1
                        area = h * (idx - left_bound - 1)
                        if area > best:
                            best = area
                    st.append(idx)
        return best
