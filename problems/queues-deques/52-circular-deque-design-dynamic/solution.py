class DynamicCircularQueue:
    def __init__(self, initialCapacity: int) -> None:
        self.cap = max(1, initialCapacity)
        self.data = [0] * self.cap
        self.head = 0
        self.count = 0

    def push(self, val: int) -> None:
        if self.count == self.cap:
            new_cap = self.cap * 2
            new_data = [0] * new_cap
            for i in range(self.count):
                new_data[i] = self.data[(self.head + i) % self.cap]
            self.data = new_data
            self.head = 0
            self.cap = new_cap
        idx = (self.head + self.count) % self.cap
        self.data[idx] = val
        self.count += 1

    def pop(self) -> int:
        if self.count == 0:
            return -1
        val = self.data[self.head]
        self.head = (self.head + 1) % self.cap
        self.count -= 1
        return val

    def front(self) -> int:
        if self.count == 0:
            return -1
        return self.data[self.head]

    def size(self) -> int:
        return self.count

    def isEmpty(self) -> bool:
        return self.count == 0
