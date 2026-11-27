class Solution:
    def findSmallestMissingBinaryString(self, nums: List[str]) -> str:
        n = len(nums)
        present = set(nums)
        for x in range(n + 1):
            s = format(x, f"0{n}b")
            if s not in present:
                return s
        return "" 
