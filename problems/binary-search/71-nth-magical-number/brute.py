class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        MOD = 1_000_000_007
        L = math.lcm(a, b)
        per_cycle = L // a + L // b - 1
        q, r = divmod(n, per_cycle)
        if r == 0:
            return (q * L) % MOD
        ia, ib = a, b
        cur = 0
        for _ in range(r):
            if ia < ib:
                cur = ia
                ia += a
            elif ib < ia:
                cur = ib
                ib += b
            else:
                cur = ia
                ia += a
                ib += b
        return (q * L + cur) % MOD
