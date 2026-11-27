class Solution:
    def judgeSquareSum(self, c: int) -> bool:
        a = 0
        b = math.isqrt(c)
        while a <= b:
            s = a * a + b * b
            if s == c:
                return True
            if s < c:
                a += 1
            else:
                b -= 1
        return False
