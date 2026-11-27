class Solution:
    def maxSum(self, nums1: List[int], nums2: List[int]) -> int:
        MOD = 10**9 + 7
        i = 0
        j = 0
        n1 = len(nums1)
        n2 = len(nums2)
        s1 = 0
        s2 = 0
        while i < n1 and j < n2:
            if nums1[i] < nums2[j]:
                s1 += nums1[i]
                i += 1
            elif nums1[i] > nums2[j]:
                s2 += nums2[j]
                j += 1
            else:
                best = (s1 if s1 >= s2 else s2) + nums1[i]
                s1 = best
                s2 = best
                i += 1
                j += 1
        while i < n1:
            s1 += nums1[i]
            i += 1
        while j < n2:
            s2 += nums2[j]
            j += 1
        return (s1 if s1 >= s2 else s2) % MOD
