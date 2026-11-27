class Solution:
    def maxMonotonicStackSize(self, nums: List[int]) -> int:
        st = []
        best = 0
        for x in nums:
            while st and st[-1] < x:
                st.pop()
            st.append(x)
            if len(st) > best:
                best = len(st)
        return best
