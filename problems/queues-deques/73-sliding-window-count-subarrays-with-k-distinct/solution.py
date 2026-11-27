class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        from collections import defaultdict
        def at_most(m):
            if m <= 0:
                return 0
            count = defaultdict(int)
            left = 0
            ans = 0
            for right in range(len(nums)):
                count[nums[right]] += 1
                while len(count) > m:
                    count[nums[left]] -= 1
                    if count[nums[left]] == 0:
                        del count[nums[left]]
                    left += 1
                ans += right - left + 1
            return ans
        return at_most(k) - at_most(k - 1)
