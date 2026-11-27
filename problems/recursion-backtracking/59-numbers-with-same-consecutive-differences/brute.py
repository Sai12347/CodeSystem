class Solution:
    def numsSameConsecDiff(self, n: int, k: int) -> List[int]:
        cur = list(range(1, 10))
        for _ in range(n - 1):
            nxt = set()
            for num in cur:
                last = num % 10
                for d in range(10):
                    if abs(d - last) == k:
                        nxt.add(num * 10 + d)
            cur = sorted(nxt)
        return cur
