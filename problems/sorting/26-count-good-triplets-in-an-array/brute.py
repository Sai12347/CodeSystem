class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        pos2 = [0] * n
        for i, v in enumerate(nums2):
            pos2[v] = i
        arr = [pos2[v] for v in nums1]
        ans = 0
        for j in range(1, n - 1):
            vj = arr[j]
            ls = 0
            for i in range(j):
                if arr[i] < vj:
                    ls += 1
            rg = 0
            for k in range(j + 1, n):
                if arr[k] > vj:
                    rg += 1
            ans += ls * rg
        return ans
