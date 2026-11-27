class Solution:
    def countMonotonicPops(self, nums: List[int]) -> int:
        st = []
        pops = 0
        for x in nums:
            while st and st[-1] < x:
                st.pop()
                pops += 1
            st.append(x)
        return pops
