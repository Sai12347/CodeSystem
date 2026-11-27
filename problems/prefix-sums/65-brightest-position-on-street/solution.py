class Solution:
    def brightestPosition(self, lights: List[List[int]]) -> int:
        events = defaultdict(int)
        for pos, rng in lights:
            events[pos - rng] += 1
            events[pos + rng + 1] -= 1
        cur = 0
        best = 0
        best_pos = 0
        for x in sorted(events):
            cur += events[x]
            if cur > best:
                best = cur
                best_pos = x
        return best_pos
