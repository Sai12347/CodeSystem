class Solution:
    def rangeSumQueries(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        pref = [0] * (len(nums) + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        return [pref[r + 1] - pref[l] for l, r in queries]
