class Solution:
    def minAdjacentSwapsBinary(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 300:
            inv10 = 0
            inv01 = 0
            for i in range(n):
                for j in range(i + 1, n):
                    if nums[i] == 1 and nums[j] == 0:
                        inv10 += 1
                    elif nums[i] == 0 and nums[j] == 1:
                        inv01 += 1
            return min(inv10, inv01)
        z_pos = [i for i, v in enumerate(nums) if v == 0]
        o_pos = [i for i, v in enumerate(nums) if v == 1]
        c0 = sum(p - idx for idx, p in enumerate(z_pos))
        c1 = sum(p - idx for idx, p in enumerate(o_pos))
        return min(c0, c1)
