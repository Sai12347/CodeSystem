class Solution:
    def countHeapifySwaps(self, nums: List[int]) -> int:
        a = list(nums)
        n = len(a)
        swaps = 0
        for start in range(n // 2 - 1, -1, -1):
            i = start
            while True:
                left = 2 * i + 1
                if left >= n:
                    break
                best = left
                right = left + 1
                if right < n and a[right] < a[left]:
                    best = right
                if a[best] < a[i]:
                    a[i], a[best] = a[best], a[i]
                    swaps += 1
                    i = best
                else:
                    break
        return swaps
