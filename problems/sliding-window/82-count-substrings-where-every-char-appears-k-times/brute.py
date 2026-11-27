class Solution:
    def countExactKFreqSubstrings(self, s: str, k: int) -> int:
        n = len(s)
        ans = 0
        for i in range(n):
            cnt = [0] * 26
            distinct = 0
            exact = 0
            for j in range(i, n):
                c = ord(s[j]) - 97
                if cnt[c] == 0:
                    distinct += 1
                if cnt[c] == k:
                    exact -= 1
                cnt[c] += 1
                if cnt[c] == k:
                    exact += 1
                if distinct == exact:
                    ans += 1
        return ans
