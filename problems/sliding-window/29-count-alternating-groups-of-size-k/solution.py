class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        n = len(colors)
        alt = 1
        ans = 0
        for i in range(1, n + k - 1):
            if colors[i % n] != colors[(i - 1) % n]:
                alt += 1
            else:
                alt = 1
            if alt >= k:
                ans += 1
        return ans
