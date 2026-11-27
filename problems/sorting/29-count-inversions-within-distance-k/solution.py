class Solution:
    def countBoundedInversions(self, nums: List[int], k: int) -> int:
        n = len(nums)
        vals = sorted(set(nums))
        m = len(vals)
        rank = {v: i + 1 for i, v in enumerate(vals)}
        bit = [0] * (m + 1)

        def add(i: int, delta: int) -> None:
            while i <= m:
                bit[i] += delta
                i += i & -i

        def query(i: int) -> int:
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s

        ans = 0
        for j, x in enumerate(nums):
            if j > k:
                add(rank[nums[j - k - 1]], -1)
            r = rank[x]
            win = j if j < k else k
            ans += win - query(r)
            add(r, 1)
        return ans
