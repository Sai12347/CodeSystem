class Solution:
    def totalNQueens(self, n: int) -> int:
        cols: set[int] = set()
        d1: set[int] = set()
        d2: set[int] = set()

        def bt(r: int) -> int:
            if r == n:
                return 1
            total = 0
            for c in range(n):
                if c not in cols and (r - c) not in d1 and (r + c) not in d2:
                    cols.add(c)
                    d1.add(r - c)
                    d2.add(r + c)
                    total += bt(r + 1)
                    cols.remove(c)
                    d1.remove(r - c)
                    d2.remove(r + c)
            return total

        return bt(0)
