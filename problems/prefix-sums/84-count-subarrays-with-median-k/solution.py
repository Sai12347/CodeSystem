class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        pos = nums.index(k)
        left_cnt = defaultdict(int)
        bal = 0
        for i in range(pos, -1, -1):
            if nums[i] > k:
                bal += 1
            elif nums[i] < k:
                bal -= 1
            left_cnt[bal] += 1
        ans = 0
        bal = 0
        for i in range(pos, len(nums)):
            if nums[i] > k:
                bal += 1
            elif nums[i] < k:
                bal -= 1
            ans += left_cnt[-bal] + left_cnt[1 - bal]
        return ans
