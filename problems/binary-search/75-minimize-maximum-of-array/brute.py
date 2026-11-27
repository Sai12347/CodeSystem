class Solution:
    def minimizeArrayValue(self, nums: List[int]) -> int:
        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            need = (pref + i) // (i + 1)
            if need > ans:
                ans = need
        return ans
