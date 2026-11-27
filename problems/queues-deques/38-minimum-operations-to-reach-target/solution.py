class Solution:
    def minOperations(self, start: int, target: int) -> int:
        ops = 0
        while target > start:
            if target % 2 == 1:
                target += 1
            else:
                target //= 2
            ops += 1
        return ops + (start - target)
