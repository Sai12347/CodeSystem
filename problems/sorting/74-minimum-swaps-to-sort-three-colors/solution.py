class Solution:
    def minSwapsThreeColors(self, nums: List[int]) -> int:
        c0 = nums.count(0)
        c1 = nums.count(1)
        m = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        for i, v in enumerate(nums):
            region = 0 if i < c0 else (1 if i < c0 + c1 else 2)
            m[region][v] += 1
        d01 = min(m[0][1], m[1][0])
        d02 = min(m[0][2], m[2][0])
        d12 = min(m[1][2], m[2][1])
        direct = d01 + d02 + d12
        misplaced = m[0][1] + m[0][2] + m[1][0] + m[1][2] + m[2][0] + m[2][1]
        rem = misplaced - 2 * direct
        return direct + 2 * (rem // 3)
