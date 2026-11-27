class Solution:
    def maxProfitWithinKDays(self, prices: List[int], k: int) -> int:
        dq: deque[int] = deque()
        best = 0
        for j, p in enumerate(prices):
            while dq and dq[0] < j - k:
                dq.popleft()
            if dq:
                profit = p - prices[dq[0]]
                if profit > best:
                    best = profit
            while dq and prices[dq[-1]] >= p:
                dq.pop()
            dq.append(j)
        return best
