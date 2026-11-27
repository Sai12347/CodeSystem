class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        import bisect
        win = sorted(nums[:k])
        res = []
        is_odd = (k % 2 == 1)
        mid = k // 2
        for i in range(k, len(nums) + 1):
            if is_odd:
                res.append(float(win[mid]))
            else:
                res.append((win[mid - 1] + win[mid]) / 2.0)
            if i < len(nums):
                old = nums[i - k]
                idx = bisect.bisect_left(win, old)
                win.pop(idx)
                bisect.insort(win, nums[i])
        return res
