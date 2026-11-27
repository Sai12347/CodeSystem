class Solution:
    def cartesianTreeParents(self, nums: List[int]) -> List[int]:
        n = len(nums)
        parent = [-1] * n
        st: List[int] = []
        for i, x in enumerate(nums):
            last = -1
            while st and nums[st[-1]] < x:
                last = st.pop()
            if st:
                parent[i] = st[-1]
            if last != -1:
                parent[last] = i
            st.append(i)
        return parent
