class Solution:
    def smallestWindowCharSet(self, s: str, req: str) -> str:
        need = [False] * 26
        for ch in req:
            need[ord(ch) - 97] = True
        have = [0] * 26
        missing = len(req)
        left = 0
        best_len = len(s) + 1
        best_start = 0
        for right, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] and have[idx] == 0:
                missing -= 1
            have[idx] += 1
            while missing == 0:
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_start = left
                lidx = ord(s[left]) - 97
                have[lidx] -= 1
                if need[lidx] and have[lidx] == 0:
                    missing += 1
                left += 1
        return "" if best_len > len(s) else s[best_start:best_start + best_len]
