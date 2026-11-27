class Solution:
    def subsetSumExists(self, nums: List[int], target: int) -> bool:
        if target == 0:
            return True
        arr = sorted((x for x in nums if x <= target), reverse=True)
        n = len(arr)
        suf = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            suf[i] = suf[i + 1] + arr[i]
        if suf[0] < target:
            return False

        @lru_cache(maxsize=None)
        def dfs(idx: int, rem: int) -> bool:
            if rem == 0:
                return True
            if idx == n or rem < 0 or rem > suf[idx]:
                return False
            if arr[idx] <= rem and dfs(idx + 1, rem - arr[idx]):
                return True
            return dfs(idx + 1, rem)

        return dfs(0, target)
