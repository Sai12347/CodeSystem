class Solution:
    def mergeKSortedArrays(self, arrays: List[List[int]]) -> List[int]:
        if not arrays:
            return []

        def merge_two(a: List[int], b: List[int]) -> List[int]:
            res = []
            i = j = 0
            na, nb = len(a), len(b)
            while i < na and j < nb:
                if a[i] <= b[j]:
                    res.append(a[i])
                    i += 1
                else:
                    res.append(b[j])
                    j += 1
            if i < na:
                res.extend(a[i:])
            if j < nb:
                res.extend(b[j:])
            return res

        def merge_range(l: int, r: int) -> List[int]:
            if l == r:
                return list(arrays[l])
            mid = (l + r) // 2
            return merge_two(merge_range(l, mid), merge_range(mid + 1, r))

        return merge_range(0, len(arrays) - 1)
