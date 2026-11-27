class Solution:
    def maxStockSpan(self, prices: List[int]) -> int:
        st = []
        best = 0
        for i, p in enumerate(prices):
            while st and prices[st[-1]] <= p:
                st.pop()
            span = i - st[-1] if st else i + 1
            if span > best:
                best = span
            st.append(i)
        return best
