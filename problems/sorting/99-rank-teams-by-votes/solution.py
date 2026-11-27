class Solution:
    def rankTeams(self, votes: List[str]) -> str:
        m = len(votes[0])
        counts = {ch: [0] * m for ch in votes[0]}
        for v in votes:
            for pos, ch in enumerate(v):
                counts[ch][pos] += 1
        teams = sorted(votes[0], key=lambda ch: ([-c for c in counts[ch]], ch))
        return "".join(teams)
