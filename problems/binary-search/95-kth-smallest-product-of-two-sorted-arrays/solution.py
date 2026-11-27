class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        m, n = len(nums1), len(nums2)
        neg_end = bisect.bisect_left(nums1, 0)
        pos_start = bisect.bisect_right(nums1, 0)
        zero_cnt = pos_start - neg_end

        corners = [
            nums1[0] * nums2[0],
            nums1[0] * nums2[-1],
            nums1[-1] * nums2[0],
            nums1[-1] * nums2[-1],
        ]
        lo, hi = min(corners), max(corners)

        def count_le(mid: int) -> int:
            cnt = zero_cnt * n if mid >= 0 else 0
            if mid >= 0:
                j = n - 1
                for i in range(pos_start, m):
                    a = nums1[i]
                    while j >= 0 and a * nums2[j] > mid:
                        j -= 1
                    cnt += j + 1
                j = n
                for i in range(neg_end):
                    a = nums1[i]
                    while j > 0 and a * nums2[j - 1] <= mid:
                        j -= 1
                    cnt += n - j
            else:
                j = 0
                for i in range(pos_start, m):
                    a = nums1[i]
                    while j < n and a * nums2[j] <= mid:
                        j += 1
                    cnt += j
                j = 0
                for i in range(neg_end):
                    a = nums1[i]
                    while j < n and a * nums2[j] > mid:
                        j += 1
                    cnt += n - j
            return cnt

        while lo < hi:
            mid = (lo + hi) // 2
            if count_le(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo
