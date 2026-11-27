class Solution:
    def symmetricDifference(self, a: List[int], b: List[int]) -> List[int]:
        return sorted(set(a) ^ set(b))
