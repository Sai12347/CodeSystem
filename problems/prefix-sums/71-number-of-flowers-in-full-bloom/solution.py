class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        starts = sorted(f[0] for f in flowers)
        ends = sorted(f[1] for f in flowers)
        return [bisect.bisect_right(starts, t) - bisect.bisect_left(ends, t) for t in people]
