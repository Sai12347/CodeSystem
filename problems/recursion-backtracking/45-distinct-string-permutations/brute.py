class Solution:
    def distinctPermutations(self, s: str) -> List[str]:
        return sorted(set("".join(p) for p in itertools.permutations(s)))
