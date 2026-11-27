class Solution:
    def shortestSubarrayWithAllDistinct(self, nums: List[int]) -> int:
        need = len(set(nums))
        freq: dict[int, int] = {}
        have = 0
        l = 0
        best = len(nums)
        for r, val in enumerate(nums):
            c = freq.get(val, 0)
            if c == 0:
                have += 1
            freq[val] = c + 1
            while have == need:
                if r - l + 1 < best:
                    best = r - l + 1
                out = nums[l]
                freq[out] -= 1
                if freq[out] == 0:
                    have -= 1
                l += 1
        return best
