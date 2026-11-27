class Solution:
    def canSortByModKSwaps(self, nums: List[int], k: int) -> bool:
        n = len(nums)
        if k == 1:
            return True
        arr = list(nums)
        for r in range(k):
            group = sorted(arr[r::k])
            arr[r::k] = group
        return all(arr[i] <= arr[i + 1] for i in range(n - 1))
