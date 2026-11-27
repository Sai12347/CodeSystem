class Solution:
    def distinctColorsInWindows(self, colors: List[int], k: int) -> List[int]:
        from collections import defaultdict
        freq = defaultdict(int)
        res = []
        for i, c in enumerate(colors):
            freq[c] += 1
            if i >= k:
                old = colors[i - k]
                freq[old] -= 1
                if freq[old] == 0:
                    del freq[old]
            if i >= k - 1:
                res.append(len(freq))
        return res
