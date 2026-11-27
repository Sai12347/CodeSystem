class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        last_seen = {}
        best = len(cards) + 1
        for i, val in enumerate(cards):
            if val in last_seen:
                dist = i - last_seen[val] + 1
                if dist < best:
                    best = dist
            last_seen[val] = i
        return best if best <= len(cards) else -1
