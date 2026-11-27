class Solution:
    def canSeePersonsLeft(self, heights: List[int]) -> List[int]:
        n = len(heights)
        res = [0] * n
        st = []
        for i, h in enumerate(heights):
            cnt = 0
            while st and st[-1] < h:
                st.pop()
                cnt += 1
            if st:
                cnt += 1
            res[i] = cnt
            st.append(h)
        return res
