class Solution:
    def getCollisionTimes(self, cars: List[List[int]]) -> List[float]:
        from fractions import Fraction
        n = len(cars)
        res = [-1.0] * n
        prev_c = [i - 1 for i in range(n)]
        next_c = [i + 1 if i + 1 < n else -1 for i in range(n)]
        alive = [True] * n
        heap = []
        for i in range(n - 1):
            if cars[i][1] > cars[i + 1][1]:
                t = Fraction(cars[i + 1][0] - cars[i][0], cars[i][1] - cars[i + 1][1])
                heapq.heappush(heap, (t, i, i + 1))
        while heap:
            t, i, j = heapq.heappop(heap)
            if not alive[i] or not alive[j] or next_c[i] != j:
                continue
            res[i] = float(t)
            alive[i] = False
            p = prev_c[i]
            prev_c[j] = p
            if p != -1:
                next_c[p] = j
                if cars[p][1] > cars[j][1]:
                    nt = Fraction(cars[j][0] - cars[p][0], cars[p][1] - cars[j][1])
                    heapq.heappush(heap, (nt, p, j))
        return res
