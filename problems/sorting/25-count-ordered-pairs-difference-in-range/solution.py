class Solution:
    def countPairsInRange(self, nums: List[int], lower: int, upper: int) -> int:
        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            lo = hi = mid + 1
            for i in range(l, mid + 1):
                need_lo = arr[i] + lower
                need_hi = arr[i] + upper
                while lo <= r and arr[lo] < need_lo:
                    lo += 1
                while hi <= r and arr[hi] <= need_hi:
                    hi += 1
                cnt += hi - lo
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = arr[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = arr[j]
                j += 1
                k += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, len(arr) - 1)
