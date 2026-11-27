class Solution:
    def takeCharacters(self, s: str, k: int) -> int:
        n = len(s)
        if k == 0:
            return 0
        pref = [[0, 0, 0] for _ in range(n + 1)]
        for i, ch in enumerate(s):
            pref[i + 1] = pref[i][:]
            pref[i + 1][ord(ch) - 97] += 1
        tot = pref[n]
        if tot[0] < k or tot[1] < k or tot[2] < k:
            return -1
        ans = n
        for i in range(n + 1):
            for j in range(i, n + 1):
                if (tot[0] - (pref[j][0] - pref[i][0]) >= k
                        and tot[1] - (pref[j][1] - pref[i][1]) >= k
                        and tot[2] - (pref[j][2] - pref[i][2]) >= k):
                    taken = n - (j - i)
                    if taken < ans:
                        ans = taken
        return ans
