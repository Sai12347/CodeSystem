class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        vals = [a * b for a in nums1 for b in nums2]
        vals.sort()
        return vals[k - 1]
