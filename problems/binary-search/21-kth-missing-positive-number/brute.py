class Solution:
    def findKthPositive(self, arr: List[int], k: int) -> int:
        s = set(arr)
        x = 1
        rem = k
        while True:
            if x not in s:
                rem -= 1
                if rem == 0:
                    return x
            x += 1
