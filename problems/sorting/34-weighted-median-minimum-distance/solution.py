class Solution:
    def minWeightedDistance(self, pos: List[int], weights: List[int]) -> int:
        n = len(pos)
        idx = list(range(n))
        total_w = sum(weights)
        target = (total_w + 1) // 2
        lo, hi = 0, n - 1
        rng = random.Random(42)
        median = pos[0]
        while lo <= hi:
            pivot = pos[idx[rng.randint(lo, hi)]]
            lt, i, gt = lo, lo, hi
            left_w = eq_w = 0
            while i <= gt:
                v = pos[idx[i]]
                if v < pivot:
                    left_w += weights[idx[i]]
                    idx[lt], idx[i] = idx[i], idx[lt]
                    lt += 1
                    i += 1
                elif v > pivot:
                    idx[i], idx[gt] = idx[gt], idx[i]
                    gt -= 1
                else:
                    eq_w += weights[idx[i]]
                    i += 1
            if target <= left_w:
                hi = lt - 1
            elif target <= left_w + eq_w:
                median = pivot
                break
            else:
                target -= left_w + eq_w
                lo = gt + 1
        return sum(weights[i] * abs(pos[i] - median) for i in range(n))
