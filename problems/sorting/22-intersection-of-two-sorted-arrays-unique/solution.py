class Solution:
    def intersectionSorted(self, a: List[int], b: List[int]) -> List[int]:
        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] < b[j]:
                i += 1
            elif a[i] > b[j]:
                j += 1
            else:
                if not res or res[-1] != a[i]:
                    res.append(a[i])
                i += 1
                j += 1
        return res
