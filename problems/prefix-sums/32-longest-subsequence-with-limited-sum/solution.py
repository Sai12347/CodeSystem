class Solution:
    def answerQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        arr = sorted(nums)
        pref = []
        s = 0
        for x in arr:
            s += x
            pref.append(s)
        return [bisect.bisect_right(pref, q) for q in queries]
