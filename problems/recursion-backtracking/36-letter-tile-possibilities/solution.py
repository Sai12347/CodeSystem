class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        freq = [0] * 26
        for ch in tiles:
            freq[ord(ch) - 65] += 1

        def dfs() -> int:
            total = 0
            for i in range(26):
                if freq[i] > 0:
                    freq[i] -= 1
                    total += 1 + dfs()
                    freq[i] += 1
            return total

        return dfs()
