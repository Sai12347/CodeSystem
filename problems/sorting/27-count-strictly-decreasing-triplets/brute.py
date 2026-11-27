class Solution:
    def countDecreasingTriplets(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for j in range(1, n - 1):
            vj = nums[j]
            lg = 0
            for i in range(j):
                if nums[i] > vj:
                    lg += 1
            rs = 0
            for k in range(j + 1, n):
                if nums[k] < vj:
                    rs += 1
            ans += lg * rs
        return ans
