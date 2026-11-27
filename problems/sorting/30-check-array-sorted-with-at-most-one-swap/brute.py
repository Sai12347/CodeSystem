class Solution:
    def canSortWithOneSwap(self, nums: List[int]) -> bool:
        n = len(nums)
        arr = list(nums)
        bad = 0
        for k in range(n - 1):
            if arr[k] > arr[k + 1]:
                bad += 1
        if bad == 0:
            return True
        for i in range(n):
            for j in range(i + 1, n):
                if arr[i] == arr[j]:
                    continue
                edges = set()
                for e in (i - 1, i, j - 1, j):
                    if 0 <= e < n - 1:
                        edges.add(e)
                before = sum(1 for e in edges if arr[e] > arr[e + 1])
                arr[i], arr[j] = arr[j], arr[i]
                after = sum(1 for e in edges if arr[e] > arr[e + 1])
                arr[i], arr[j] = arr[j], arr[i]
                if bad - before + after == 0:
                    return True
        return False
