class Solution:
    def partitionDisjoint(self, nums: List[int]) -> int:
        left_max = nums[0]
        curr_max = nums[0]
        partition_idx = 0
        for i in range(1, len(nums)):
            if nums[i] > curr_max:
                curr_max = nums[i]
            if nums[i] < left_max:
                left_max = curr_max
                partition_idx = i
        return partition_idx + 1
