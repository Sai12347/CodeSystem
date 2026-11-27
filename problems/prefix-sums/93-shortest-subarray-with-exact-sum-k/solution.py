class Solution:
    def shortestSubarraySumK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        last = {0: -1}
        pref = 0
        ans = n + 1
        for i, x in enumerate(nums):
            pref += x
            need = pref - k
            if need in last:
                length = i - last[need]
                if length < ans:
                    ans = length
            last[pref] = i
        return ans if ans <= n else -1
