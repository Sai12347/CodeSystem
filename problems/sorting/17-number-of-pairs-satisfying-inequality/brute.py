class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        n = len(nums1)
        ans = 0
        for i in range(n):
            for j in range(i + 1, n):
                if nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff:
                    ans += 1
        return ans
