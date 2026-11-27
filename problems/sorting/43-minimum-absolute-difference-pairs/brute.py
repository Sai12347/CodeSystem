class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        n = len(arr)
        min_diff = float("inf")
        for i in range(n):
            for j in range(i + 1, n):
                d = abs(arr[i] - arr[j])
                if d < min_diff:
                    min_diff = d
        res = []
        for i in range(n):
            for j in range(i + 1, n):
                if abs(arr[i] - arr[j]) == min_diff:
                    a, b = (arr[i], arr[j]) if arr[i] < arr[j] else (arr[j], arr[i])
                    res.append([a, b])
        res.sort()
        return res
