class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        courses_sorted = sorted(courses, key=lambda c: c[1])
        max_heap: List[int] = []
        total = 0
        for dur, end in courses_sorted:
            total += dur
            heapq.heappush(max_heap, -dur)
            if total > end:
                total -= -heapq.heappop(max_heap)
        return len(max_heap)
