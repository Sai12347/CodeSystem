class Solution:
    def maxSideLength(self, mat: List[List[int]], threshold: int) -> int:
        m, n = len(mat), len(mat[0])
        pref = [[0] * (n + 1) for _ in range(m + 1)]
        best = 0
        for i in range(1, m + 1):
            row = mat[i - 1]
            pi = pref[i]
            pi_prev = pref[i - 1]
            for j in range(1, n + 1):
                pi[j] = row[j - 1] + pi_prev[j] + pi[j - 1] - pi_prev[j - 1]
                cand = best + 1
                if i >= cand and j >= cand:
                    sq = pi[j] - pref[i - cand][j] - pi[j - cand] + pref[i - cand][j - cand]
                    if sq <= threshold:
                        best = cand
        return best
