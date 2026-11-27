class Solution:
    def countEqualEvensOdds(self, nums: List[int]) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1
        bal = 0
        ans = 0
        for x in nums:
            bal += 1 if (x & 1) == 0 else -1
            ans += cnt[bal]
            cnt[bal] += 1
        return ans
