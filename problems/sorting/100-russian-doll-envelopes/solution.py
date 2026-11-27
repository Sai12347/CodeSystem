class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        arr = sorted(envelopes, key=lambda e: (e[0], -e[1]))
        tails = []
        for _, h in arr:
            idx = bisect.bisect_left(tails, h)
            if idx == len(tails):
                tails.append(h)
            else:
                tails[idx] = h
        return len(tails)
