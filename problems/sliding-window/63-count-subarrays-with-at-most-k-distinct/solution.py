class Solution:
    def countSubarraysAtMostKDistinct(self, nums: List[int], k: int) -> int:
        if k == 0:
            return 0
        freq = {}
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) > k:
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
            ans += right - left + 1
        return ans
