class TwoStackDeque:
    def __init__(self) -> None:
        self.front_st = []
        self.back_st = []

    def pushFront(self, val: int) -> None:
        self.front_st.append(val)

    def pushBack(self, val: int) -> None:
        self.back_st.append(val)

    def _rebalance(self) -> None:
        if not self.front_st and not self.back_st:
            return
        elements = self.front_st[::-1] + self.back_st
        mid = len(elements) // 2
        self.front_st = elements[:mid][::-1]
        self.back_st = elements[mid:]

    def popFront(self) -> int:
        if not self.front_st:
            self._rebalance()
        if not self.front_st:
            return self.back_st.pop() if self.back_st else -1
        return self.front_st.pop()

    def popBack(self) -> int:
        if not self.back_st:
            self._rebalance()
        if not self.back_st:
            return self.front_st.pop() if self.front_st else -1
        return self.back_st.pop()

    def getFront(self) -> int:
        if not self.front_st:
            self._rebalance()
        if not self.front_st:
            return self.back_st[0] if self.back_st else -1
        return self.front_st[-1]

    def getBack(self) -> int:
        if not self.back_st:
            self._rebalance()
        if not self.back_st:
            return self.front_st[0] if self.front_st else -1
        return self.back_st[-1]

    def isEmpty(self) -> bool:
        return len(self.front_st) == 0 and len(self.back_st) == 0
