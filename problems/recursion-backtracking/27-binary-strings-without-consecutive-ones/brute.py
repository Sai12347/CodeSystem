class Solution:
    def validBinaryStrings(self, n: int) -> List[str]:
        return [f"{m:0{n}b}" for m in range(1 << n) if "11" not in f"{m:0{n}b}"]
