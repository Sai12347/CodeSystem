class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        diff = [0] * 101
        for birth, death in logs:
            diff[birth - 1950] += 1
            diff[death - 1950] -= 1
        best_year = 1950
        best_pop = 0
        cur = 0
        for i in range(101):
            cur += diff[i]
            if cur > best_pop:
                best_pop = cur
                best_year = 1950 + i
        return best_year
