class Solution:
    def countWindowsFirstIsMax(self, nums: List[int], k: int) -> int:
        dq: deque[int] = deque()
        ans = 0
        for i, x in enumerate(nums):
            while dq and dq[0] <= i - k:
                dq.popleft()
            while dq and nums[dq[-1]] <= x:
                dq.pop()
            dq.append(i)
            if i >= k - 1 and nums[i - k + 1] == nums[dq[0]]:
                ans += 1
        return ans
