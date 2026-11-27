class Solution:
    def minSetSize(self, arr: List[int]) -> int:
        counts = Counter(arr)
        target = (len(arr) + 1) // 2
        removed = 0
        sets = 0
        while removed < target:
            best_k = max(counts, key=counts.get)
            removed += counts.pop(best_k)
            sets += 1
        return sets
