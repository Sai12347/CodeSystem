class Solution:
    def isHappy(self, n: int) -> bool:
        def next_val(x: int) -> int:
            total = 0
            while x > 0:
                x, d = divmod(x, 10)
                total += d * d
            return total

        slow = n
        fast = next_val(n)
        while fast != 1 and slow != fast:
            slow = next_val(slow)
            fast = next_val(next_val(fast))
        return fast == 1
