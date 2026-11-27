class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        target = len(set(nums))
        freq = {}
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            freq[val] = freq.get(val, 0) + 1
            while len(freq) == target:
                ans += n - right
                lv = nums[left]
                freq[lv] -= 1
                if freq[lv] == 0:
                    del freq[lv]
                left += 1
        return ans
