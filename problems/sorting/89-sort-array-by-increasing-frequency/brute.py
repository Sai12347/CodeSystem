class Solution:
    def frequencySort(self, nums: List[int]) -> List[int]:
        freq = Counter(nums)
        buckets = defaultdict(list)
        for v, f in freq.items():
            buckets[f].append(v)
        out = []
        for f in range(1, len(nums) + 1):
            for v in sorted(buckets[f], reverse=True):
                out.extend([v] * f)
        return out
