class Solution:
    def sumSubarrayMaxs(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        st: List[int] = []
        ans = 0
        for i in range(n + 1):
            while st and (i == n or arr[st[-1]] <= arr[i]):
                mid = st.pop()
                left = mid - (st[-1] if st else -1)
                right = i - mid
                ans = (ans + arr[mid] * left * right) % MOD
            st.append(i)
        return ans
