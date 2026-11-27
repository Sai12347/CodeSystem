class Solution:
    def sortTransformedArray(self, nums: List[int], a: int, b: int, c: int) -> List[int]:
        n = len(nums)
        res = [0] * n
        left = 0
        right = n - 1
        idx = n - 1 if a >= 0 else 0
        while left <= right:
            lv = a * nums[left] * nums[left] + b * nums[left] + c
            rv = a * nums[right] * nums[right] + b * nums[right] + c
            if a >= 0:
                if lv >= rv:
                    res[idx] = lv
                    left += 1
                else:
                    res[idx] = rv
                    right -= 1
                idx -= 1
            else:
                if lv <= rv:
                    res[idx] = lv
                    left += 1
                else:
                    res[idx] = rv
                    right -= 1
                idx += 1
        return res
