class Solution:
    def maxDistance(self, nums1: List[int], nums2: List[int]) -> int:
        i = 0
        j = 0
        n1 = len(nums1)
        n2 = len(nums2)
        best = 0
        while i < n1 and j < n2:
            if nums1[i] <= nums2[j]:
                if j - i > best:
                    best = j - i
                j += 1
            else:
                i += 1
                if j < i:
                    j = i
        return best
