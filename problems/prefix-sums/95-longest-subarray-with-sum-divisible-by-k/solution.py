class Solution:
    def longestSubarrayDivByK(self, nums: List[int], k: int) -> int:
        first = {0: -1}
        rem = 0
        ans = 0
        for i, x in enumerate(nums):
            rem = (rem + x) % k
            if rem in first:
                length = i - first[rem]
                if length > ans:
                    ans = length
            else:
                first[rem] = i
        return ans
