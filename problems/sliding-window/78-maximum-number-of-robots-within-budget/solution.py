class Solution:
    def maximumRobots(self, chargeTimes: List[int], runningCosts: List[int], budget: int) -> int:
        dq = deque()
        left = 0
        run_sum = 0
        ans = 0
        for right in range(len(chargeTimes)):
            while dq and chargeTimes[dq[-1]] <= chargeTimes[right]:
                dq.pop()
            dq.append(right)
            run_sum += runningCosts[right]
            while left <= right and chargeTimes[dq[0]] + (right - left + 1) * run_sum > budget:
                run_sum -= runningCosts[left]
                if dq[0] == left:
                    dq.popleft()
                left += 1
            if right - left + 1 > ans:
                ans = right - left + 1
        return ans
