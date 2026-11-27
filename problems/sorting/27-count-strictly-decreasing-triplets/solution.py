class Solution:
    def countDecreasingTriplets(self, nums: List[int]) -> int:
        n = len(nums)
        left_greater = [0] * n
        right_smaller = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            j = mid + 1
            for i in range(l, mid + 1):
                while j <= r and nums[idx[j]] < nums[idx[i]]:
                    j += 1
                right_smaller[idx[i]] += j - (mid + 1)
            i = l
            for j in range(mid + 1, r + 1):
                while i <= mid and nums[idx[i]] <= nums[idx[j]]:
                    i += 1
                left_greater[idx[j]] += mid - i + 1
            i, j, k = l, mid + 1, l
            while i <= mid and j <= r:
                if nums[idx[i]] <= nums[idx[j]]:
                    tmp[k] = idx[i]
                    i += 1
                else:
                    tmp[k] = idx[j]
                    j += 1
                k += 1
            while i <= mid:
                tmp[k] = idx[i]
                i += 1
                k += 1
            while j <= r:
                tmp[k] = idx[j]
                j += 1
                k += 1
            idx[l : r + 1] = tmp[l : r + 1]

        sort(0, n - 1)
        ans = 0
        for j in range(n):
            ans += left_greater[j] * right_smaller[j]
        return ans
