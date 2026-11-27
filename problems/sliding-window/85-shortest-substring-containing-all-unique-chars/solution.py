class Solution:
    def smallestWindowAllDistinct(self, s: str) -> int:
        target = len(set(s))
        cnt = [0] * 26
        distinct = 0
        left = 0
        ans = len(s)
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            while distinct == target:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lidx = ord(s[left]) - 97
                cnt[lidx] -= 1
                if cnt[lidx] == 0:
                    distinct -= 1
                left += 1
        return ans
