class Solution:
    def rangeXorUpdates(self, n: int, updates: List[List[int]]) -> List[int]:
        diff = [0] * (n + 1)
        for l, r, val in updates:
            diff[l] ^= val
            diff[r + 1] ^= val
        res = [0] * n
        cur = 0
        for i in range(n):
            cur ^= diff[i]
            res[i] = cur
        return res
