class Solution:
    def minAdjacentSwapsThreeColors(self, nums: List[int]) -> int:
        from itertools import permutations
        n = len(nums)
        best = None
        for perm in permutations((0, 1, 2)):
            rank = {c: i for i, c in enumerate(perm)}
            if n <= 200:
                cost = 0
                for i in range(n):
                    ri = rank[nums[i]]
                    for j in range(i + 1, n):
                        if ri > rank[nums[j]]:
                            cost += 1
            else:
                seen = [0, 0, 0]
                cost = 0
                for x in nums:
                    rx = rank[x]
                    for r in range(rx + 1, 3):
                        cost += seen[r]
                    seen[rx] += 1
            if best is None or cost < best:
                best = cost
        return best
