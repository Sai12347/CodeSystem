class Solution:
    def longestValidSubarray(self, nums: List[int]) -> int:
        max_d = deque()
        min_d = deque()
        l = 0
        best = 0
        for r, val in enumerate(nums):
            while max_d and nums[max_d[-1]] <= val:
                max_d.pop()
            max_d.append(r)
            while min_d and nums[min_d[-1]] >= val:
                min_d.pop()
            min_d.append(r)
            while nums[max_d[0]] > 2 * nums[min_d[0]]:
                l += 1
                if max_d[0] < l:
                    max_d.popleft()
                if min_d[0] < l:
                    min_d.popleft()
            if r - l + 1 > best:
                best = r - l + 1
        return best
