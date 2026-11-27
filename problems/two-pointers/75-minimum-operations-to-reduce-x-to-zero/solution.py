class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        total = sum(nums)
        target = total - x
        n = len(nums)
        if target < 0:
            return -1
        if target == 0:
            return n
        left = 0
        curr = 0
        best = -1
        for right, val in enumerate(nums):
            curr += val
            while curr > target and left <= right:
                curr -= nums[left]
                left += 1
            if curr == target:
                length = right - left + 1
                if length > best:
                    best = length
        return -1 if best == -1 else n - best
