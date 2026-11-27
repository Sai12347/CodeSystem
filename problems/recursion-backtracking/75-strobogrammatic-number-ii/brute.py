class Solution:
    def findStrobogrammatic(self, n: int) -> List[str]:
        from itertools import product

        rot = {"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}
        if n <= 6:
            ans = []
            for tup in product("01689", repeat=n):
                if n > 1 and tup[0] == "0":
                    continue
                s = "".join(tup)
                if "".join(rot[c] for c in reversed(s)) == s:
                    ans.append(s)
            return ans
        half = n // 2
        ans = []
        mids = ("0", "1", "8") if n % 2 == 1 else ("",)
        for left in product("01689", repeat=half):
            if left[0] == "0":
                continue
            lstr = "".join(left)
            rstr = "".join(rot[c] for c in reversed(left))
            for m in mids:
                ans.append(lstr + m + rstr)
        return ans
