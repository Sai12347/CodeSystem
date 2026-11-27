class Solution:
    def maximumBobPoints(self, numArrows: int, aliceArrows: List[int]) -> int:
        best = 0

        def dfs(sec: int, rem: int, pts: int) -> None:
            nonlocal best
            if pts > best:
                best = pts
            if sec == 0 or pts + sec * (sec + 1) // 2 <= best:
                return
            need = aliceArrows[sec] + 1
            if rem >= need:
                dfs(sec - 1, rem - need, pts + sec)
            dfs(sec - 1, rem, pts)

        dfs(11, numArrows, 0)
        return best
