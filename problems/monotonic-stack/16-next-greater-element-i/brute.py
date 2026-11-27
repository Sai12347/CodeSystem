class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        pos = {v: i for i, v in enumerate(nums2)}
        res = []
        for x in nums1:
            ans = -1
            for j in range(pos[x] + 1, len(nums2)):
                if nums2[j] > x:
                    ans = nums2[j]
                    break
            res.append(ans)
        return res
