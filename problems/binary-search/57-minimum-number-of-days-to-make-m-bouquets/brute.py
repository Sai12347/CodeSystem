class Solution:
    def minDays(self, bloomDay: List[int], m: int, k: int) -> int:
        n = len(bloomDay)
        if m * k > n:
            return -1
        parent = list(range(n))
        size = [0] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        bouquets = 0
        for d, idx in sorted((d, i) for i, d in enumerate(bloomDay)):
            size[idx] = 1
            bouquets += 1 // k
            for nb in (idx - 1, idx + 1):
                if 0 <= nb < n and size[nb] > 0:
                    ra, rb = find(idx), find(nb)
                    if ra != rb:
                        bouquets -= size[ra] // k + size[rb] // k
                        parent[rb] = ra
                        size[ra] += size[rb]
                        bouquets += size[ra] // k
            if bouquets >= m:
                return d
        return -1
