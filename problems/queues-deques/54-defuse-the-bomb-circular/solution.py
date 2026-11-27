class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        res = [0] * n
        if k == 0:
            return res
        start, end = (1, k) if k > 0 else (n + k, n - 1)
        cur = sum(code[i % n] for i in range(start, end + 1))
        for i in range(n):
            res[i] = cur
            cur -= code[start % n]
            start += 1
            end += 1
            cur += code[end % n]
        return res
