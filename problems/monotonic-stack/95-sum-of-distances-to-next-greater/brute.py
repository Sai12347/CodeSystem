class Solution:
    def sumNextGreaterDistances(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            xi = nums[i]
            for j in range(i + 1, n):
                if nums[j] > xi:
                    ans += j - i
                    break
        return ans
