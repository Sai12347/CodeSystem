class Solution:
    def grayCode(self, n: int) -> List[int]:
        def build(bits: int) -> List[int]:
            if bits == 1:
                return [0, 1]
            prev = build(bits - 1)
            high = 1 << (bits - 1)
            return prev + [x | high for x in reversed(prev)]

        return build(n)
