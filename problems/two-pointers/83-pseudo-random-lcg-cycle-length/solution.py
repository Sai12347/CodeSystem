class Solution:
    def lcgCycleLength(self, a: int, c: int, m: int, x0: int) -> int:
        def step(x: int) -> int:
            return (a * x + c) % m

        slow = step(x0)
        fast = step(step(x0))
        while slow != fast:
            slow = step(slow)
            fast = step(step(fast))
        length = 1
        curr = step(slow)
        while curr != slow:
            curr = step(curr)
            length += 1
        return length
