class Solution:
    def maxStrictlyLargerDistance(self, nums: List[int]) -> int:
        n = len(nums)
        st = []
        for i, x in enumerate(nums):
            if not st or x < nums[st[-1]]:
                st.append(i)
        ans = 0
        for j in range(n - 1, -1, -1):
            x = nums[j]
            while st and nums[st[-1]] < x:
                i = st.pop()
                if j - i > ans:
                    ans = j - i
        return ans
