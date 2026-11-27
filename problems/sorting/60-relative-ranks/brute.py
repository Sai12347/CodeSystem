class Solution:
    def findRelativeRanks(self, score: List[int]) -> List[str]:
        medals = ("Gold Medal", "Silver Medal", "Bronze Medal")
        ans = []
        for x in score:
            rank = 1 + sum(1 for y in score if y > x)
            ans.append(medals[rank - 1] if rank <= 3 else str(rank))
        return ans
