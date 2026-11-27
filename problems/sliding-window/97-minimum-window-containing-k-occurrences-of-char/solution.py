class Solution:
    def shortestWithKTargetChars(self, s: str, target: str, k: int) -> int:
        n = len(s)
        left = 0
        count = 0
        ans = n + 1
        for right, ch in enumerate(s):
            if ch == target:
                count += 1
            while count >= k:
                if right - left + 1 < ans:
                    ans = right - left + 1
                if s[left] == target:
                    count -= 1
                left += 1
        return ans if ans <= n else -1
