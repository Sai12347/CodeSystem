class Solution:
    def minimumDeletions(self, s: str) -> int:
        right_a = s.count('a')
        left_b = 0
        ans = right_a
        for ch in s:
            if ch == 'a':
                right_a -= 1
            else:
                left_b += 1
            if left_b + right_a < ans:
                ans = left_b + right_a
        return ans
