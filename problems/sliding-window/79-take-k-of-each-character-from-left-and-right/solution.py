class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        total = [0, 0, 0]
        for ch in s:
            total[ord(ch) - 97] += 1
        if total[0] < k or total[1] < k or total[2] < k:
            return -1
        limits = [total[0] - k, total[1] - k, total[2] - k]
        cur = [0, 0, 0]
        left = 0
        best_mid = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            cur[idx] += 1
            while cur[idx] > limits[idx]:
                cur[ord(s[left]) - 97] -= 1
                left += 1
            if right - left + 1 > best_mid:
                best_mid = right - left + 1
        return len(s) - best_mid
