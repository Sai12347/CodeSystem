class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        from functools import cmp_to_key
        m = len(votes[0])
        teams = list(votes[0])
        def cmp(a, b):
            for pos in range(m):
                ca = sum(1 for v in votes if v[pos] == a)
                cb = sum(1 for v in votes if v[pos] == b)
                if ca != cb:
                    return -1 if ca > cb else 1
            return -1 if a < b else (1 if a > b else 0)
        teams.sort(key=cmp_to_key(cmp))
        return "".join(teams)
