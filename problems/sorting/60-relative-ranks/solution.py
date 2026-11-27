class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        n = len(score)
        heap = [(-score[i], i) for i in range(n)]
        heapq.heapify(heap)
        medals = ("Gold Medal", "Silver Medal", "Bronze Medal")
        ans = [""] * n
        for rank in range(1, n + 1):
            _, idx = heapq.heappop(heap)
            ans[idx] = medals[rank - 1] if rank <= 3 else str(rank)
        return ans
