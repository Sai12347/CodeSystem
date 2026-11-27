class Solution:
    def readBinaryWatch(self, turnedOn: int) -> List[str]:
        res: List[str] = []
        if turnedOn > 8:
            return res
        leds = [8, 4, 2, 1, 32, 16, 8, 4, 2, 1]

        def dfs(idx: int, rem: int, h: int, m: int) -> None:
            if h >= 12 or m >= 60:
                return
            if rem == 0:
                res.append(f"{h}:{m:02d}")
                return
            if 10 - idx < rem:
                return
            if idx < 4:
                dfs(idx + 1, rem - 1, h + leds[idx], m)
            else:
                dfs(idx + 1, rem - 1, h, m + leds[idx])
            dfs(idx + 1, rem, h, m)

        dfs(0, turnedOn, 0, 0)
        return res
