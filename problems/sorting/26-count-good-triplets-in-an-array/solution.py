class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        pos2 = [0] * n
        for i, v in enumerate(nums2):
            pos2[v] = i
        arr = [pos2[v] for v in nums1]

        left_smaller = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if arr[idx[i]] < arr[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    left_smaller[idx[j]] += i - l
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                left_smaller[idx[j]] += mid - l + 1
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        ans = 0
        for j in range(n):
            ls = left_smaller[j]
            right_smaller = arr[j] - ls
            rg = (n - 1 - j) - right_smaller
            ans += ls * rg
        return ans
