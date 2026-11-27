class Solution:
    def countHeapifySwaps(self, nums: List[int]) -> int:
        a = list(nums)
        n = len(a)
        swaps = 0

        def sift(i: int) -> None:
            nonlocal swaps
            left, right = 2 * i + 1, 2 * i + 2
            best = i
            if left < n and a[left] < a[best]:
                best = left
            if right < n and a[right] < a[best]:
                best = right
            if best != i:
                a[i], a[best] = a[best], a[i]
                swaps += 1
                sift(best)

        for i in range(n // 2 - 1, -1, -1):
            sift(i)
        return swaps
