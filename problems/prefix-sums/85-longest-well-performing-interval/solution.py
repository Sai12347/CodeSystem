class Solution:
    def longestWPI(self, hours: List[int]) -> int:
        first = {}
        pref = 0
        ans = 0
        for i, h in enumerate(hours):
            pref += 1 if h > 8 else -1
            if pref > 0:
                ans = i + 1
            else:
                if pref - 1 in first:
                    length = i - first[pref - 1]
                    if length > ans:
                        ans = length
                if pref not in first:
                    first[pref] = i
        return ans
