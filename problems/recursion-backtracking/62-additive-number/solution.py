class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)
        for i in range(1, n):
            if num[0] == "0" and i > 1:
                break
            a0 = int(num[:i])
            for j in range(i + 1, n):
                if num[i] == "0" and j - i > 1:
                    break
                if max(i, j - i) > n - j:
                    break
                a, b = a0, int(num[i:j])
                k = j
                while k < n:
                    nxt = str(a + b)
                    if not num.startswith(nxt, k):
                        break
                    k += len(nxt)
                    a, b = b, a + b
                if k == n:
                    return True
        return False
