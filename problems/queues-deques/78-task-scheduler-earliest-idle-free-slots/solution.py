class Solution:
    def canFinishTasksWithoutIdle(self, tasks: List[str], n: int) -> bool:
        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for v in counts.values() if v == max_f)
        needed = (max_f - 1) * (n + 1) + max_count
        return needed <= len(tasks)
