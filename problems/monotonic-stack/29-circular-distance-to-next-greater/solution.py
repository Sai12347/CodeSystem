class Solution:
    def circularDistanceToNextGreater(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        st: List[int] = []
        for i in range(2 * n):
            cur = nums[i % n]
            while st and nums[st[-1]] < cur:
                idx = st.pop()
                res[idx] = i - idx
            if i < n:
                st.append(i)
        return res
