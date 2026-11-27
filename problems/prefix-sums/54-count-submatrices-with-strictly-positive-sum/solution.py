class Solution:
    def countPositiveSumSubmatrices(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count_pairs(arr: list[int], tmp: list[int], lo: int, hi: int) -> int:
            if lo >= hi:
                return 0
            mid = (lo + hi) // 2
            cnt = count_pairs(arr, tmp, lo, mid) + count_pairs(arr, tmp, mid + 1, hi)
            i, j, k = lo, mid + 1, lo
            while i <= mid and j <= hi:
                if arr[i] < arr[j]:
                    cnt += hi - j + 1
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= hi:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[lo : hi + 1] = tmp[lo : hi + 1]
            return cnt

        total = 0
        tmp = [0] * (n + 1)
        for r1 in range(m):
            col = [0] * n
            for r2 in range(r1, m):
                row = grid[r2]
                pref = [0] * (n + 1)
                for c in range(n):
                    col[c] += row[c]
                    pref[c + 1] = pref[c] + col[c]
                total += count_pairs(pref, tmp, 0, n)
        return total
