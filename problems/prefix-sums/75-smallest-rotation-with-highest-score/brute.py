class Solution:
    def bestRotation(self, nums: List[int]) -> int:
        n = len(nums)
        best_score = -1
        best_k = 0
        for k in range(n):
            score = 0
            for j in range(n):
                if nums[(j + k) % n] <= j:
                    score += 1
            if score > best_score:
                best_score = score
                best_k = k
        return best_k
