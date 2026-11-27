class Solution:
    def duplicateZeros(self, arr: List[int]) -> List[int]:
        n = len(arr)
        dups = 0
        length = n - 1
        left = 0
        while left <= length - dups:
            if arr[left] == 0:
                if left == length - dups:
                    arr[length] = 0
                    length -= 1
                    break
                dups += 1
            left += 1
        last = length - dups
        for i in range(last, -1, -1):
            if arr[i] == 0:
                arr[i + dups] = 0
                dups -= 1
                arr[i + dups] = 0
            else:
                arr[i + dups] = arr[i]
        return arr
