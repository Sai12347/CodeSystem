class Solution:
    def meetRequirement(self, n: int, lights: List[List[int]], requirement: List[int]) -> int:
        diff = [0] * (n + 1)
        for pos, rng in lights:
            l = pos - rng if pos - rng > 0 else 0
            r = pos + rng if pos + rng < n - 1 else n - 1
            diff[l] += 1
            diff[r + 1] -= 1
        bright = 0
        ans = 0
        for i in range(n):
            bright += diff[i]
            if bright >= requirement[i]:
                ans += 1
        return ans
