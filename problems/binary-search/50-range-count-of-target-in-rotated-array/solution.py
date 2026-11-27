class Solution:
    def countTargetInRotated(self, nums: List[int], target: int) -> int:
        n = len(nums)
        r = n - 1
        while r > 0 and nums[r] == nums[0]:
            r -= 1
        tail_cnt = n - 1 - r
        if r == 0:
            return n if nums[0] == target else 0

        def count_sorted(l: int, h: int) -> int:
            # Count occurrences of target in sorted nums[l..h] inclusive
            lo, hi = l, h + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid
            first = lo
            lo, hi = first, h + 1
            while lo < hi:
                mid = (lo + hi) // 2
                if nums[mid] <= target:
                    lo = mid + 1
                else:
                    hi = mid
            return lo - first

        ans = tail_cnt if target == nums[0] else 0
        if nums[0] < nums[r]:
            return ans + count_sorted(0, r)

        lo, hi = 0, r
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] >= nums[0]:
                lo = mid + 1
            else:
                hi = mid
        p = lo
        return ans + count_sorted(0, p - 1) + count_sorted(p, r)
