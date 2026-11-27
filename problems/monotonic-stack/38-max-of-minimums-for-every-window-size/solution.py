class Solution:
    def maxOfMinimums(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [-(10**18)] * n
        st: List[int] = []
        for i in range(n + 1):
            while st and (i == n or nums[st[-1]] >= nums[i]):
                mid = st.pop()
                l = st[-1] if st else -1
                span = i - l - 1
                if nums[mid] > res[span - 1]:
                    res[span - 1] = nums[mid]
            st.append(i)
        for k in range(n - 2, -1, -1):
            if res[k + 1] > res[k]:
                res[k] = res[k + 1]
        return res
