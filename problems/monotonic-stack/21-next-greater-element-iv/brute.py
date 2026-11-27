class Solution:
    def secondGreaterElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        for i in range(n):
            v = nums[i]
            cnt = 0
            for j in range(i + 1, n):
                if nums[j] > v:
                    cnt += 1
                    if cnt == 2:
                        res[i] = nums[j]
                        break
        return res
