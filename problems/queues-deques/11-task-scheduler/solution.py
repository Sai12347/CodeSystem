class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        from collections import Counter
        counts = Counter(tasks)
        max_f = max(counts.values())
        max_count = sum(1 for c in counts.values() if c == max_f)
        return max(len(tasks), (max_f - 1) * (n + 1) + max_count)
