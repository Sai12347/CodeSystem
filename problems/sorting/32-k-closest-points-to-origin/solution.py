class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pts = [list(p) for p in points]
        n = len(pts)
        if k == n:
            return pts

        def dist(p: List[int]) -> int:
            return p[0] * p[0] + p[1] * p[1]

        lo, hi = 0, n - 1
        target = k - 1
        rng = random.Random(42)
        while lo <= hi:
            pivot = dist(pts[rng.randint(lo, hi)])
            lt, i, gt = lo, lo, hi
            while i <= gt:
                d = dist(pts[i])
                if d < pivot:
                    pts[lt], pts[i] = pts[i], pts[lt]
                    lt += 1
                    i += 1
                elif d > pivot:
                    pts[i], pts[gt] = pts[gt], pts[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                break
        return pts[:k]
