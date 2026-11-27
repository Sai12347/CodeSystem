class Solution:
    def punishmentNumber(self, n: int) -> int:
        def can_partition(sq: int, target: int) -> bool:
            if sq < target or target < 0:
                return False
            if sq == target:
                return True
            p = 10
            while p <= sq:
                rem = sq % p
                if rem <= target and can_partition(sq // p, target - rem):
                    return True
                p *= 10
            return False

        total = 0
        for i in range(1, n + 1):
            r = i % 9
            if (r == 0 or r == 1) and can_partition(i * i, i):
                total += i * i
        return total
