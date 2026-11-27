class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        if m > n:
            return 0
        base = [0] * 26
        for ch in word2:
            base[ord(ch) - 97] += 1
        ans = 0
        for i in range(n):
            need = base[:]
            missing = m
            for j in range(i, n):
                c = ord(word1[j]) - 97
                if need[c] > 0:
                    missing -= 1
                need[c] -= 1
                if missing == 0:
                    ans += n - j
                    break
        return ans
