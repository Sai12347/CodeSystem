class Solution:
    def countSubarraysRangeAtMostK(self, nums: List[int], k: int) -> int:
        max_dq: deque[int] = deque()
        min_dq: deque[int] = deque()
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            while max_dq and nums[max_dq[-1]] <= x:
                max_dq.pop()
            while min_dq and nums[min_dq[-1]] >= x:
                min_dq.pop()
            max_dq.append(right)
            min_dq.append(right)
            while nums[max_dq[0]] - nums[min_dq[0]] > k:
                left += 1
                if max_dq[0] < left:
                    max_dq.popleft()
                if min_dq[0] < left:
                    min_dq.popleft()
            ans += right - left + 1
        return ans
