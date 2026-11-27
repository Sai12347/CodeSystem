class Solution:
    def minOperations(self, nums: List[int], queries: List[int]) -> List[int]:
        arr = sorted(nums)
        n = len(arr)
        pref = [0] * (n + 1)
        for i, v in enumerate(arr):
            pref[i + 1] = pref[i] + v
        total = pref[n]
        ans = []
        for q in queries:
            idx = bisect.bisect_left(arr, q)
            left_cost = q * idx - pref[idx]
            right_cost = (total - pref[idx]) - q * (n - idx)
            ans.append(left_cost + right_cost)
        return ans
