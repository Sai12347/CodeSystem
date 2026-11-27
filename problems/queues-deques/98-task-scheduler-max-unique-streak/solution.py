class Solution:
    def maxUniqueTaskStreak(self, tasks: List[int]) -> int:
        seen = {}
        left = 0
        max_len = 0
        for right, t in enumerate(tasks):
            if t in seen and seen[t] >= left:
                left = seen[t] + 1
            seen[t] = right
            max_len = max(max_len, right - left + 1)
        return max_len
