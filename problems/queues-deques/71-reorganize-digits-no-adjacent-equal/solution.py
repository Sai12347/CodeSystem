class Solution:
    def canReorganizeDigits(self, digits: List[int]) -> bool:
        from collections import Counter
        counts = Counter(digits)
        max_f = max(counts.values())
        return max_f <= (len(digits) + 1) // 2
