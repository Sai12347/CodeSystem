class Solution:
    def generateAbbreviations(self, word: str) -> List[str]:
        n = len(word)
        res = []
        for mask in range(1 << n):
            out = []
            run = 0
            for i in range(n):
                if mask & (1 << i):
                    run += 1
                else:
                    if run:
                        out.append(str(run))
                        run = 0
                    out.append(word[i])
            if run:
                out.append(str(run))
            res.append("".join(out))
        return res
