class Solution:
    def threeWayPartition(self, nums: List[int], low: int, high: int) -> List[int]:
        lt: List[int] = []
        mid: List[int] = []
        gt: List[int] = []
        for x in nums:
            if x < low:
                lt.append(x)
            elif x <= high:
                mid.append(x)
            else:
                gt.append(x)
        return lt + mid + gt
