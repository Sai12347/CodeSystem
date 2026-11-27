class Solution:
    def bestRotation(self, nums: List[int]) -> int:
        n = len(nums)
        bad = [0] * n
        for i, v in enumerate(nums):
            bad[(i - v + 1 + n) % n] -= 1
        best_score = -n
        best_k = 0
        cur = 0
        for k in range(n):
            cur += bad[k] + (1 if k > 0 else 0)
            if cur > best_score:
                best_score = cur
                best_k = k
        return best_k
