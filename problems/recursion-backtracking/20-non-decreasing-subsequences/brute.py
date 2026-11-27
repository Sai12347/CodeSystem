class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        seen: set[tuple[int, ...]] = set()
        for mask in range(1, 1 << n):
            sub = [nums[i] for i in range(n) if (mask >> i) & 1]
            if len(sub) >= 2 and all(sub[i] <= sub[i + 1] for i in range(len(sub) - 1)):
                seen.add(tuple(sub))
        return [list(t) for t in sorted(seen)]
