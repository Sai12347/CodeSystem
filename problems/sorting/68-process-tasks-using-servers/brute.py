class Solution:
    def assignTasks(self, servers: List[int], tasks: List[int]) -> List[int]:
        n = len(servers)
        avail = [0] * n
        ans = []
        t = 0
        for j, dur in enumerate(tasks):
            if j > t:
                t = j
            ready = [i for i in range(n) if avail[i] <= t]
            if not ready:
                t = min(avail)
                ready = [i for i in range(n) if avail[i] <= t]
            best = min(ready, key=lambda i: (servers[i], i))
            avail[best] = t + dur
            ans.append(best)
        return ans
