class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        ans = []
        for s in spells:
            c = 0
            for p in potions:
                if s * p >= success:
                    c += 1
            ans.append(c)
        return ans
