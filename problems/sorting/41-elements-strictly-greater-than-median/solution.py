class Solution:
    def greaterThanMedian(self, nums: List[int]) -> List[int]:
        arr = list(nums)
        n = len(arr)
        target = (n - 1) // 2
        lo, hi = 0, n - 1
        rng = random.Random(42)
        median = arr[0]
        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                if arr[i] < pivot:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif arr[i] > pivot:
                    arr[i], arr[gt] = arr[gt], arr[i]
                    gt -= 1
                else:
                    i += 1
            if target < lt:
                hi = lt - 1
            elif target > gt:
                lo = gt + 1
            else:
                median = pivot
                break
        res = [x for x in arr if x > median]
        res.sort()
        return res
