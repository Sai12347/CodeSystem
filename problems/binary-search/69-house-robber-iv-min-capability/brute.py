class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        n = len(nums)
        parent = list(range(n))
        size = [0] * n
        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x
        robbed = 0
        for val, idx in sorted((v, i) for i, v in enumerate(nums)):
            size[idx] = 1
            robbed += 1
            for nb in (idx - 1, idx + 1):
                if 0 <= nb < n and size[nb] > 0:
                    ra, rb = find(idx), find(nb)
                    if ra != rb:
                        robbed -= (size[ra] + 1) // 2 + (size[rb] + 1) // 2
                        parent[rb] = ra
                        size[ra] += size[rb]
                        robbed += (size[ra] + 1) // 2
            if robbed >= k:
                return val
        return max(nums)
