class Solution:
    def countSubsetsAtMostK(self, nums: List[int], k: int) -> int:
        def gen(arr: List[int]) -> List[int]:
            res = [0]
            for x in arr:
                res.extend(s + x for s in list(res) if s + x <= k)
            return res

        mid = len(nums) // 2
        left = gen(nums[:mid])
        right = gen(nums[mid:])
        left.sort()
        right.sort()
        total = 0
        j = len(right) - 1
        for a in left:
            while j >= 0 and a + right[j] > k:
                j -= 1
            if j < 0:
                break
            total += j + 1
        return total - 1
