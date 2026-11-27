class Solution:
    def maxLength(self, arr: List[str]) -> int:
        n = len(arr)
        best = 0
        for mask in range(1, 1 << n):
            parts = [arr[i] for i in range(n) if (mask >> i) & 1]
            s = "".join(parts)
            if len(s) == len(set(s)) and len(s) > best:
                best = len(s)
        return best
