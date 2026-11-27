class Solution:
    def maxConsonants(self, s: str, k: int) -> int:
        vowels = {"a", "e", "i", "o", "u"}
        cur = sum(1 for ch in s[:k] if ch not in vowels)
        best = cur
        for i in range(k, len(s)):
            if s[i] not in vowels:
                cur += 1
            if s[i - k] not in vowels:
                cur -= 1
            if cur > best:
                best = cur
                if best == k:
                    return k
        return best
