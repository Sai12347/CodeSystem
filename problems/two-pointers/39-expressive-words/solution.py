class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        def stretchy(w: str) -> bool:
            i = j = 0
            n, m = len(s), len(w)
            while i < n and j < m:
                if s[i] != w[j]:
                    return False
                i0 = i
                while i < n and s[i] == s[i0]:
                    i += 1
                j0 = j
                while j < m and w[j] == w[j0]:
                    j += 1
                c1, c2 = i - i0, j - j0
                if c1 < c2 or (c1 > c2 and c1 < 3):
                    return False
            return i == n and j == m

        return sum(1 for w in words if stretchy(w))
