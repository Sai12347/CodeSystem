class Solution:
    def countPairsInRange(self, nums: List[int], lower: int, upper: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            a = nums[i]
            for j in range(i + 1, n):
                d = nums[j] - a
                if lower <= d <= upper:
                    ans += 1
        return ans
