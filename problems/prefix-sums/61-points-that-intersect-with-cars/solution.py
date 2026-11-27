class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        diff = [0] * 1002
        for s, e in nums:
            diff[s] += 1
            diff[e + 1] -= 1
        cur = 0
        ans = 0
        for i in range(1, 1001):
            cur += diff[i]
            if cur > 0:
                ans += 1
        return ans
