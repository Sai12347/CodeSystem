class Solution:
    def kthSmallest(self, nums: List[int], k: int) -> int:
        arr = list(nums)
        target = k - 1
        lo, hi = 0, len(arr) - 1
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
                return pivot
        return arr[target]
