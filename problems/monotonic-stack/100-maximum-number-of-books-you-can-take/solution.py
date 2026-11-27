class Solution:
    def maximumBooks(self, books: List[int]) -> int:
        n = len(books)
        dp = [0] * n
        st = []
        ans = 0
        for i, b in enumerate(books):
            key = b - i
            while st and books[st[-1]] - st[-1] >= key:
                st.pop()
            if st:
                j = st[-1]
                cnt = i - j
                dp[i] = dp[j] + cnt * (2 * b - cnt + 1) // 2
            else:
                cnt = i + 1 if i + 1 < b else b
                dp[i] = cnt * (2 * b - cnt + 1) // 2
            if dp[i] > ans:
                ans = dp[i]
            st.append(i)
        return ans
