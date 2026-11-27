class Solution:
    def normalizeSpaces(self, s: str) -> str:
        n = len(s)
        i = 0
        while i < n and s[i] == ' ':
            i += 1
        out = []
        while i < n:
            if s[i] != ' ':
                out.append(s[i])
            elif out and out[-1] != ' ':
                out.append(' ')
            i += 1
        if out and out[-1] == ' ':
            out.pop()
        return "".join(out)
