class Solution:
    def maximumElementAfterDecrementingAndRearranging(self, arr: List[int]) -> int:
        s = sorted(arr)
        ans = 0
        for x in s:
            if x > ans:
                ans += 1
        return ans
