class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        choices = [[c.lower(), c.upper()] if c.isalpha() else [c] for c in s]
        return ["".join(p) for p in itertools.product(*choices)]
