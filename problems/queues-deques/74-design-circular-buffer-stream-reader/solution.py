class CircularStreamReader:
    def __init__(self, capacity: int) -> None:
        self.cap = capacity
        self.buf = [0] * capacity
        self.r = 0
        self.w = 0
        self.count = 0

    def write(self, val: int) -> bool:
        if self.count == self.cap:
            return False
        self.buf[self.w] = val
        self.w = (self.w + 1) % self.cap
        self.count += 1
        return True

    def read(self) -> int:
        if self.count == 0:
            return -1
        val = self.buf[self.r]
        self.r = (self.r + 1) % self.cap
        self.count -= 1
        return val

    def size(self) -> int:
        return self.count

    def isFull(self) -> bool:
        return self.count == self.cap

    def isEmpty(self) -> bool:
        return self.count == 0
