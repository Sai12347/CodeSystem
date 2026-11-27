class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        from collections import deque
        q = deque()
        flips = 0
        for i, x in enumerate(nums):
            while q and q[0] <= i - k:
                q.popleft()
            if (x + len(q)) % 2 == 0:
                if i + k > len(nums):
                    return -1
                flips += 1
                q.append(i)
        return flips
