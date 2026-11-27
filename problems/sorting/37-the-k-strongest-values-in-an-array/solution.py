class Solution:
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        s = sorted(arr)
        n = len(s)
        m = s[(n - 1) // 2]
        l, r = 0, n - 1
        res = [0] * k
        for idx in range(k):
            if m - s[l] > s[r] - m:
                res[idx] = s[l]
                l += 1
            else:
                res[idx] = s[r]
                r -= 1
        return res
