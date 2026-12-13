class Solution:
    def minimizeMax(self, nums: List[int], p: int) -> int:
        if p == 0:
            return 0
        arr = sorted(nums)
        n = len(arr)
        parent = list(range(n))
        size = [1] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        edges = sorted((arr[i + 1] - arr[i], i) for i in range(n - 1))
        pairs = 0
        for d, i in edges:
            ra, rb = find(i), find(i + 1)
            if ra != rb:
                pairs -= size[ra] // 2 + size[rb] // 2
                parent[rb] = ra
                size[ra] += size[rb]
                pairs += size[ra] // 2
            if pairs >= p:
                return d
        return 0
