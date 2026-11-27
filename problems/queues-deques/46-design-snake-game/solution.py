from collections import deque
class SnakeGame:
    def __init__(self, width: int, height: int, food: List[List[int]]) -> None:
        self.w = width
        self.h = height
        self.food = food
        self.food_idx = 0
        self.body = deque([(0, 0)])
        self.body_set = {(0, 0)}
        self.score = 0

    def move(self, direction: str) -> int:
        head_r, head_c = self.body[0]
        if direction == "U":
            head_r -= 1
        elif direction == "D":
            head_r += 1
        elif direction == "L":
            head_c -= 1
        elif direction == "R":
            head_c += 1
        if head_r < 0 or head_r >= self.h or head_c < 0 or head_c >= self.w:
            return -1
        if self.food_idx < len(self.food) and self.food[self.food_idx][0] == head_r and self.food[self.food_idx][1] == head_c:
            self.food_idx += 1
            self.score += 1
        else:
            tail = self.body.pop()
            self.body_set.remove(tail)
        if (head_r, head_c) in self.body_set:
            return -1
        self.body.appendleft((head_r, head_c))
        self.body_set.add((head_r, head_c))
        return self.score
