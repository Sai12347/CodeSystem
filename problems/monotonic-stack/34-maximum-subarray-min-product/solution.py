class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        pref = [0] * (n + 1)
        for i, x in enumerate(nums):
            pref[i + 1] = pref[i] + x
        st: List[int] = []
        best = 0
        for i in range(n + 1):
            cur = nums[i] if i < n else 0
            while st and nums[st[-1]] >= cur:
                mid = st.pop()
                l = st[-1] + 1 if st else 0
                prod = nums[mid] * (pref[i] - pref[l])
                if prod > best:
                    best = prod
            st.append(i)
        return best % MOD
