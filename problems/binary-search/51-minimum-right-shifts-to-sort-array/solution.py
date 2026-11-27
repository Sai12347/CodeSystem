class Solution:
    def minimumRightShifts(self, nums: List[int]) -> int:
        n = len(nums)
        drop_idx = -1
        for i in range(n - 1):
            if nums[i] > nums[i + 1]:
                if drop_idx != -1:
                    return -1
                drop_idx = i
        if drop_idx == -1:
            return 0
        if nums[n - 1] < nums[0]:
            return n - 1 - drop_idx
        return -1
