class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        min_pref = {}
        pref = 0
        best = None
        for x in nums:
            pref_after = pref + x
            for target in (x - k, x + k):
                if target in min_pref:
                    cand = pref_after - min_pref[target]
                    if best is None or cand > best:
                        best = cand
            if x not in min_pref or pref < min_pref[x]:
                min_pref[x] = pref
            pref = pref_after
        return best if best is not None else 0
