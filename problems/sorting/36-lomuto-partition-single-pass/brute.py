class Solution:
    def lomutoPartition(self, nums: List[int]) -> List[int]:
        arr = list(nums)
        n = len(arr)
        pivot = arr[-1]
        store = 0
        for j in range(n - 1):
            if arr[j] <= pivot:
                arr[store], arr[j] = arr[j], arr[store]
                store += 1
        arr[store], arr[-1] = arr[-1], arr[store]
        assert arr[store] == pivot
        assert all(x <= pivot for x in arr[:store])
        assert all(x > pivot for x in arr[store + 1:])
        return arr
