class Solution:
    def longestAtMostKVowels(self, s: str, k: int) -> int:
        vowels_set = set("aeiou")
        left = 0
        vowels = 0
        ans = 0
        for right, ch in enumerate(s):
            if ch in vowels_set:
                vowels += 1
            while vowels > k:
                if s[left] in vowels_set:
                    vowels -= 1
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans
