class Solution:
    def countEqualABC(self, s: str) -> int:
        cnt = defaultdict(int)
        cnt[(0, 0)] = 1
        a = b = c = 0
        ans = 0
        for ch in s:
            if ch == "a":
                a += 1
            elif ch == "b":
                b += 1
            else:
                c += 1
            key = (a - b, a - c)
            ans += cnt[key]
            cnt[key] += 1
        return ans
