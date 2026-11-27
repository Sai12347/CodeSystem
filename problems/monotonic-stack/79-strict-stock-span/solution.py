class Solution:
    def strictStockSpans(self, prices: List[int]) -> List[int]:
        n = len(prices)
        span = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] < p:
                st.pop()
            span[i] = i - st[-1] if st else i + 1
            st.append(i)
        return span
