class Solution:
    def maxSumOfThreeSubarrays(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        m = n - k + 1
        w = [0] * m
        cur = sum(nums[:k])
        w[0] = cur
        for i in range(k, n):
            cur += nums[i] - nums[i - k]
            w[i - k + 1] = cur

        left = [0] * m
        best_idx = 0
        for i in range(m):
            if w[i] > w[best_idx]:
                best_idx = i
            left[i] = best_idx

        right = [0] * m
        best_idx = m - 1
        for i in range(m - 1, -1, -1):
            if w[i] >= w[best_idx]:
                best_idx = i
            right[i] = best_idx

        best_sum = -1
        ans = [0, k, 2 * k]
        for j in range(k, m - k):
            l = left[j - k]
            r = right[j + k]
            total = w[l] + w[j] + w[r]
            if total > best_sum:
                best_sum = total
                ans = [l, j, r]
        return ans
