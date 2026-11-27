class Solution:
    def sortStringsByLength(self, words: List[str]) -> List[str]:
        buckets: List[List[str]] = [[] for _ in range(101)]
        for w in words:
            buckets[len(w)].append(w)
        res: List[str] = []
        for b in buckets:
            res.extend(b)
        return res
