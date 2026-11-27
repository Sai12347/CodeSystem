class Solution:
    def countAtLeastKDistinct(self, nums: List[int], k: int) -> int:
        n = len(nums)
        freq = {}
        left = 0
        ans = 0
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            while len(freq) >= k:
                ans += n - right
                lx = nums[left]
                freq[lx] -= 1
                if freq[lx] == 0:
                    del freq[lx]
                left += 1
        return ans
