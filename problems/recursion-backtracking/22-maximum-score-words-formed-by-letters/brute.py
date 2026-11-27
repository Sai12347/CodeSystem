class Solution:
    def maxScoreWords(self, words: List[str], letters: List[str], score: List[int]) -> int:
        avail = Counter(letters)
        n = len(words)
        best = 0
        for mask in range(1, 1 << n):
            used: Counter = Counter()
            for i in range(n):
                if (mask >> i) & 1:
                    used.update(words[i])
            if all(used[ch] <= avail[ch] for ch in used):
                sc = sum(cnt * score[ord(ch) - 97] for ch, cnt in used.items())
                if sc > best:
                    best = sc
        return best
