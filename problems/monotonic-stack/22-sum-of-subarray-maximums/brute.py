class Solution:
    def sumSubarrayMaxs(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        ans = 0
        for i in range(n):
            mx = arr[i]
            for j in range(i, n):
                if arr[j] > mx:
                    mx = arr[j]
                ans = (ans + mx) % MOD
        return ans
