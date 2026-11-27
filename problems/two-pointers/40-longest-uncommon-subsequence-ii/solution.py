class Solution:
    def findLUSlength(self, strs: List[str]) -> int:
        def is_subseq(a: str, b: str) -> bool:
            if len(a) > len(b):
                return False
            i = 0
            for ch in b:
                if i < len(a) and a[i] == ch:
                    i += 1
            return i == len(a)

        ans = -1
        n = len(strs)
        for i in range(n):
            if len(strs[i]) <= ans:
                continue
            uncommon = True
            for j in range(n):
                if i != j and is_subseq(strs[i], strs[j]):
                    uncommon = False
                    break
            if uncommon:
                ans = len(strs[i])
        return ans
