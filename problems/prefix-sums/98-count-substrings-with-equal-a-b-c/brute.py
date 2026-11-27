class Solution:
    def countEqualABC(self, s: str) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            a = b = c = 0
            for j in range(i, n):
                ch = s[j]
                if ch == "a":
                    a += 1
                elif ch == "b":
                    b += 1
                else:
                    c += 1
                if a == b == c:
                    ans += 1
        return ans
