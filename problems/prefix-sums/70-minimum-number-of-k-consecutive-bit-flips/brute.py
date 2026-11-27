class Solution:
    def minKBitFlips(self, nums: List[int], k: int) -> int:
        arr = list(nums)
        n = len(arr)
        ans = 0
        for i in range(n):
            if arr[i] == 0:
                if i + k > n:
                    return -1
                ans += 1
                for j in range(i, i + k):
                    arr[j] ^= 1
        return ans
