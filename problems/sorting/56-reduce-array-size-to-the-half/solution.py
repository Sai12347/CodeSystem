class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        counts = Counter(arr)
        max_heap = [-c for c in counts.values()]
        heapq.heapify(max_heap)
        target = (len(arr) + 1) // 2
        removed = 0
        sets = 0
        while removed < target:
            removed += -heapq.heappop(max_heap)
            sets += 1
        return sets
