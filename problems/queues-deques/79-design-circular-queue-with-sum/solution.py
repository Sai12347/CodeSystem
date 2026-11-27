class CircularQueueWithSum:
    def __init__(self, k: int) -> None:
        self.k = k
        self.data = [0] * k
        self.head = 0
        self.count = 0
        self.total = 0

    def enQueue(self, value: int) -> bool:
        if self.count == self.k:
            return False
        tail = (self.head + self.count) % self.k
        self.data[tail] = value
        self.count += 1
        self.total += value
        return True

    def deQueue(self) -> bool:
        if self.count == 0:
            return False
        self.total -= self.data[self.head]
        self.head = (self.head + 1) % self.k
        self.count -= 1
        return True

    def sum(self) -> int:
        return self.total

    def front(self) -> int:
        return self.data[self.head] if self.count > 0 else -1

    def rear(self) -> int:
        if self.count == 0:
            return -1
        tail = (self.head + self.count - 1) % self.k
        return self.data[tail]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.k
