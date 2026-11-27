class Solution:
    def successfulPairs(self, spells: List[int], potions: List[int], success: int) -> List[int]:
        sorted_potions = sorted(potions)
        m = len(sorted_potions)
        ans = []
        for s in spells:
            need = (success + s - 1) // s
            idx = bisect.bisect_left(sorted_potions, need)
            ans.append(m - idx)
        return ans
