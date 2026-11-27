class Solution:
    def pickGifts(self, gifts: List[int], k: int) -> int:
        a = list(gifts)
        for _ in range(k):
            best = 0
            for i in range(1, len(a)):
                if a[i] > a[best]:
                    best = i
            if a[best] == 1:
                break
            a[best] = math.isqrt(a[best])
        return sum(a)
