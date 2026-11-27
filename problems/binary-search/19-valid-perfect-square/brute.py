class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        r = math.isqrt(num)
        return r * r == num
