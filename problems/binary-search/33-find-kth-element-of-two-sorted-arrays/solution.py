class Solution:
    def kthElement(self, nums1: List[int], nums2: List[int], k: int) -> int:
        a, b = nums1, nums2
        if len(a) > len(b):
            a, b = b, a
        m, n = len(a), len(b)
        lo = max(0, k - n)
        hi = min(k, m)
        inf = 10**18
        while lo <= hi:
            i = (lo + hi) // 2
            j = k - i
            a_left = a[i - 1] if i > 0 else -inf
            a_right = a[i] if i < m else inf
            b_left = b[j - 1] if j > 0 else -inf
            b_right = b[j] if j < n else inf
            if a_left <= b_right and b_left <= a_right:
                return max(a_left, b_left)
            if a_left > b_right:
                hi = i - 1
            else:
                lo = i + 1
        return -1
