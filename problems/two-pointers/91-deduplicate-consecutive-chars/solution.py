class Solution:
    def deduplicateConsecutive(self, s: str) -> str:
        out = []
        for i, ch in enumerate(s):
            if i == 0 or ch != s[i - 1]:
                out.append(ch)
        return "".join(out)
