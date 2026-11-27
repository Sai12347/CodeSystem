class Solution:
    def kthCombination(self, characters: str, combLength: int, k: int) -> str:
        return "".join(next(itertools.islice(itertools.combinations(characters, combLength), k - 1, None)))
