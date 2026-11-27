class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        i = 0
        j = 0
        n1 = len(version1)
        n2 = len(version2)
        while i < n1 or j < n2:
            v1 = 0
            while i < n1 and version1[i] != ".":
                v1 = v1 * 10 + (ord(version1[i]) - 48)
                i += 1
            i += 1
            v2 = 0
            while j < n2 and version2[j] != ".":
                v2 = v2 * 10 + (ord(version2[j]) - 48)
                j += 1
            j += 1
            if v1 < v2:
                return -1
            if v1 > v2:
                return 1
        return 0
