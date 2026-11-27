class Solution:
    def partitionArray(self, nums: List[int], k: int) -> int:
        s = sorted(nums)
        groups = 1
        start = s[0]
        for x in s:
            if x - start > k:
                groups += 1
                start = x
        return groups
