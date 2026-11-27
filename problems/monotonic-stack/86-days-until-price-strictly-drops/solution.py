class Solution:
    def daysUntilPriceDrops(self, prices: List[int]) -> List[int]:
        n = len(prices)
        res = [0] * n
        st = []
        for i, p in enumerate(prices):
            while st and prices[st[-1]] > p:
                idx = st.pop()
                res[idx] = i - idx
            st.append(i)
        return res
