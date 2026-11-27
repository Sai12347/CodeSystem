class Solution:
    def countSizeKSubsets(self, nums: List[int], k: int, target: int) -> int:
        arr = sorted(nums)
        n = len(arr)
        pref = [0] * (n + 1)
        for i, v in enumerate(arr):
            pref[i + 1] = pref[i] + v

        def dfs(idx: int, need: int, rem: int) -> int:
            if need == 0:
                return 1 if rem == 0 else 0
            if n - idx < need:
                return 0
            lo = pref[idx + need] - pref[idx]
            hi = pref[n] - pref[n - need]
            if rem < lo or rem > hi:
                return 0
            return dfs(idx + 1, need - 1, rem - arr[idx]) + dfs(idx + 1, need, rem)

        return dfs(0, k, target)
