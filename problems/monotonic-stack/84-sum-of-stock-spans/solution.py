class Solution:
    def sumOfStockSpans(self, prices: List[int]) -> int:
        st = []
        total = 0
        for i, p in enumerate(prices):
            while st and prices[st[-1]] <= p:
                st.pop()
            total += i - st[-1] if st else i + 1
            st.append(i)
        return total
