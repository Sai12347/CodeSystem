class Solution:
    def maximumBooks(self, books: List[int]) -> int:
        n = len(books)
        ans = 0
        for r in range(n):
            cur = books[r]
            total = cur
            for i in range(r - 1, -1, -1):
                cur = min(books[i], cur - 1)
                if cur <= 0:
                    break
                total += cur
            if total > ans:
                ans = total
        return ans
