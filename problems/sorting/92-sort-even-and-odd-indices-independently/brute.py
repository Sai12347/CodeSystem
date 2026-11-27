class Solution:
    def sortEvenOdd(self, nums: List[int]) -> List[int]:
        n = len(nums)
        arr = list(nums)
        if n <= 300:
            for i in range(0, n, 2):
                for j in range(i + 2, n, 2):
                    if arr[j] < arr[i]:
                        arr[i], arr[j] = arr[j], arr[i]
            for i in range(1, n, 2):
                for j in range(i + 2, n, 2):
                    if arr[j] > arr[i]:
                        arr[i], arr[j] = arr[j], arr[i]
            return arr
        evens = sorted(arr[i] for i in range(0, n, 2))
        odds = sorted((arr[i] for i in range(1, n, 2)), reverse=True)
        out = []
        for i in range(n):
            out.append(evens[i // 2] if i % 2 == 0 else odds[i // 2])
        return out
