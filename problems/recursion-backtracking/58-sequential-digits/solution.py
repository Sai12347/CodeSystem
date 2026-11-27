class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        digits = "123456789"
        res: List[int] = []
        for length in range(2, 10):
            for start in range(0, 10 - length):
                val = int(digits[start : start + length])
                if low <= val <= high:
                    res.append(val)
        return res
