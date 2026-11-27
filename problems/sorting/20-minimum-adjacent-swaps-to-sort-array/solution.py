class Solution:
    def minAdjacentSwaps(self, nums: List[int]) -> int:
        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            swaps = sort(l, mid) + sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[k] = arr[i]
                    i += 1
                else:
                    tmp[k] = arr[j]
                    swaps += mid - i + 1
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
            return swaps

        return sort(0, len(arr) - 1)
