class Solution:
    def threeEqualParts(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ones = sum(arr)
        if ones == 0:
            return [0, 2]
        if ones % 3 != 0:
            return [-1, -1]
        k = ones // 3
        p1 = p2 = p3 = -1
        seen = 0
        for idx, v in enumerate(arr):
            if v == 1:
                seen += 1
                if seen == 1:
                    p1 = idx
                elif seen == k + 1:
                    p2 = idx
                elif seen == 2 * k + 1:
                    p3 = idx
        while p3 < n:
            if arr[p1] != arr[p3] or arr[p2] != arr[p3]:
                return [-1, -1]
            p1 += 1
            p2 += 1
            p3 += 1
        return [p1 - 1, p2]
