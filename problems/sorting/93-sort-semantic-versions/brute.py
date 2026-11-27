class Solution:
    def sortVersions(self, versions: List[str]) -> List[str]:
        from functools import cmp_to_key
        def cmp(a, b):
            pa = [int(x) for x in a.split(".")]
            pb = [int(x) for x in b.split(".")]
            m = max(len(pa), len(pb))
            for i in range(m):
                va = pa[i] if i < len(pa) else 0
                vb = pb[i] if i < len(pb) else 0
                if va != vb:
                    return -1 if va < vb else 1
            if len(a) != len(b):
                return -1 if len(a) < len(b) else 1
            if a != b:
                return -1 if a < b else 1
            return 0
        return sorted(versions, key=cmp_to_key(cmp))
