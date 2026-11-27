class Solution:
    def maxScore(self, nums1: List[int], nums2: List[int], k: int) -> int:
        import heapq
        pairs = sorted(zip(nums2, nums1), reverse=True)
        pq = []
        cur_sum = 0
        max_score = 0
        for n2, n1 in pairs:
            heapq.heappush(pq, n1)
            cur_sum += n1
            if len(pq) > k:
                cur_sum -= heapq.heappop(pq)
            if len(pq) == k:
                max_score = max(max_score, cur_sum * n2)
        return max_score
