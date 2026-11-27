class Solution:
    def reverseFirstK(self, nums: List[int], k: int) -> List[int]:
        return nums[:k][::-1] + nums[k:]
