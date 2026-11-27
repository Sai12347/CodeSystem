class Solution:
    def maxCompatibilitySum(self, students: List[List[int]], mentors: List[List[int]]) -> int:
        m = len(students)
        n = len(students[0])
        compat = [
            [sum(1 for k in range(n) if students[i][k] == mentors[j][k]) for j in range(m)]
            for i in range(m)
        ]

        @lru_cache(maxsize=None)
        def dfs(idx: int, mask: int) -> int:
            if idx == m:
                return 0
            best = 0
            for j in range(m):
                if not ((mask >> j) & 1):
                    val = compat[idx][j] + dfs(idx + 1, mask | (1 << j))
                    if val > best:
                        best = val
            return best

        return dfs(0, 0)
