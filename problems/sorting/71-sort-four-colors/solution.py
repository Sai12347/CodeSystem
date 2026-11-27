class Solution:
    def sortFourColors(self, nums: List[int]) -> List[int]:
        a = list(nums)
        p0 = p1 = i = 0
        p3 = len(a) - 1
        while i <= p3:
            val = a[i]
            if val == 3:
                a[i], a[p3] = a[p3], a[i]
                p3 -= 1
            elif val == 2:
                i += 1
            elif val == 1:
                a[i], a[p1] = a[p1], a[i]
                p1 += 1
                i += 1
            else:
                a[i], a[p1] = a[p1], a[i]
                a[p1], a[p0] = a[p0], a[p1]
                p0 += 1
                p1 += 1
                i += 1
        return a
