class Solution:
    def forwardStockSpans(self, prices: List[int]) -> List[int]:
        n = len(prices)
        span = [0] * n
        st = []
        for i in range(n - 1, -1, -1):
            p = prices[i]
            while st and prices[st[-1]] <= p:
                st.pop()
            span[i] = st[-1] - i if st else n - i
            st.append(i)
        return span
