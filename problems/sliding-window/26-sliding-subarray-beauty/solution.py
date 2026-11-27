class Solution:
    def getSubarrayBeauty(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        cnt = [0] * 101
        ans = [0] * (n - k + 1)
        for i, val in enumerate(nums):
            cnt[val + 50] += 1
            if i >= k:
                cnt[nums[i - k] + 50] -= 1
            if i >= k - 1:
                acc = 0
                beauty = 0
                for v in range(50):
                    acc += cnt[v]
                    if acc >= x:
                        beauty = v - 50
                        break
                ans[i - k + 1] = beauty
        return ans
