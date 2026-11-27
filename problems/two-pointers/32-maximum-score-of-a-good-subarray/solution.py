class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        n = len(nums)
        left = right = k
        cur_min = nums[k]
        best = cur_min
        while left > 0 or right < n - 1:
            if left == 0:
                right += 1
                if nums[right] < cur_min:
                    cur_min = nums[right]
            elif right == n - 1:
                left -= 1
                if nums[left] < cur_min:
                    cur_min = nums[left]
            elif nums[left - 1] >= nums[right + 1]:
                left -= 1
                if nums[left] < cur_min:
                    cur_min = nums[left]
            else:
                right += 1
                if nums[right] < cur_min:
                    cur_min = nums[right]
            score = cur_min * (right - left + 1)
            if score > best:
                best = score
        return best
