class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        return sum(len(set(itertools.permutations(tiles, r))) for r in range(1, len(tiles) + 1))
