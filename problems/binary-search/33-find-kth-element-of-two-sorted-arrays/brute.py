class Solution:
    def kthElement(self, nums1: List[int], nums2: List[int], k: int) -> int:
        return sorted(nums1 + nums2)[k - 1]
