class Solution:
    def maximumRobots(self, chargeTimes: List[int], runningCosts: List[int], budget: int) -> int:
        n = len(chargeTimes)
        ans = 0
        for l in range(n):
            mx = 0
            s = 0
            for r in range(l, n):
                if chargeTimes[r] > mx:
                    mx = chargeTimes[r]
                s += runningCosts[r]
                if mx + (r - l + 1) * s <= budget:
                    if r - l + 1 > ans:
                        ans = r - l + 1
                else:
                    break
        return ans
