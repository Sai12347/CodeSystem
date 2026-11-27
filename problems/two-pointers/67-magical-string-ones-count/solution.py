class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 3:
            return 1
        s = [0] * (n + 1)
        s[0], s[1], s[2] = 1, 2, 2
        head = 2
        tail = 3
        num = 1
        ones = 1
        while tail < n:
            for _ in range(s[head]):
                s[tail] = num
                if num == 1 and tail < n:
                    ones += 1
                tail += 1
            num = 3 - num
            head += 1
        return ones
