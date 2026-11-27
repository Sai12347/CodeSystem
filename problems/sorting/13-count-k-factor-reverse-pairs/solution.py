class Solution:
    def countReversePairs(self, nums: List[int], k: int) -> int:
        arr = list(nums)
        tmp = [0] * len(arr)

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and arr[i] > k * arr[j]:
                    j += 1
                cnt += j - (mid + 1)
            i, j, p = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[i] <= arr[j]:
                    tmp[p] = arr[i]
                    i += 1
                else:
                    tmp[p] = arr[j]
                    j += 1
                p += 1
            while i <= mid:
                tmp[p] = arr[i]
                i += 1
                p += 1
            while j <= r:
                tmp[p] = arr[j]
                j += 1
                p += 1
            arr[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, len(arr) - 1)
