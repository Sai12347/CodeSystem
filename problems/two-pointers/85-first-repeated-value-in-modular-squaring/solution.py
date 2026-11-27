class Solution:
    def modSquareCycleLength(self, x0: int, c: int, m: int) -> int:
        def step(x: int) -> int:
            return (x * x + c) % m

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
