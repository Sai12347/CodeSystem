class Solution:
    def findPrefixScore(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        mx = 0
        running = 0
        for i, x in enumerate(nums):
            if x > mx:
                mx = x
            running += x + mx
            ans[i] = running
        return ans
