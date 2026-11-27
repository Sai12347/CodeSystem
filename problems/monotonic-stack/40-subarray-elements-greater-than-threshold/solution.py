class Solution:
    def largestValidSubarray(self, nums: List[int], threshold: int) -> int:
        n = len(nums)
        st: List[int] = []
        best = -1
        for i in range(n + 1):
            cur = nums[i] if i < n else 0
            while st and nums[st[-1]] >= cur:
                h = nums[st.pop()]
                w = i if not st else i - st[-1] - 1
                if h * w > threshold and w > best:
                    best = w
            st.append(i)
        return best
