class Solution:
    def countEqualEvensOdds(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            bal = 0
            for j in range(i, n):
                bal += 1 if (nums[j] & 1) == 0 else -1
                if bal == 0:
                    ans += 1
        return ans
