class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
        n = len(colors)
        total = 0
        i = 0
        while i < n:
            j = i
            run_sum = 0
            run_max = 0
            while j < n and colors[j] == colors[i]:
                t = neededTime[j]
                run_sum += t
                if t > run_max:
                    run_max = t
                j += 1
            total += run_sum - run_max
            i = j
        return total
