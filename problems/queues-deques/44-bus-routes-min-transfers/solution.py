class Solution:
    def numBusesToDestination(self, routes: List[List[int]], source: int, target: int) -> int:
        from collections import deque, defaultdict
        if source == target:
            return 0
        stop_to_buses = defaultdict(list)
        for b, route in enumerate(routes):
            for stop in route:
                stop_to_buses[stop].append(b)
        if source not in stop_to_buses or target not in stop_to_buses:
            return -1
        q = deque([(source, 0)])
        seen_stops = {source}
        seen_buses = set()
        while q:
            stop, buses_taken = q.popleft()
            if stop == target:
                return buses_taken
            for b in stop_to_buses[stop]:
                if b not in seen_buses:
                    seen_buses.add(b)
                    for nxt_stop in routes[b]:
                        if nxt_stop not in seen_stops:
                            seen_stops.add(nxt_stop)
                            q.append((nxt_stop, buses_taken + 1))
        return -1
