class Solution:
    def maximumRequests(self, n: int, requests: List[List[int]]) -> int:
        m = len(requests)
        best = 0
        for mask in range(1 << m):
            cnt = mask.bit_count()
            if cnt <= best:
                continue
            bal = [0] * n
            for i in range(m):
                if (mask >> i) & 1:
                    bal[requests[i][0]] -= 1
                    bal[requests[i][1]] += 1
            if all(x == 0 for x in bal):
                best = cnt
        return best
