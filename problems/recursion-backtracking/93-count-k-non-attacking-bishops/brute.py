class Solution:
    def countBishops(self, n: int, k: int) -> int:
        if k == 0:
            return 1
        if k > 2 * n - 1:
            return 0

        def count_diags(parity: int, target: int) -> int:
            diags = []
            for d in range(parity, 2 * n - 1, 2):
                sq = []
                for r in range(n):
                    c = d - r
                    if 0 <= c < n:
                        sq.append(r - c + n)
                diags.append(sq)
            m = len(diags)

            def bt(idx: int, left: int, used_anti: int) -> int:
                if left == 0:
                    return 1
                if idx == m or m - idx < left:
                    return 0
                res = bt(idx + 1, left, used_anti)
                for a in diags[idx]:
                    bit = 1 << a
                    if not (used_anti & bit):
                        res += bt(idx + 1, left - 1, used_anti | bit)
                return res

            return bt(0, target, 0)

        ans = 0
        for j in range(k + 1):
            w1 = count_diags(0, j)
            if w1:
                ans += w1 * count_diags(1, k - j)
        return ans
