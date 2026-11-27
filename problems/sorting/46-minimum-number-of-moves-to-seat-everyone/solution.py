class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        a = sorted(seats)
        b = sorted(students)
        return sum(abs(x - y) for x, y in zip(a, b))
