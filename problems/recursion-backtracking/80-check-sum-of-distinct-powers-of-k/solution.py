class Solution:
    def checkPowersOfK(self, n: int, k: int) -> bool:
        def check(x: int) -> bool:
            if x == 0:
                return True
            if x % k > 1:
                return False
            return check(x // k)

        return check(n)
