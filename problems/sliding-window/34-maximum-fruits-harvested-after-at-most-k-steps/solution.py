class Solution:
    def maxTotalFruits(self, fruits: List[List[int]], startPos: int, k: int) -> int:
        def min_steps(l: int, r: int) -> int:
            pl, pr = fruits[l][0], fruits[r][0]
            return (pr - pl) + min(abs(startPos - pl), abs(startPos - pr))

        l = 0
        total = 0
        best = 0
        for r in range(len(fruits)):
            total += fruits[r][1]
            while l <= r and min_steps(l, r) > k:
                total -= fruits[l][1]
                l += 1
            if total > best:
                best = total
        return best
