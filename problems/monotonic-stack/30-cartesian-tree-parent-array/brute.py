class Solution:
    def cartesianTreeParents(self, nums: List[int]) -> List[int]:
        n = len(nums)
        parent = [-1] * n
        work = [(0, n - 1, -1)]
        while work:
            l, r, p = work.pop()
            if l > r:
                continue
            best = l
            for i in range(l + 1, r + 1):
                if nums[i] > nums[best]:
                    best = i
            parent[best] = p
            work.append((l, best - 1, best))
            work.append((best + 1, r, best))
        return parent
