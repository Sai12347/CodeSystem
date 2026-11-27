class Solution:
    def maxCompatibilitySum(self, students: List[List[int]], mentors: List[List[int]]) -> int:
        m = len(students)
        n = len(students[0])
        best = 0
        for perm in itertools.permutations(range(m)):
            total = 0
            for i, j in enumerate(perm):
                for k in range(n):
                    if students[i][k] == mentors[j][k]:
                        total += 1
            if total > best:
                best = total
        return best
