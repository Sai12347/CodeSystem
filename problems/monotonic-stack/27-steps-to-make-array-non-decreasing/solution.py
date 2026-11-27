class Solution:
    def totalSteps(self, nums: List[int]) -> int:
        st: List[tuple[int, int]] = []
        ans = 0
        for x in nums:
            cur = 0
            while st and st[-1][0] <= x:
                cur = max(cur, st.pop()[1])
            if st:
                cur += 1
            else:
                cur = 0
            if cur > ans:
                ans = cur
            st.append((x, cur))
        return ans
