class Solution:
    def partitionArray(self, nums: List[int], k: int) -> int:
        rem = list(nums)
        groups = 0
        while rem:
            m = min(rem)
            rem = [x for x in rem if x > m + k]
            groups += 1
        return groups
