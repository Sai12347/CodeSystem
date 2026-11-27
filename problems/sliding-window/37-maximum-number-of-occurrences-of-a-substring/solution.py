class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int, maxSize: int) -> int:
        cnt = [0] * 26
        distinct = 0
        sub_counts: dict[str, int] = {}
        best = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            if cnt[idx] == 0:
                distinct += 1
            cnt[idx] += 1
            if i >= minSize:
                out_idx = ord(s[i - minSize]) - 97
                cnt[out_idx] -= 1
                if cnt[out_idx] == 0:
                    distinct -= 1
            if i >= minSize - 1 and distinct <= maxLetters:
                sub = s[i - minSize + 1 : i + 1]
                c = sub_counts.get(sub, 0) + 1
                sub_counts[sub] = c
                if c > best:
                    best = c
        return best
