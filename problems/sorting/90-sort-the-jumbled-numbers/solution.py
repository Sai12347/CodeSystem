class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        def map_val(x: int) -> int:
            if x == 0:
                return mapping[0]
            res = 0
            place = 1
            while x > 0:
                res += mapping[x % 10] * place
                place *= 10
                x //= 10
            return res

        pairs = [(map_val(x), i, x) for i, x in enumerate(nums)]
        pairs.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in pairs]
