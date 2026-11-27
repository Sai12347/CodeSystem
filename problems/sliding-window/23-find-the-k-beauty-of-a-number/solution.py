class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
        s = str(num)
        mod = 10 ** k
        val = 0
        count = 0
        for i, ch in enumerate(s):
            val = (val * 10 + (ord(ch) - 48)) % mod
            if i >= k - 1 and val != 0 and num % val == 0:
                count += 1
        return count
