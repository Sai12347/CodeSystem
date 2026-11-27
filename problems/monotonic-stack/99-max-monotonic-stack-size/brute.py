class Solution:
    def maxMonotonicStackSize(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 350:
            best = 0
            for k in range(n):
                cnt = 0
                suf = -10**18
                for i in range(k, -1, -1):
                    if nums[i] >= suf:
                        cnt += 1
                        suf = nums[i]
                if cnt > best:
                    best = cnt
            return best
        dq = deque()
        best = 0
        for x in nums:
            while dq and dq[-1] < x:
                dq.pop()
            dq.append(x)
            if len(dq) > best:
                best = len(dq)
        return best
