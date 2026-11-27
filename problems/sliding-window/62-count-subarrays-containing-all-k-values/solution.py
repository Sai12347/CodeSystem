class Solution:
    def countSubarraysContainingAllK(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if k > n:
            return 0
        freq = [0] * (k + 1)
        covered = 0
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            if 1 <= val <= k:
                if freq[val] == 0:
                    covered += 1
                freq[val] += 1
            while covered == k:
                ans += n - right
                lv = nums[left]
                if 1 <= lv <= k:
                    freq[lv] -= 1
                    if freq[lv] == 0:
                        covered -= 1
                left += 1
        return ans
