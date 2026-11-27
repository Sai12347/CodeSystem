class Solution:
    def maximumLengthSpecialThrice(self, s: str) -> int:
        top3 = [[0, 0, 0] for _ in range(26)]
        n = len(s)
        i = 0
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            run = j - i
            t = top3[ord(s[i]) - 97]
            if run > t[0]:
                t[2] = t[1]
                t[1] = t[0]
                t[0] = run
            elif run > t[1]:
                t[2] = t[1]
                t[1] = run
            elif run > t[2]:
                t[2] = run
            i = j
        ans = 0
        for r1, r2, r3 in top3:
            cand = max(r1 - 2, min(r1 - 1, r2), r3)
            if cand > ans:
                ans = cand
        return ans if ans > 0 else -1
