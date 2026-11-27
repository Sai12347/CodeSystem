class Solution:
    def validSubarrays(self, nums: List[int]) -> int:
        st: List[int] = []
        ans = 0
        for x in nums:
            while st and st[-1] > x:
                st.pop()
            st.append(x)
            ans += len(st)
        return ans
