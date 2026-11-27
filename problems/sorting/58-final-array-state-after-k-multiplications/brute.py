class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        res = [int(x) for x in nums]
        for _ in range(k):
            best = 0
            for i in range(1, len(res)):
                if res[i] < res[best]:
                    best = i
            res[best] *= multiplier
        return res
