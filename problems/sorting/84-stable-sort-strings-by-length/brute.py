class Solution:
    def sortStringsByLength(self, words: List[str]) -> List[str]:
        return sorted(words, key=len)
