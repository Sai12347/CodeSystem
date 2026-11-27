class Solution:
    def smallestSubsequence(self, s: str) -> str:
        n = len(s)
        rem = sorted(set(s))
        # suffix bitmask of available characters from each position
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] | (1 << (ord(s[i]) - 97))
        need_mask = suf[0]
        res = []
        start = 0
        while need_mask:
            for c in rem:
                bit = 1 << (ord(c) - 97)
                if not (need_mask & bit):
                    continue
                pos = s.find(c, start)
                if pos != -1 and (suf[pos] & need_mask) == need_mask:
                    res.append(c)
                    need_mask ^= bit
                    start = pos + 1
                    break
        return "".join(res)
