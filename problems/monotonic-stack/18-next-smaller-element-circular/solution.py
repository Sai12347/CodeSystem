class Solution:
    def nextSmallerCircular(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-1] * n
        st: List[int] = []
        for i in range(2 * n):
            cur = nums[i % n]
            while st and nums[st[-1]] > cur:
                res[st.pop()] = cur
            if i < n:
                st.append(i)
        return res
