class Solution:
    def kthCombination(self, characters: str, combLength: int, k: int) -> str:
        n = len(characters)
        res: List[str] = []
        start = 0
        rem = combLength
        while rem > 0:
            for i in range(start, n - rem + 1):
                cnt = math.comb(n - 1 - i, rem - 1)
                if k <= cnt:
                    res.append(characters[i])
                    start = i + 1
                    rem -= 1
                    break
                k -= cnt
        return "".join(res)
