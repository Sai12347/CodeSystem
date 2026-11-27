class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        n = len(num)
        MAX_INT = (1 << 31) - 1
        all_valid: List[List[int]] = []

        def dfs(idx: int, path: List[int]) -> None:
            if idx == n:
                if len(path) >= 3:
                    all_valid.append(path.copy())
                return
            for end in range(idx + 1, min(idx + 11, n + 1)):
                if num[idx] == "0" and end - idx > 1:
                    break
                val = int(num[idx:end])
                if val > MAX_INT:
                    break
                if len(path) < 2:
                    path.append(val)
                    dfs(end, path)
                    path.pop()
                else:
                    target = path[-2] + path[-1]
                    if val == target:
                        path.append(val)
                        dfs(end, path)
                        path.pop()
                    elif val > target:
                        break

        dfs(0, [])
        return min(all_valid) if all_valid else []
