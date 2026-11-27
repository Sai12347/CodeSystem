class Solution:
    def shiftingLetters(self, s: str, shifts: List[List[int]]) -> str:
        n = len(s)
        diff = [0] * (n + 1)
        for l, r, d in shifts:
            delta = 1 if d == 1 else -1
            diff[l] += delta
            diff[r + 1] -= delta
        out = []
        cur = 0
        base = ord("a")
        for i, ch in enumerate(s):
            cur += diff[i]
            out.append(chr(base + (ord(ch) - base + cur) % 26))
        return "".join(out)
