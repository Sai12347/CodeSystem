class Solution:
    def minSumOfLengths(self, arr: List[int], target: int) -> int:
        n = len(arr)
        ivs = []
        for i in range(n):
            s = 0
            for j in range(i, n):
                s += arr[j]
                if s == target:
                    ivs.append((i, j))
                    break
                if s > target:
                    break
        ans = n + 1
        for a in range(len(ivs)):
            l1, r1 = ivs[a]
            for b in range(a + 1, len(ivs)):
                l2, r2 = ivs[b]
                if r1 < l2:
                    cand = (r1 - l1 + 1) + (r2 - l2 + 1)
                    if cand < ans:
                        ans = cand
        return ans if ans <= n else -1
