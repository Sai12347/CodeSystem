class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        s = sorted(arr)
        min_diff = min(s[i + 1] - s[i] for i in range(len(s) - 1))
        return [[s[i], s[i + 1]] for i in range(len(s) - 1) if s[i + 1] - s[i] == min_diff]
