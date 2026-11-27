class Solution:
    def maxNonOverlapping(self, nums: List[int], target: int) -> int:
        last = {0: -1}
        last_cut = -1
        pref = 0
        ans = 0
        for i, x in enumerate(nums):
            pref += x
            need = pref - target
            if need in last and last[need] >= last_cut:
                ans += 1
                last_cut = i
            last[pref] = i
        return ans
