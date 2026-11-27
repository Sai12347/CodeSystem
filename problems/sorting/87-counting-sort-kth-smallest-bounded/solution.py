class Solution:
    def kthSmallestBounded(self, nums: List[int], k: int) -> int:
        offset = 1000
        cnt = [0] * 2001
        for x in nums:
            cnt[x + offset] += 1
        seen = 0
        for i, c in enumerate(cnt):
            seen += c
            if seen >= k:
                return i - offset
        return 0
