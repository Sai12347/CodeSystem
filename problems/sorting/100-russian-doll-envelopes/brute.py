class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        n = len(envelopes)
        if n <= 300:
            arr = sorted(envelopes)
            dp = [1] * n
            for i in range(n):
                wi, hi = arr[i]
                for j in range(i):
                    if arr[j][0] < wi and arr[j][1] < hi:
                        if dp[j] + 1 > dp[i]:
                            dp[i] = dp[j] + 1
            return max(dp)
        # Independent Fenwick-tree DP grouped by equal widths
        hs = sorted({h for _, h in envelopes})
        comp = {h: i + 1 for i, h in enumerate(hs)}
        m = len(hs)
        bit = [0] * (m + 1)
        def query(i):
            res = 0
            while i > 0:
                if bit[i] > res:
                    res = bit[i]
                i -= i & -i
            return res
        def update(i, val):
            while i <= m:
                if val > bit[i]:
                    bit[i] = val
                i += i & -i
        by_w = defaultdict(list)
        for w, h in envelopes:
            by_w[w].append(comp[h])
        ans = 0
        for w in sorted(by_w):
            updates = []
            for ch in by_w[w]:
                best = query(ch - 1) + 1
                updates.append((ch, best))
                if best > ans:
                    ans = best
            for ch, val in updates:
                update(ch, val)
        return ans
