class Solution:
    def countSubarraysWithAverageK(self, nums: List[int], k: int) -> int:
        cnt = defaultdict(int)
        cnt[0] = 1
        pref = 0
        ans = 0
        for x in nums:
            pref += x - k
            ans += cnt[pref]
            cnt[pref] += 1
        return ans
