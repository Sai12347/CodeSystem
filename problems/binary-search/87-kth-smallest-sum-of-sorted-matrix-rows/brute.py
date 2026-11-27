class Solution:
    def kthSmallest(self, mat: List[List[int]], k: int) -> int:
        sums = [0]
        for row in mat:
            nxt = [a + b for a in sums for b in row]
            nxt.sort()
            sums = nxt[:k]
        return sums[k - 1]
