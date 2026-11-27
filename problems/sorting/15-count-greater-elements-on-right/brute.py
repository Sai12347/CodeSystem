class Solution:
    def countGreaterRight(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        for i in range(n):
            v = nums[i]
            cnt = 0
            for j in range(i + 1, n):
                if nums[j] > v:
                    cnt += 1
            ans[i] = cnt
        return ans
