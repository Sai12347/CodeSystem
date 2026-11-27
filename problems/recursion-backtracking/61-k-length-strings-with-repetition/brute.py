class Solution:
    def kLengthStrings(self, chars: str, k: int) -> List[str]:
        return ["".join(p) for p in itertools.product(chars, repeat=k)]
