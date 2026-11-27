class Solution:
    def cubeSumCycleLength(self, n: int) -> int:
        def next_cube(x: int) -> int:
            total = 0
            while x > 0:
                x, d = divmod(x, 10)
                total += d * d * d
            return total

        slow = next_cube(n)
        fast = next_cube(next_cube(n))
        while slow != fast:
            slow = next_cube(slow)
            fast = next_cube(next_cube(fast))
        length = 1
        curr = next_cube(slow)
        while curr != slow:
            curr = next_cube(curr)
            length += 1
        return length
