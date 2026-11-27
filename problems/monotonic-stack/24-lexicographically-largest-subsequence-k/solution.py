class Solution:
    def largestSubsequence(self, nums: List[int], k: int) -> List[int]:
        rem = len(nums) - k
        st: List[int] = []
        for x in nums:
            while st and rem > 0 and st[-1] < x:
                st.pop()
                rem -= 1
            st.append(x)
        return st[:k]
