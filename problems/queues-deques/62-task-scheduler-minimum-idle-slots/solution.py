class Solution:
    def minIdleSlots(self, tasks: List[str], n: int) -> int:
        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for v in counts.values() if v == max_f)
        part_count = max_f - 1
        part_length = n - (max_count - 1)
        empty_slots = part_count * part_length
        available_tasks = len(tasks) - max_f * max_count
        idles = max(0, empty_slots - available_tasks)
        return idles
