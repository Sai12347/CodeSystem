class Solution:
    def threeSumMulti(self, arr: List[int], target: int) -> int:
        MOD = 1_000_000_007
        arr.sort()
        n = len(arr)
        ans = 0
        for i in range(n - 2):
            rem = target - arr[i]
            left, right = i + 1, n - 1
            while left < right:
                s = arr[left] + arr[right]
                if s < rem:
                    left += 1
                elif s > rem:
                    right -= 1
                elif arr[left] != arr[right]:
                    lc = 1
                    while left + 1 < right and arr[left] == arr[left + 1]:
                        lc += 1
                        left += 1
                    rc = 1
                    while right - 1 > left and arr[right] == arr[right - 1]:
                        rc += 1
                        right -= 1
                    ans = (ans + lc * rc) % MOD
                    left += 1
                    right -= 1
                else:
                    m = right - left + 1
                    ans = (ans + m * (m - 1) // 2) % MOD
                    break
        return ans
