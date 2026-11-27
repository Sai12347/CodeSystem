class Solution:
    def countSubsetsProductAtMostK(self, nums: List[int], k: int) -> int:
        ones = 0
        others: List[int] = []
        for x in nums:
            if x == 1:
                ones += 1
            elif x <= k:
                others.append(x)

        def gen(arr: List[int]) -> List[int]:
            res = [1]
            for x in arr:
                lim = k // x
                res.extend(p * x for p in list(res) if p <= lim)
            return res

        mid = len(others) // 2
        left = gen(others[:mid])
        right = gen(others[mid:])
        left.sort()
        right.sort()
        valid_others = 0
        j = len(right) - 1
        for a in left:
            lim = k // a
            while j >= 0 and right[j] > lim:
                j -= 1
            if j < 0:
                break
            valid_others += j + 1
        return valid_others * (1 << ones) - 1
