class Solution:
    def countBoundedPermutations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        if n <= 1:
            return 1
        adj = [
            [j for j in range(n) if j != i and abs(nums[i] - nums[j]) <= k]
            for i in range(n)
        ]
        used = [False] * n

        def dfs(last: int, count: int) -> int:
            if count == n:
                return 1
            total = 0
            for nxt in adj[last]:
                if not used[nxt]:
                    used[nxt] = True
                    total += dfs(nxt, count + 1)
                    used[nxt] = False
            return total

        ans = 0
        for i in range(n):
            used[i] = True
            ans += dfs(i, 1)
            used[i] = False
        return ans
