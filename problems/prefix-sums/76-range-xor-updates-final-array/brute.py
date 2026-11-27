class Solution:
    def rangeXorUpdates(self, n: int, updates: List[List[int]]) -> List[int]:
        res = [0] * n
        for l, r, val in updates:
            for i in range(l, r + 1):
                res[i] ^= val
        return res
