class Solution:
    def minmaxGasDist(self, stations: List[int], k: int) -> float:
        gaps = [stations[i + 1] - stations[i] for i in range(len(stations) - 1)]
        lo, hi = 0.0, float(max(gaps))
        for _ in range(100):
            mid = (lo + hi) * 0.5
            need = 0
            for g in gaps:
                if g / mid >= k + 1:
                    need = k + 1
                    break
                need += int(g / mid)
                if need > k:
                    break
            if need <= k:
                hi = mid
            else:
                lo = mid
        return hi
