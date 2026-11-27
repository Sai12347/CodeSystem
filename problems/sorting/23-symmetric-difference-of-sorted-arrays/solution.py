class Solution:
    def symmetricDifference(self, a: List[int], b: List[int]) -> List[int]:
        res: List[int] = []
        i = j = 0
        na, nb = len(a), len(b)
        while i < na and j < nb:
            if a[i] < b[j]:
                if not res or res[-1] != a[i]:
                    res.append(a[i])
                i += 1
            elif a[i] > b[j]:
                if not res or res[-1] != b[j]:
                    res.append(b[j])
                j += 1
            else:
                v = a[i]
                while i < na and a[i] == v:
                    i += 1
                while j < nb and b[j] == v:
                    j += 1
        while i < na:
            if not res or res[-1] != a[i]:
                res.append(a[i])
            i += 1
        while j < nb:
            if not res or res[-1] != b[j]:
                res.append(b[j])
            j += 1
        return res
