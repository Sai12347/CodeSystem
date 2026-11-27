class Solution:
    def maximumSumOfHeights(self, maxHeights: List[int]) -> int:
        n = len(maxHeights)
        best = 0
        for p in range(n):
            total = maxHeights[p]
            cur = maxHeights[p]
            for i in range(p - 1, -1, -1):
                if maxHeights[i] < cur:
                    cur = maxHeights[i]
                total += cur
            cur = maxHeights[p]
            for i in range(p + 1, n):
                if maxHeights[i] < cur:
                    cur = maxHeights[i]
                total += cur
            if total > best:
                best = total
        return best
