class Solution:
    def segregateThreeWay(self, nums: List[int]) -> List[int]:
        neg_cnt = 0
        zero_cnt = 0
        for x in nums:
            if x < 0:
                neg_cnt += 1
            elif x == 0:
                zero_cnt += 1
        res = [0] * len(nums)
        p_neg = 0
        p_zero = neg_cnt
        p_pos = neg_cnt + zero_cnt
        for x in nums:
            if x < 0:
                res[p_neg] = x
                p_neg += 1
            elif x == 0:
                res[p_zero] = x
                p_zero += 1
            else:
                res[p_pos] = x
                p_pos += 1
        return res
