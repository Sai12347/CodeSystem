class Solution:
    def arrayNesting(self, nums: List[int]) -> int:
        best = 0
        for i in range(len(nums)):
            if nums[i] == -1:
                continue
            curr = i
            length = 0
            while nums[curr] != -1:
                nxt = nums[curr]
                nums[curr] = -1
                curr = nxt
                length += 1
            if length > best:
                best = length
        return best
