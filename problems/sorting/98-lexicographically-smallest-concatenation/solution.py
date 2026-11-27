class Solution:
    def smallestConcatenation(self, words: List[str]) -> str:
        from functools import cmp_to_key

        def cmp(a: str, b: str) -> int:
            ab = a + b
            ba = b + a
            if ab < ba:
                return -1
            if ab > ba:
                return 1
            return 0

        return "".join(sorted(words, key=cmp_to_key(cmp)))
