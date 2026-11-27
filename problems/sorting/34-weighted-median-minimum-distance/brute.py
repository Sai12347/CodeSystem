class Solution:
    def minWeightedDistance(self, pos: List[int], weights: List[int]) -> int:
        pairs = sorted(zip(pos, weights))
        total_w = sum(weights)
        half = (total_w + 1) // 2
        cum = 0
        med = pairs[0][0]
        for p, w in pairs:
            cum += w
            if cum >= half:
                med = p
                break
        return sum(w * abs(p - med) for p, w in pairs)
