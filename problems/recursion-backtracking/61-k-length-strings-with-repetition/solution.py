class Solution:
    def kLengthStrings(self, chars: str, k: int) -> List[str]:
        res: List[str] = []
        path: List[str] = []

        def dfs() -> None:
            if len(path) == k:
                res.append("".join(path))
                return
            for ch in chars:
                path.append(ch)
                dfs()
                path.pop()

        dfs()
        return res
