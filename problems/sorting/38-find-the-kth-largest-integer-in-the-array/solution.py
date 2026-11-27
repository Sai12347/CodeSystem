class Solution:
    def kthLargestNumber(self, nums: List[str], k: int) -> str:
        arr = list(nums)
        target = k - 1
        lo, hi = 0, len(arr) - 1
        rng = random.Random(42)

        def cmp_num(a: str, b: str) -> int:
            if len(a) != len(b):
                return 1 if len(a) > len(b) else -1
            if a == b:
                return 0
            return 1 if a > b else -1

        while lo <= hi:
            pivot = arr[rng.randint(lo, hi)]
            lt, i, gt = lo, lo, hi
            while i <= gt:
                c = cmp_num(arr[i], pivot)
                if c > 0:
                    arr[lt], arr[i] = arr[i], arr[lt]
                    lt += 1
                    i += 1
                elif c < 0:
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
