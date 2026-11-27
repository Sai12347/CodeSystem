class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        unique = sorted(set(nums))
        m = len(unique)
        best_keep = 0
        right = 0
        for left in range(m):
            limit = unique[left] + n - 1
            while right < m and unique[right] <= limit:
                right += 1
            keep = right - left
            if keep > best_keep:
                best_keep = keep
        return n - best_keep
