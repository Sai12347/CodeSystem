class Solution:
    def countVowelStrings(self, n: int) -> int:
        @lru_cache(maxsize=None)
        def dfs(rem: int, vowel: int) -> int:
            if rem == 0:
                return 1
            if vowel == 4:
                return 1
            return dfs(rem - 1, vowel) + dfs(rem, vowel + 1)

        return dfs(n, 0)
