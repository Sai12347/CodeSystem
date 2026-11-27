class Solution:
    def generateBinaryStrings(self, n: int) -> List[str]:
        return [f"{m:0{n}b}" for m in range(1 << n)]
