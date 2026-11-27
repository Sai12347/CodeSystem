class Solution:
    def minRefuelStops(self, target: int, startFuel: int, stations: List[List[int]]) -> int:
        max_heap: List[int] = []
        fuel = startFuel
        stops = 0
        for pos, cap in stations + [[target, 0]]:
            while fuel < pos:
                if not max_heap:
                    return -1
                fuel += -heapq.heappop(max_heap)
                stops += 1
            heapq.heappush(max_heap, -cap)
        return stops
