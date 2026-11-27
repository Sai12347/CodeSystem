class Solution:
    def countColorTriplets(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 80:
            ans = 0
            for i in range(n):
                if nums[i] != 0:
                    continue
                for j in range(i + 1, n):
                    if nums[j] != 1:
                        continue
                    for k in range(j + 1, n):
                        if nums[k] == 2:
                            ans += 1
            return ans
        rem2 = nums.count(2)
        seen0 = 0
        ans = 0
        for x in nums:
            if x == 0:
                seen0 += 1
            elif x == 1:
                ans += seen0 * rem2
            else:
                rem2 -= 1
        return ans
