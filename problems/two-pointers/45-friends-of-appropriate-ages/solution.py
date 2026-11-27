class Solution:
    def numFriendRequests(self, ages: List[int]) -> int:
        ages.sort()
        n = len(ages)
        left = 0
        right = 0
        total = 0
        for age in ages:
            if age < 15:
                continue
            lo = age // 2 + 7
            while left < n and ages[left] <= lo:
                left += 1
            while right < n and ages[right] <= age:
                right += 1
            total += right - left - 1
        return total
