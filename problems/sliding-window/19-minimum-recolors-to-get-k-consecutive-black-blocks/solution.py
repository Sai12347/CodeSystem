class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        whites = sum(1 for ch in blocks[:k] if ch == "W")
        best = whites
        for i in range(k, len(blocks)):
            if blocks[i] == "W":
                whites += 1
            if blocks[i - k] == "W":
                whites -= 1
            if whites < best:
                best = whites
        return best
