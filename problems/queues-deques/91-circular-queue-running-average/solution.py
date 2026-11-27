class CircularMovingAverage:
    def __init__(self, size: int) -> None:
        self.size = size
        self.buf = [0] * size
        self.head = 0
        self.count = 0
        self.total = 0

    def next(self, val: int) -> float:
        if self.count == self.size:
            self.total -= self.buf[self.head]
        else:
            self.count += 1
        self.buf[self.head] = val
        self.total += val
        self.head = (self.head + 1) % self.size
        return self.total / self.count
