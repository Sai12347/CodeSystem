class Solution:
    def countSubsetsAtMostK(self, nums: List[int], k: int) -> int:
        dp: dict[int, int] = {0: 1}
        for x in nums:
            nxt = dict(dp)
            for s, c in dp.items():
                ns = s + x
                if ns <= k:
                    nxt[ns] = nxt.get(ns, 0) + c
            dp = nxt
        return sum(dp.values()) - 1
