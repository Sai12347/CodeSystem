class Solution:
    def sortVowels(self, s: str) -> str:
        order = "AEIOUaeiou"
        idx_map = {ch: i for i, ch in enumerate(order)}
        cnt = [0] * 10
        for ch in s:
            if ch in idx_map:
                cnt[idx_map[ch]] += 1
        out = []
        p = 0
        for ch in s:
            if ch in idx_map:
                while cnt[p] == 0:
                    p += 1
                out.append(order[p])
                cnt[p] -= 1
            else:
                out.append(ch)
        return "".join(out)
