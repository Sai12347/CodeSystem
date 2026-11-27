class Solution:
    def smallestDifference(self, a: List[int], b: List[int]) -> int:
        a.sort()
        b.sort()
        i = 0
        j = 0
        n = len(a)
        m = len(b)
        best = abs(a[0] - b[0])
        while i < n and j < m:
            diff = abs(a[i] - b[j])
            if diff < best:
                best = diff
                if best == 0:
                    return 0
            if a[i] < b[j]:
                i += 1
            else:
                j += 1
        return best
