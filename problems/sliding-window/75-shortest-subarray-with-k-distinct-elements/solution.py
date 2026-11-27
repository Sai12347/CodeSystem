class Solution:
    def shortestWithKDistinct(self, nums: List[int], k: int) -> int:
        n = len(nums)
        freq = {}
        left = 0
        ans = n + 1
        for right, x in enumerate(nums):
            freq[x] = freq.get(x, 0) + 1
            while len(freq) >= k:
                if right - left + 1 < ans:
                    ans = right - left + 1
                lx = nums[left]
                freq[lx] -= 1
                if freq[lx] == 0:
                    del freq[lx]
                left += 1
        return ans if ans <= n else -1
