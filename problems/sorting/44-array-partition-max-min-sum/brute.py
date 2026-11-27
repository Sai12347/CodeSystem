class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 12:
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def dp(mask: int) -> int:
                if mask == 0:
                    return 0
                first = (mask & -mask).bit_length() - 1
                rem = mask ^ (1 << first)
                best = -10**18
                for j in range(first + 1, n):
                    if rem & (1 << j):
                        val = min(nums[first], nums[j]) + dp(rem ^ (1 << j))
                        if val > best:
                            best = val
                return best

            return dp((1 << n) - 1)
        # Repeatedly remove the two largest elements (O(n^2))
        rem = list(nums)
        total = 0
        while rem:
            m1 = max(rem)
            rem.remove(m1)
            m2 = max(rem)
            rem.remove(m2)
            total += m2
        return total
