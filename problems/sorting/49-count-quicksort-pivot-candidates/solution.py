class Solution:
    def countPivotCandidates(self, nums: List[int]) -> int:
        n = len(nums)
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = nums[i] if nums[i] < suffix_min[i + 1] else suffix_min[i + 1]
        count = 0
        prefix_max = -10**18
        for i, x in enumerate(nums):
            left_ok = i == 0 or prefix_max < x
            right_ok = i == n - 1 or x < suffix_min[i + 1]
            if left_ok and right_ok:
                count += 1
            if x > prefix_max:
                prefix_max = x
        return count
