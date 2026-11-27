class Solution:
    def maxStrictlyLargerDistance(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 600:
            ans = 0
            for i in range(n):
                xi = nums[i]
                for j in range(n - 1, i + ans, -1):
                    if xi < nums[j]:
                        ans = j - i
                        break
            return ans
        # Independent O(n log n) sweep by value ascending
        order = sorted(range(n), key=lambda idx: nums[idx])
        ans = 0
        min_idx = n
        p = 0
        while p < n:
            q = p
            val = nums[order[p]]
            while q < n and nums[order[q]] == val:
                idx = order[q]
                if min_idx < idx and idx - min_idx > ans:
                    ans = idx - min_idx
                q += 1
            for k in range(p, q):
                if order[k] < min_idx:
                    min_idx = order[k]
            p = q
        return ans
