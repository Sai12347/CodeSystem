class Solution:
    def minimumSteps(self, s: str) -> int:
        swaps = 0
        white_pos = 0
        for i, ch in enumerate(s):
            if ch == "0":
                swaps += i - white_pos
                white_pos += 1
        return swaps
