class Solution:
    def unionSorted(self, a: List[int], b: List[int]) -> List[int]:
        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] <= b[j]:
                val = a[i]
                i += 1
            else:
                val = b[j]
                j += 1
            if not res or res[-1] != val:
                res.append(val)
        while i < na:
            if not res or res[-1] != a[i]:
                res.append(a[i])
            i += 1
        while j < nb:
            if not res or res[-1] != b[j]:
                res.append(b[j])
            j += 1
        return res
