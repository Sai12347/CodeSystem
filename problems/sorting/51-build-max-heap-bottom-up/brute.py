class Solution:
    def buildMaxHeap(self, nums: List[int]) -> List[int]:
        a = list(nums)
        n = len(a)

        def sift_down(i: int) -> None:
            left, right = 2 * i + 1, 2 * i + 2
            best = i
            if left < n and a[left] > a[best]:
                best = left
            if right < n and a[right] > a[best]:
                best = right
            if best != i:
                a[i], a[best] = a[best], a[i]
                sift_down(best)

        for i in range(n // 2 - 1, -1, -1):
            sift_down(i)
        return a
