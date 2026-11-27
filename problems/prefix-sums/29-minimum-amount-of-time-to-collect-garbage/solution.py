class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
        last_m = last_p = last_g = 0
        pickup = 0
        for i, g in enumerate(garbage):
            pickup += len(g)
            if "M" in g:
                last_m = i
            if "P" in g:
                last_p = i
            if "G" in g:
                last_g = i
        total = pickup
        pref = 0
        for i, t in enumerate(travel, 1):
            pref += t
            if i == last_m:
                total += pref
            if i == last_p:
                total += pref
            if i == last_g:
                total += pref
        return total
