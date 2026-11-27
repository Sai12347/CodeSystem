class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        return [list(c) for c in itertools.combinations(range(1, n + 1), k)]
