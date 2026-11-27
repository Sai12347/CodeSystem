class Solution:
    def canSortByModKSwaps(self, nums: List[int], k: int) -> bool:
        target = sorted(nums)
        for r in range(k):
            if Counter(nums[r::k]) != Counter(target[r::k]):
                return False
        return True
