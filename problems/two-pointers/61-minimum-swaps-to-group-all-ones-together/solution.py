class Solution:
    def minSwaps(self, data: List[int]) -> int:
        ones = sum(data)
        if ones <= 1:
            return 0
        curr = 0
        best = 0
        left = 0
        for right, val in enumerate(data):
            curr += val
            if right - left + 1 > ones:
                curr -= data[left]
                left += 1
            if right - left + 1 == ones and curr > best:
                best = curr
        return ones - best
