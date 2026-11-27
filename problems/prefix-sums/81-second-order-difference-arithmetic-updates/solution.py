class Solution:
    def applyArithmeticUpdates(self, n: int, updates: List[List[int]]) -> List[int]:
        d2 = [0] * (n + 2)
        for l, r, first, step in updates:
            last = first + (r - l) * step
            d2[l] += first
            d2[l + 1] += step - first
            d2[r + 1] -= last + step
            d2[r + 2] += last
        ans = [0] * n
        cur1 = 0
        cur2 = 0
        for i in range(n):
            cur1 += d2[i]
            cur2 += cur1
            ans[i] = cur2
        return ans
