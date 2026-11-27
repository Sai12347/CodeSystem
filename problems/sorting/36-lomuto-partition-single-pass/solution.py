class Solution:
    def lomutoPartition(self, nums: List[int]) -> List[int]:
        arr = list(nums)
        n = len(arr)
        pivot = arr[n - 1]
        store = 0
        for j in range(n - 1):
            if arr[j] <= pivot:
                arr[store], arr[j] = arr[j], arr[store]
                store += 1
        arr[store], arr[n - 1] = arr[n - 1], arr[store]
        return arr
