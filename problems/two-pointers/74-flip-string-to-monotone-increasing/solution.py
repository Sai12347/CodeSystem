class Solution:
    def minFlipsMonoIncr(self, s: str) -> int:
        right_zeros = s.count('0')
        left_ones = 0
        ans = right_zeros
        for ch in s:
            if ch == '0':
                right_zeros -= 1
            else:
                left_ones += 1
            if left_ones + right_zeros < ans:
                ans = left_ones + right_zeros
        return ans
