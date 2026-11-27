class Solution:
    def brightestPosition(self, lights: List[List[int]]) -> int:
        cands = sorted({pos - rng for pos, rng in lights})
        best = -1
        best_pos = cands[0]
        for x in cands:
            b = sum(1 for pos, rng in lights if pos - rng <= x <= pos + rng)
            if b > best:
                best = b
                best_pos = x
        return best_pos
