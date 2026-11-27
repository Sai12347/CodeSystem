class Solution:
    def countAtLeastKDistinct(self, nums: List[int], k: int) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            seen = set()
            for j in range(i, n):
                seen.add(nums[j])
                if len(seen) >= k:
                    ans += n - j
                    break
        return ans
