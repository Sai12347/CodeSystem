class Solution:
    def countGood(self, nums: List[int], k: int) -> int:
        n = len(nums)
        freq = defaultdict(int)
        pairs = 0
        left = 0
        ans = 0
        for right, val in enumerate(nums):
            pairs += freq[val]
            freq[val] += 1
            while pairs >= k:
                ans += n - right
                lv = nums[left]
                freq[lv] -= 1
                pairs -= freq[lv]
                left += 1
        return ans
