class Solution:
    def findXSum(self, nums: List[int], k: int, x: int) -> List[int]:
        n = len(nums)
        freq = [0] * 51
        ans = [0] * (n - k + 1)
        for i, val in enumerate(nums):
            freq[val] += 1
            if i >= k:
                freq[nums[i - k]] -= 1
            if i >= k - 1:
                items = [(freq[v], v) for v in range(1, 51) if freq[v] > 0]
                items.sort(reverse=True)
                ans[i - k + 1] = sum(c * v for c, v in items[:x])
        return ans
