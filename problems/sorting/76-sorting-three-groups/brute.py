class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 120:
            p1 = [0] * (n + 1)
            p2 = [0] * (n + 1)
            p3 = [0] * (n + 1)
            for i, x in enumerate(nums):
                p1[i + 1] = p1[i] + (1 if x == 1 else 0)
                p2[i + 1] = p2[i] + (1 if x == 2 else 0)
                p3[i + 1] = p3[i] + (1 if x == 3 else 0)
            best = 0
            for i in range(n + 1):
                for j in range(i, n + 1):
                    kept = p1[i] + (p2[j] - p2[i]) + (p3[n] - p3[j])
                    if kept > best:
                        best = kept
            return n - best
        tails = []
        for x in nums:
            idx = bisect.bisect_right(tails, x)
            if idx == len(tails):
                tails.append(x)
            else:
                tails[idx] = x
        return n - len(tails)
