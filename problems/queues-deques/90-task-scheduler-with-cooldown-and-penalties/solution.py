class Solution:
    def minTimeToCompleteTasks(self, tasks: List[int], cooldown: int) -> int:
        last_time = {}
        cur_time = 0
        for t in tasks:
            cur_time += 1
            if t in last_time:
                cur_time = max(cur_time, last_time[t] + cooldown + 1)
            last_time[t] = cur_time
        return cur_time
