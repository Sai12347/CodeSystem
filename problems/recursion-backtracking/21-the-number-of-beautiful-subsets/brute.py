class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        arr = sorted(nums)
        n = len(arr)
        freq: dict[int, int] = defaultdict(int)

        def dfs(idx: int) -> int:
            if idx == n:
                return 1
            res = dfs(idx + 1)
            v = arr[idx]
            if freq[v - k] == 0:
                freq[v] += 1
                res += dfs(idx + 1)
                freq[v] -= 1
            return res

        return dfs(0) - 1
