class Solution:
    def reorderLogFiles(self, logs: List[str]) -> List[str]:
        from functools import cmp_to_key
        indexed = list(enumerate(logs))
        def cmp(p1, p2):
            i1, s1 = p1
            i2, s2 = p2
            id1, c1 = s1.split(" ", 1)
            id2, c2 = s2.split(" ", 1)
            d1, d2 = c1[0].isdigit(), c2[0].isdigit()
            if not d1 and not d2:
                if c1 != c2:
                    return -1 if c1 < c2 else 1
                if id1 != id2:
                    return -1 if id1 < id2 else 1
                return i1 - i2
            if d1 and d2:
                return i1 - i2
            return 1 if d1 else -1
        indexed.sort(key=cmp_to_key(cmp))
        return [s for _, s in indexed]
