class Solution:
    def longestWithinBudget(self, cost: List[int], maxCost: int) -> int:
        left = 0
        cur = 0
        ans = 0
        for right, c in enumerate(cost):
            cur += c
            while cur > maxCost:
                cur -= cost[left]
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans
