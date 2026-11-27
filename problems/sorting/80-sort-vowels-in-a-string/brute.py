class Solution:
    def sortVowels(self, s: str) -> str:
        vowels = set("AEIOUaeiou")
        vs = sorted(ch for ch in s if ch in vowels)
        it = iter(vs)
        return "".join(next(it) if ch in vowels else ch for ch in s)
