class Solution:
    def largestNumberInKSwaps(self, s: str, k: int) -> str:
        arr = list(s)
        n = len(arr)
        best = [s]

        def dfs(idx: int, rem: int) -> None:
            if rem == 0 or idx >= n - 1:
                return
            max_ch = max(arr[idx:])
            if max_ch == arr[idx]:
                dfs(idx + 1, rem)
                return
            for j in range(n - 1, idx, -1):
                if arr[j] == max_ch:
                    arr[idx], arr[j] = arr[j], arr[idx]
                    cand = "".join(arr)
                    if cand > best[0]:
                        best[0] = cand
                    dfs(idx + 1, rem - 1)
                    arr[idx], arr[j] = arr[j], arr[idx]

        dfs(0, k)
        return best[0]
