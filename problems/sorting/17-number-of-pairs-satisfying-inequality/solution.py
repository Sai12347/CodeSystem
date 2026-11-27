class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], diff: int) -> int:
        n = len(nums1)
        d = [nums1[i] - nums2[i] for i in range(n)]
        tmp = [0] * n

        def sort(l: int, r: int) -> int:
            if l >= r:
                return 0
            mid = (l + r) // 2
            cnt = sort(l, mid) + sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and d[i] > d[j] + diff:
                    j += 1
                cnt += r - j + 1
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if d[i] <= d[j]:
                    tmp[k] = d[i]
                    i += 1
                else:
                    tmp[k] = d[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = d[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = d[j]
                j += 1
                k += 1
            d[l : r + 1] = tmp[l : r + 1]
            return cnt

        return sort(0, n - 1)
