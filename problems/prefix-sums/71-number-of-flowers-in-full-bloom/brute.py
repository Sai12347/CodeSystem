class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        return [sum(1 for s, e in flowers if s <= t <= e) for t in people]
