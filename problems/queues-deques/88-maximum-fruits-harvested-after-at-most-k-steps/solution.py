class Solution:
    def maxTotalFruits(self, fruits: List[List[int]], startPos: int, k: int) -> int:
        left = 0
        cur_sum = 0
        max_fruits = 0
        def step_cost(l_pos, r_pos):
            return (r_pos - l_pos) + min(abs(startPos - l_pos), abs(startPos - r_pos))

        for right in range(len(fruits)):
            cur_sum += fruits[right][1]
            while left <= right and step_cost(fruits[left][0], fruits[right][0]) > k:
                cur_sum -= fruits[left][1]
                left += 1
            max_fruits = max(max_fruits, cur_sum)
        return max_fruits
