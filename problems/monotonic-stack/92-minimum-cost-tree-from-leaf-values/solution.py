class Solution:
    def mctFromLeafValues(self, arr: List[int]) -> int:
        res = 0
        st = [10**9]
        for x in arr:
            while st[-1] <= x:
                mid = st.pop()
                res += mid * min(st[-1], x)
            st.append(x)
        while len(st) > 2:
            res += st.pop() * st[-1]
        return res
