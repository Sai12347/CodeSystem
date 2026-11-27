class Solution:
    def applyArithmeticUpdates(self, n: int, updates: List[List[int]]) -> List[int]:
        ans = [0] * n
        for l, r, first, step in updates:
            for i in range(l, r + 1):
                ans[i] += first + (i - l) * step
        return ans
