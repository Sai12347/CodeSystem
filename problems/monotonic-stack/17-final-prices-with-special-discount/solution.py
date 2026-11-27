class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        res = list(prices)
        st: List[int] = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] >= p:
                res[st.pop()] -= p
            st.append(i)
        return res
