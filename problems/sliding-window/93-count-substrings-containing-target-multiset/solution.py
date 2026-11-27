class Solution:
    def validSubstringCount(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        if m > n:
            return 0
        need = [0] * 26
        for ch in word2:
            need[ord(ch) - 97] += 1
        missing = m
        left = 0
        ans = 0
        for right, ch in enumerate(word1):
            idx = ord(ch) - 97
            if need[idx] > 0:
                missing -= 1
            need[idx] -= 1
            while missing == 0:
                ans += n - right
                lidx = ord(word1[left]) - 97
                need[lidx] += 1
                if need[lidx] > 0:
                    missing += 1
                left += 1
        return ans
