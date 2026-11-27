class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        n = len(tasks)
        done = [False] * n
        res = []
        t = 0
        for _ in range(n):
            avail = [i for i in range(n) if not done[i] and tasks[i][0] <= t]
            if not avail:
                t = min(tasks[i][0] for i in range(n) if not done[i])
                avail = [i for i in range(n) if not done[i] and tasks[i][0] <= t]
            best = min(avail, key=lambda i: (tasks[i][1], i))
            done[best] = True
            res.append(best)
            t += tasks[best][1]
        return res
