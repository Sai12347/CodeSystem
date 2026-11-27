class Solution:
    def countKWindowsCoveringReq(self, s: str, req: str, k: int) -> int:
        n = len(s)
        if k > n or k < len(req):
            return 0
        need = [False] * 26
        for ch in req:
            need[ord(ch) - 97] = True
        have = [0] * 26
        missing = len(req)
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if need[idx] and have[idx] == 0:
                missing -= 1
            have[idx] += 1
            if i >= k:
                out = ord(s[i - k]) - 97
                have[out] -= 1
                if need[out] and have[out] == 0:
                    missing += 1
            if i >= k - 1 and missing == 0:
                ans += 1
        return ans
