class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        n = len(nums)
        res = [pivot] * n
        left = 0
        right = n - 1
        for i in range(n):
            if nums[i] < pivot:
                res[left] = nums[i]
                left += 1
            j = n - 1 - i
            if nums[j] > pivot:
                res[right] = nums[j]
                right -= 1
        return res
