class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            has_k = False
            bal = 0
            for j in range(i, n):
                if nums[j] == k:
                    has_k = True
                elif nums[j] > k:
                    bal += 1
                else:
                    bal -= 1
                if has_k and (bal == 0 or bal == 1):
                    ans += 1
        return ans
