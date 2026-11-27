class Solution:
    def sumSmallerAfterSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = [0] * n
        idx = list(range(n))
        tmp = [0] * n

        def sort(l: int, r: int) -> None:
            if l >= r:
                return
            mid = (l + r) // 2
            sort(l, mid)
            sort(mid + 1, r)
            j = mid + 1
            right_sum = 0
            for i in range(l, mid + 1):
                while j <= r and nums[idx[j]] < nums[idx[i]]:
                    right_sum += nums[idx[j]]
                    j += 1
                ans[idx[i]] += right_sum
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
        return ans
