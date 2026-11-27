class QueueViaStack:
    def __init__(self) -> None:
        self.stack = []

    def push(self, x: int) -> None:
        self.stack.append(x)

    def pop(self) -> int:
        top = self.stack.pop()
        if not self.stack:
            return top
        res = self.pop()
        self.stack.append(top)
        return res

    def peek(self) -> int:
        top = self.stack.pop()
        if not self.stack:
            self.stack.append(top)
            return top
        res = self.peek()
        self.stack.append(top)
        return res

    def empty(self) -> bool:
        return len(self.stack) == 0
