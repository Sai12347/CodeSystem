class Solution:
    def countExactKFreqSubstrings(self, s: str, k: int) -> int:
        n = len(s)
        arr = [ord(ch) - 97 for ch in s]
        ans = 0
        for d in range(1, 27):
            w = d * k
            if w > n:
                break
            cnt = [0] * 26
            exact = 0
            for i in range(n):
                c = arr[i]
                if cnt[c] == k:
                    exact -= 1
                cnt[c] += 1
                if cnt[c] == k:
                    exact += 1
                if i >= w:
                    out = arr[i - w]
                    if cnt[out] == k:
                        exact -= 1
                    cnt[out] -= 1
                    if cnt[out] == k:
                        exact += 1
                if i >= w - 1 and exact == d:
                    ans += 1
        return ans
