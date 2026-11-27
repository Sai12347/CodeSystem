class Solution:
    def decrypt(self, code: List[int], k: int) -> List[int]:
        n = len(code)
        ans = [0] * n
        if k == 0:
            return ans
        start = 1 if k > 0 else n + k
        end = k if k > 0 else n - 1
        window_sum = 0
        for idx in range(start, end + 1):
            window_sum += code[idx % n]
        for i in range(n):
            ans[i] = window_sum
            window_sum -= code[start % n]
            start += 1
            end += 1
            window_sum += code[end % n]
        return ans
