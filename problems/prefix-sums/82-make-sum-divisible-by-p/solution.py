class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        rem = sum(nums) % p
        if rem == 0:
            return 0
        n = len(nums)
        last = {0: -1}
        cur = 0
        ans = n
        for i, x in enumerate(nums):
            cur = (cur + x) % p
            need = (cur - rem) % p
            if need in last:
                length = i - last[need]
                if length < ans:
                    ans = length
            last[cur] = i
        return ans if ans < n else -1
