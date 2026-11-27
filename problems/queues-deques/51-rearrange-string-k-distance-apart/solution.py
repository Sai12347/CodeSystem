class Solution:
    def canRearrangeStringKDistance(self, s: str, k: int) -> bool:
        if k <= 1:
            return True
        from collections import Counter, deque
        import heapq
        counts = Counter(s)
        pq = [(-cnt, ch) for ch, cnt in counts.items()]
        heapq.heapify(pq)
        wait_q = deque()
        placed = 0
        while pq or wait_q:
            if wait_q and placed - wait_q[0][2] >= k:
                cnt, ch, _ = wait_q.popleft()
                heapq.heappush(pq, (-cnt, ch))
            if not pq:
                return False
            neg_cnt, ch = heapq.heappop(pq)
            placed += 1
            if -neg_cnt > 1:
                wait_q.append((-neg_cnt - 1, ch, placed))
        return placed == len(s)
