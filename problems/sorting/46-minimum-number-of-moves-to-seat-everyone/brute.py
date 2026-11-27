class Solution:
    def minMovesToSeat(self, seats: List[int], students: List[int]) -> int:
        n = len(seats)
        if n <= 10:
            from functools import lru_cache

            @lru_cache(maxsize=None)
            def dp(idx: int, mask: int) -> int:
                if idx == n:
                    return 0
                best = 10**18
                for j in range(n):
                    if not (mask & (1 << j)):
                        cost = abs(seats[idx] - students[j]) + dp(idx + 1, mask | (1 << j))
                        if cost < best:
                            best = cost
                return best

            return dp(0, 0)
        rem_seats = list(seats)
        rem_studs = list(students)
        total = 0
        while rem_seats:
            s = min(rem_seats)
            rem_seats.remove(s)
            t = min(rem_studs)
            rem_studs.remove(t)
            total += abs(s - t)
        return total
