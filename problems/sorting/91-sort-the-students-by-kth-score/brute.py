class Solution:
    def sortTheStudents(self, score: List[List[int]], k: int) -> List[List[int]]:
        rows = [list(r) for r in score]
        m = len(rows)
        for i in range(m):
            best = i
            for j in range(i + 1, m):
                if rows[j][k] > rows[best][k]:
                    best = j
            rows[i], rows[best] = rows[best], rows[i]
        return rows
