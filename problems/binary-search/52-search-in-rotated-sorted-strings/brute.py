class Solution:
    def searchRotatedStrings(self, words: List[str], target: str) -> int:
        for i, w in enumerate(words):
            if w == target:
                return i
        return -1
