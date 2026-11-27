class Solution:
    def generateAbbreviations(self, word: str) -> List[str]:
        n = len(word)
        res: List[str] = []
        parts: List[str] = []

        def dfs(idx: int, abbr: int) -> None:
            if idx == n:
                if abbr > 0:
                    parts.append(str(abbr))
                    res.append("".join(parts))
                    parts.pop()
                else:
                    res.append("".join(parts))
                return
            # Choice 1: abbreviate word[idx]
            dfs(idx + 1, abbr + 1)
            # Choice 2: keep word[idx]
            added = 0
            if abbr > 0:
                parts.append(str(abbr))
                added += 1
            parts.append(word[idx])
            added += 1
            dfs(idx + 1, 0)
            for _ in range(added):
                parts.pop()

        dfs(0, 0)
        return res
