class Solution:
    def furthestBuilding(self, heights: List[int], bricks: int, ladders: int) -> int:
        def can_reach(target: int) -> bool:
            climbs = [heights[i + 1] - heights[i] for i in range(target) if heights[i + 1] > heights[i]]
            climbs.sort(reverse=True)
            return sum(climbs[ladders:]) <= bricks

        lo, hi = 0, len(heights) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if can_reach(mid):
                lo = mid
            else:
                hi = mid - 1
        return lo
