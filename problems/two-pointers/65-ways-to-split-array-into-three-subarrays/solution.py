class Solution:
    def waysToSplit(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        pref = [0] * (n + 1)
        for idx, x in enumerate(nums):
            pref[idx + 1] = pref[idx] + x
        total = pref[n]
        ans = 0
        j_min = 2
        j_max = 2
        for i in range(1, n - 1):
            if j_min < i + 1:
                j_min = i + 1
            while j_min <= n - 1 and pref[j_min] < 2 * pref[i]:
                j_min += 1
            if j_max < j_min:
                j_max = j_min
            while j_max <= n - 1 and 2 * pref[j_max] <= total + pref[i]:
                j_max += 1
            ans = (ans + j_max - j_min) % MOD
        return ans
