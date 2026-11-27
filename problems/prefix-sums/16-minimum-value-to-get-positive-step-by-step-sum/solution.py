class Solution:
    def minStartValue(self, nums: List[int]) -> int:
        running = 0
        min_pref = 0
        for x in nums:
            running += x
            if running < min_pref:
                min_pref = running
        return 1 - min_pref
