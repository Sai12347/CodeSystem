class Solution:
    def twoCitySchedCost(self, costs: List[List[int]]) -> int:
        arr = sorted(costs, key=lambda c: c[0] - c[1])
        half = len(arr) // 2
        total = 0
        for i in range(half):
            total += arr[i][0]
        for i in range(half, len(arr)):
            total += arr[i][1]
        return total
