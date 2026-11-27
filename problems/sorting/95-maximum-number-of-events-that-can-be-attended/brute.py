class Solution:
    def maxEvents(self, events: List[List[int]]) -> int:
        arr = sorted(events, key=lambda e: (e[1], e[0]))
        parent = {}
        def find(x):
            path = []
            while x in parent:
                path.append(x)
                x = parent[x]
            for p in path:
                parent[p] = x
            return x
        attended = 0
        for s, e in arr:
            d = find(s)
            if d <= e:
                attended += 1
                parent[d] = find(d + 1)
        return attended
