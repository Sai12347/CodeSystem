class Solution:
    def countDistinctInWindows(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        counts = defaultdict(int)
        res = []
        for i in range(len(nums)):
            counts[nums[i]] += 1
            if i >= k:
                old = nums[i - k]
                counts[old] -= 1
                if counts[old] == 0:
                    del counts[old]
            if i >= k - 1:
                res.append(len(counts))
        return res
