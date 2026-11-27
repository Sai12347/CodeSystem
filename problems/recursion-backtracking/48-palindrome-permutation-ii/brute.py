class Solution:
    def generatePalindromes(self, s: str) -> List[str]:
        if len(s) <= 7:
            return sorted(
                set("".join(p) for p in itertools.permutations(s) if p == p[::-1])
            )
        cnt = Counter(s)
        odds = [ch for ch, c in cnt.items() if c % 2 == 1]
        if len(odds) > 1:
            return []
        mid = odds[0] if odds else ""
        half = "".join(ch * (c // 2) for ch, c in sorted(cnt.items()))
        return sorted(
            set("".join(p) + mid + "".join(p)[::-1] for p in itertools.permutations(half))
        )
