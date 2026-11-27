class Solution:
    def advancePermutations(self, nums: List[int], k: int) -> List[int]:
        a = list(nums)
        n = len(a)
        if n <= 1:
            return a
        for _ in range(k):
            i = n - 2
            while i >= 0 and a[i] >= a[i + 1]:
                i -= 1
            if i >= 0:
                j = n - 1
                while a[j] <= a[i]:
                    j -= 1
                a[i], a[j] = a[j], a[i]
            left, right = i + 1, n - 1
            while left < right:
                a[left], a[right] = a[right], a[left]
                left += 1
                right -= 1
        return a
