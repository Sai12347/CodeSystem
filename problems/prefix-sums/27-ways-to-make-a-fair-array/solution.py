class Solution:
    def waysToMakeFair(self, nums: List[int]) -> int:
        right_even = 0
        right_odd = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                right_even += x
            else:
                right_odd += x
        left_even = 0
        left_odd = 0
        ans = 0
        for i, x in enumerate(nums):
            if i % 2 == 0:
                right_even -= x
            else:
                right_odd -= x
            if left_even + right_odd == left_odd + right_even:
                ans += 1
            if i % 2 == 0:
                left_even += x
            else:
                left_odd += x
        return ans
