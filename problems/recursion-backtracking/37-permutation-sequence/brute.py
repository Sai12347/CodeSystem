class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        perm = next(itertools.islice(itertools.permutations(range(1, n + 1)), k - 1, k))
        return "".join(str(x) for x in perm)
