class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:
        cs = sorted(courses, key=lambda c: c[1])
        # O(n^2) DP: dp[j] = minimum total time to complete j courses
        INF = 10**18
        dp = [0]
        for dur, end in cs:
            dp.append(INF)
            for j in range(len(dp) - 1, 0, -1):
                if dp[j - 1] + dur <= end and dp[j - 1] + dur < dp[j]:
                    dp[j] = dp[j - 1] + dur
            while dp[-1] == INF:
                dp.pop()
        return len(dp) - 1
