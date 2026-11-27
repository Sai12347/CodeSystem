class Solution:
    def maximumWhiteTiles(self, tiles: List[List[int]], carpetLen: int) -> int:
        tiles.sort()
        n = len(tiles)
        cover = 0
        best = 0
        right = 0
        for left in range(n):
            end = tiles[left][0] + carpetLen - 1
            while right < n and tiles[right][1] <= end:
                cover += tiles[right][1] - tiles[right][0] + 1
                right += 1
            if right < n and tiles[right][0] <= end:
                partial = end - tiles[right][0] + 1
                if cover + partial > best:
                    best = cover + partial
            elif cover > best:
                best = cover
            if right > left:
                cover -= tiles[left][1] - tiles[left][0] + 1
            else:
                right = left + 1
        return best
