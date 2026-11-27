class Solution:
    def countKnightPaths(self, rows: int, cols: int, startRow: int, startCol: int, k: int) -> int:
        moves = ((-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1))
        layer = [(startRow, startCol, 1 << (startRow * cols + startCol))]
        for _ in range(k):
            nxt = []
            for r, c, mask in layer:
                for dr, dc in moves:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        bit = 1 << (nr * cols + nc)
                        if not (mask & bit):
                            nxt.append((nr, nc, mask | bit))
            layer = nxt
        return len(layer)
