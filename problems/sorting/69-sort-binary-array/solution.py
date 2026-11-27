class Solution:
    def sortBinaryArray(self, nums: List[int]) -> List[int]:
        a = list(nums)
        lo = 0
        for i in range(len(a)):
            if a[i] == 0:
                a[lo], a[i] = a[i], a[lo]
                lo += 1
        return a
