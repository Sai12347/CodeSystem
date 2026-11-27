class Solution:
    def maximumGood(self, statements: List[List[int]]) -> int:
        n = len(statements)
        must_good = [0] * n
        must_bad = [0] * n
        for i in range(n):
            mg = 0
            mb = 0
            for j in range(n):
                if statements[i][j] == 1:
                    mg |= 1 << j
                elif statements[i][j] == 0:
                    mb |= 1 << j
            must_good[i] = mg
            must_bad[i] = mb

        best = 0

        def dfs(idx: int, cur_good: int, good_mask: int, bad_mask: int, req_good: int, req_bad: int) -> None:
            nonlocal best
            if cur_good + (n - idx) <= best:
                return
            if idx == n:
                best = cur_good
                return
            bit = 1 << idx
            # Branch 1: try assigning idx as good
            if not (req_bad & bit):
                ng = good_mask | bit
                nrg = req_good | must_good[idx]
                nrb = req_bad | must_bad[idx]
                if (nrg & nrb) == 0 and (nrg & bad_mask) == 0 and (nrb & ng) == 0:
                    dfs(idx + 1, cur_good + 1, ng, bad_mask, nrg, nrb)
            # Branch 2: try assigning idx as bad
            if not (req_good & bit):
                dfs(idx + 1, cur_good, good_mask, bad_mask | bit, req_good, req_bad)

        dfs(0, 0, 0, 0, 0, 0)
        return best
