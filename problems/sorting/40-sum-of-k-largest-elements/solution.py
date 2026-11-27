class Solution:
    def sumKLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if k == 0:
            return 0
        if k == n:
            return sum(nums)
        arr = list(nums)
        target = n - k
        lo, hi = 0, n - 1
        rng = random.Random(42)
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
                break
        return sum(arr[target:])
