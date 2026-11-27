class Solution:
    def meetRequirement(self, n: int, lights: List[List[int]], requirement: List[int]) -> int:
        bright = [0] * n
        for pos, rng in lights:
            for i in range(max(0, pos - rng), min(n - 1, pos + rng) + 1):
                bright[i] += 1
        return sum(1 for i in range(n) if bright[i] >= requirement[i])
