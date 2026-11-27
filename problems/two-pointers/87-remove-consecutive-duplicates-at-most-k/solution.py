class Solution:
    def keepAtMostK(self, nums: List[int], k: int) -> List[int]:
        write = 0
        for x in nums:
            if write < k or x != nums[write - k]:
                nums[write] = x
                write += 1
        return nums[:write]
