class Solution:
    def numSubarrayBoundedMax(self, nums: List[int], left: int, right: int) -> int:
        ans = 0
        last_bad = -1
        last_valid = -1
        for i, x in enumerate(nums):
            if x > right:
                last_bad = i
            elif x >= left:
                last_valid = i
            if last_valid > last_bad:
                ans += last_valid - last_bad
        return ans
