class Solution:
    def isArraySpecial(self, nums: List[int], queries: List[List[int]]) -> List[bool]:
        n = len(nums)
        pref = [0] * n
        for i in range(n - 1):
            pref[i + 1] = pref[i] + (1 if (nums[i] & 1) == (nums[i + 1] & 1) else 0)
        return [pref[r] == pref[l] for l, r in queries]
