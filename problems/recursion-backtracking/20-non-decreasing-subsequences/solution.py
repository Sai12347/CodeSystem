class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        res: List[List[int]] = []
        path: List[int] = []
        n = len(nums)

        def dfs(start: int) -> None:
            if len(path) >= 2:
                res.append(path.copy())
            used: set[int] = set()
            for i in range(start, n):
                v = nums[i]
                if v in used:
                    continue
                if path and v < path[-1]:
                    continue
                used.add(v)
                path.append(v)
                dfs(i + 1)
                path.pop()

        dfs(0)
        return res
