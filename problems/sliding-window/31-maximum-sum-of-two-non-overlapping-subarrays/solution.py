class Solution:
    def maxSumTwoNoOverlap(self, nums: List[int], firstLen: int, secondLen: int) -> int:
        def best(L: int, M: int) -> int:
            sum_l = sum(nums[:L])
            sum_m = sum(nums[L : L + M])
            max_l = sum_l
            ans = max_l + sum_m
            for i in range(L + M, len(nums)):
                sum_l += nums[i - M] - nums[i - M - L]
                sum_m += nums[i] - nums[i - M]
                if sum_l > max_l:
                    max_l = sum_l
                if max_l + sum_m > ans:
                    ans = max_l + sum_m
            return ans

        return max(best(firstLen, secondLen), best(secondLen, firstLen))
