class Solution:
    def minAdjacentSwapsThreeColors(self, nums: List[int]) -> int:
        cnt = [0, 0, 0]
        inv = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for x in nums:
            for prev in range(3):
                if prev != x:
                    inv[prev][x] += cnt[prev]
            cnt[x] += 1
        perms = (
            (0, 1, 2),
            (0, 2, 1),
            (1, 0, 2),
            (1, 2, 0),
            (2, 0, 1),
            (2, 1, 0),
        )
        return min(inv[b][a] + inv[c][a] + inv[c][b] for a, b, c in perms)
