class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        groups: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
        for x in nums:
            groups[x % k][x] += 1

        total = 1
        for bucket in groups.values():
            keys = sorted(bucket)
            skip = 1
            take = 0
            prev = None
            for v in keys:
                ways = (1 << bucket[v]) - 1
                prev_total = skip + take
                if prev is not None and v - prev == k:
                    new_take = skip * ways
                else:
                    new_take = prev_total * ways
                skip = prev_total
                take = new_take
                prev = v
            total *= skip + take
        return total - 1
