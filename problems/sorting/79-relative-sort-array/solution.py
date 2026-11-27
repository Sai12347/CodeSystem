class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        cnt = [0] * 1001
        for x in arr1:
            cnt[x] += 1
        res = []
        for x in arr2:
            if cnt[x]:
                res.extend([x] * cnt[x])
                cnt[x] = 0
        for v in range(1001):
            if cnt[v]:
                res.extend([v] * cnt[v])
        return res
