class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        heap = [-x for x in gifts]
        heapq.heapify(heap)
        for _ in range(k):
            top = -heap[0]
            if top == 1:
                break
            heapq.heapreplace(heap, -math.isqrt(top))
        return -sum(heap)
