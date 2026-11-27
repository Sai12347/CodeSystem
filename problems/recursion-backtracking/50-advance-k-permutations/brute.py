class Solution:
    def advancePermutations(self, nums: List[int], k: int) -> List[int]:
        def count_perms(cnt: dict) -> int:
            rem = sum(cnt.values())
            ways = math.factorial(rem)
            for v in cnt.values():
                ways //= math.factorial(v)
            return ways

        cnt = Counter(nums)
        total = count_perms(cnt)
        # Compute 0-indexed rank of nums among distinct permutations
        rem_cnt = Counter(nums)
        rank = 0
        for x in nums:
            for v in sorted(rem_cnt):
                if v < x and rem_cnt[v] > 0:
                    rem_cnt[v] -= 1
                    rank += count_perms(rem_cnt)
                    rem_cnt[v] += 1
            rem_cnt[x] -= 1
        target_rank = (rank + k) % total
        # Unrank target_rank
        rem_cnt = Counter(nums)
        res = []
        vals = sorted(rem_cnt)
        for _ in range(len(nums)):
            for v in vals:
                if rem_cnt[v] == 0:
                    continue
                rem_cnt[v] -= 1
                ways = count_perms(rem_cnt)
                if target_rank < ways:
                    res.append(v)
                    break
                target_rank -= ways
                rem_cnt[v] += 1
        return res
