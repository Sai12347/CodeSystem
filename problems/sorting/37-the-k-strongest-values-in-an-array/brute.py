class Solution:
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        s = sorted(arr)
        m = s[(len(s) - 1) // 2]
        return sorted(arr, key=lambda x: (-abs(x - m), -x))[:k]
