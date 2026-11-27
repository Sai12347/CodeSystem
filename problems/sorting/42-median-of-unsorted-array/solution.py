class Solution:
    def findMedian(self, nums: List[int]) -> float:
        import random

        a = list(nums)
        n = len(a)
        rng = random.Random(42)

        def quickselect(k: int) -> int:
            lo, hi = 0, n - 1
            while lo <= hi:
                pivot = a[rng.randint(lo, hi)]
                lt, i, gt = lo, lo, hi
                while i <= gt:
                    if a[i] < pivot:
                        a[lt], a[i] = a[i], a[lt]
                        lt += 1
                        i += 1
                    elif a[i] > pivot:
                        a[i], a[gt] = a[gt], a[i]
                        gt -= 1
                    else:
                        i += 1
                if k < lt:
                    hi = lt - 1
                elif k > gt:
                    lo = gt + 1
                else:
                    return a[k]
            return a[k]

        if n % 2 == 1:
            return float(quickselect(n // 2))
        left = quickselect(n // 2 - 1)
        right = quickselect(n // 2)
        return (left + right) / 2.0
