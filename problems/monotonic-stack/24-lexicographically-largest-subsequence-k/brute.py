class Solution:
    def largestSubsequence(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        res = []
        start = 0
        for pos in range(k):
            end = n - (k - pos)
            best_idx = start
            best_val = nums[start]
            for i in range(start + 1, end + 1):
                if nums[i] > best_val:
                    best_val = nums[i]
                    best_idx = i
            res.append(best_val)
            start = best_idx + 1
        return res
