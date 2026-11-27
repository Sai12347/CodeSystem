class Solution:
    def generatePalindromes(self, s: str) -> List[str]:
        cnt = Counter(s)
        odds = [ch for ch, c in cnt.items() if c % 2 == 1]
        if len(odds) > 1:
            return []
        mid = odds[0] if odds else ""
        half: List[str] = []
        for ch in sorted(cnt):
            half.extend([ch] * (cnt[ch] // 2))
        m = len(half)
        used = [False] * m
        path: List[str] = []
        res: List[str] = []

        def dfs() -> None:
            if len(path) == m:
                left = "".join(path)
                res.append(left + mid + left[::-1])
                return
            for i in range(m):
                if used[i]:
                    continue
                if i > 0 and half[i] == half[i - 1] and not used[i - 1]:
                    continue
                used[i] = True
                path.append(half[i])
                dfs()
                path.pop()
                used[i] = False

        dfs()
        return res
