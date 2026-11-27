class Solution:
    def smallestConcatenation(self, words: List[str]) -> str:
        from itertools import permutations
        if len(words) <= 7:
            return min("".join(p) for p in permutations(words))
        max_len = max(len(w) for w in words)
        target = 2 * max_len
        return "".join(sorted(words, key=lambda w: (w * (target // len(w) + 1))[:target]))
