class Solution:
    def minimumSubarrayLength(self, nums: List[int], k: int) -> int:
        n = len(nums)
        zero_count = [0] * 30
        best = n + 1
        left = 0

        def current_and() -> int:
            val = 0
            for b in range(30):
                if zero_count[b] == 0:
                    val |= 1 << b
            return val

        for right, x in enumerate(nums):
            for b in range(30):
                if ((x >> b) & 1) == 0:
                    zero_count[b] += 1
            while left <= right and current_and() <= k:
                cur = right - left + 1
                if cur < best:
                    best = cur
                y = nums[left]
                for b in range(30):
                    if ((y >> b) & 1) == 0:
                        zero_count[b] -= 1
                left += 1
        return best if best <= n else -1
