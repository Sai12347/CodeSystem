class Solution:
    def maximumGood(self, statements: List[List[int]]) -> int:
        n = len(statements)
        best = 0
        for mask in range(1 << n):
            cnt = mask.bit_count()
            if cnt <= best:
                continue
            ok = True
            for i in range(n):
                if (mask >> i) & 1:
                    row = statements[i]
                    for j in range(n):
                        if row[j] != 2 and row[j] != ((mask >> j) & 1):
                            ok = False
                            break
                    if not ok:
                        break
            if ok:
                best = cnt
        return best
