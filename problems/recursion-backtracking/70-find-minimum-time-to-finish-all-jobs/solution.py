class Solution:
    def minimumTimeRequired(self, jobs: List[int], k: int) -> int:
        arr = sorted(jobs, reverse=True)
        n = len(arr)
        if k == 1:
            return sum(arr)
        if k == n:
            return arr[0]

        def can_finish(limit: int) -> bool:
            loads = [0] * k

            def dfs(idx: int) -> bool:
                if idx == n:
                    return True
                cur = arr[idx]
                for w in range(k):
                    if loads[w] + cur <= limit:
                        loads[w] += cur
                        if dfs(idx + 1):
                            return True
                        loads[w] -= cur
                    if loads[w] == 0 or loads[w] + cur == limit:
                        break
                return False

            return dfs(0)

        lo, hi = arr[0], sum(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if can_finish(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo
