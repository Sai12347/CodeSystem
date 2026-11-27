class Solution:
    def countSubstringsExactKDistinct(self, s: str, k: int) -> int:
        def at_most(limit: int) -> int:
            if limit <= 0:
                return 0
            freq = [0] * 26
            distinct = 0
            left = 0
            total = 0
            for right, ch in enumerate(s):
                idx = ord(ch) - 97
                if freq[idx] == 0:
                    distinct += 1
                freq[idx] += 1
                while distinct > limit:
                    lidx = ord(s[left]) - 97
                    freq[lidx] -= 1
                    if freq[lidx] == 0:
                        distinct -= 1
                    left += 1
                total += right - left + 1
            return total

        return at_most(k) - at_most(k - 1)
