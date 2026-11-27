class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        n = len(nums)
        diff = [0] * (n + 1)
        cur_flip = 0
        ans = 0
        for i, v in enumerate(nums):
            cur_flip ^= diff[i]
            if (v ^ cur_flip) == 0:
                if i + k > n:
                    return -1
                ans += 1
                cur_flip ^= 1
                diff[i + k] ^= 1
        return ans
